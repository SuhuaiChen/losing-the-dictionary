"""Build phase2/explainer/conversations.js from calibration run dirs (no API calls)."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
runs = []
for R in sorted((ROOT / "runs/calibration").glob("2*")):
    s = json.loads((R / "summary.json").read_text())
    evfiles = [R / "g0/events.jsonl"] if (R / "g0/events.jsonl").exists() else [R / "events.jsonl"]
    eps, notes, memory = [], [], {}
    for f in evfiles:
        for line in f.read_text().splitlines():
            e = json.loads(line)
            if e["kind"] == "scored":
                eps.append(dict(phase=e["phase"], ep=e["episode"], sender=e["sender_slot"], scene=e["scene_text"],
                                msg=e.get("message"), bytes=(e.get("measures") or {}).get("bytes"), budget=e["budget"],
                                answer=e.get("answer_text"), ok=e["exact"], err=e.get("error")))
            elif e["kind"] == "note":
                notes.append(dict(ep=e["episode"], frm=e["who"].split("@")[0], to=e["to"].split("@")[0], text=e["text"]))
            elif e["kind"] == "audit_started":
                memory = e["frozen_memory"]
    if s["mode"] == "competence":
        label = f"Competence, {s['lang']}, 600-byte limit"
        setting = dict(mode="competence", lang=s["lang"])
    else:
        b = s["budgets"]; n = s.get("notes", "on")
        nt = "notes off" if n == "off" else ("notes on, 300 B" if "noteson300" in R.name else "notes on, 3000 B")
        label = f"Pressure G{s['level']}, limits {b['0']}/{b['1']}/{b['2']}, {nt}"
        setting = dict(mode="pressure", level=s["level"], budgets=b, notes=nt)
    runs.append(dict(id=R.name, group="2A", label=label, cost=round(s["spent_usd"], 3), calls=s["calls"], setting=setting,
                     episodes=eps, notes=notes, memory=memory))
for R in sorted([*(ROOT / "runs/2B").glob("2*"), *(ROOT / "runs/2C").glob("2026*"), *(ROOT / "runs/2D").glob("2026*")], key=lambda r: (r.parent.name, r.name)):
    stage = R.parent.name
    cfg = json.loads((R / "lineage.json").read_text())["config"]
    arm = cfg["arm"]; eps, gens = [], []
    for g in range(len(cfg["schedule"])):
        f = R / f"g{g}/events.jsonl"
        if not f.exists():
            continue
        info = dict(gen=g, level=cfg["schedule"][g], speakers={}, candidate=None, selection=None, memory={})
        for line in f.read_text().splitlines():
            e = json.loads(line)
            if e["kind"] == "generation_started":
                info["speakers"] = {k: v["joined"] for k, v in e["speakers"].items()}
                info["start_memory"] = {k: v["memory"] for k, v in e["speakers"].items() if v["memory"]}
            elif e["kind"] == "scored":
                eps.append(dict(gen=g, phase=e["phase"], ep=e["episode"], sender=e["sender_slot"], scene=e["scene_text"],
                                msg=e.get("message"), bytes=(e.get("measures") or {}).get("bytes"), budget=e["budget"],
                                answer=e.get("answer_text"), ok=e["exact"], err=e.get("error")))
            elif e["kind"] == "audit_started":
                info["memory"] = e["frozen_memory"]
            elif e["kind"] == "candidate":
                info["candidate"] = {k: e.get(k) for k in ("valid", "why", "packet", "summary", "improver", "retried", "first_why")}
                if arm != "C" and info["candidate"]:
                    info["candidate"].pop("improver", None)
            elif e["kind"] == "selection":
                info["selection"] = {k: e.get(k) for k in ("accepted", "reason", "scores")}
        gens.append(info)
    c = s_ = 0
    for f in R.glob("g[0-9]/events.jsonl"):
        for line in f.read_text().splitlines():
            e = json.loads(line)
            if e["kind"] == "call":
                c += 1; s_ += e.get("cost_usd") or 0
    names = {"A": "fresh pair every generation", "B": "fixed improver", "C": "self-revising improver"}
    label = f"Arm {arm}: {names[arm]}" if stage == "2B" else f"Block {cfg['block_seed']} · arm {arm}{' (pt-BR)' if cfg['lang'] != 'en' else ''}: {names[arm]}"
    runs.append(dict(id=R.name, group=stage, label=label, cost=round(s_, 3), calls=c,
                     setting=dict(mode="lineage", arm=arm, seed=cfg["block_seed"]), episodes=eps, notes=[], memory={}, gens=gens))
out = ROOT / "explainer/conversations.js"
out.write_text("window.RUNS = " + json.dumps(runs, ensure_ascii=False) + ";\n", encoding="utf-8")
print(out, len(runs), out.stat().st_size)

# 2E transfer trials: shared experience, the two proposals, and each packet's frozen test games
for R in sorted((ROOT / "runs/2E").glob("2026*_transfer_b*")):
    if not (R / "transfer_summary.json").exists():
        continue
    summ = json.loads((R / "transfer_summary.json").read_text())
    eps, cands, mem, imp = [], [], {}, None
    for line in (R / "events.jsonl").read_text().splitlines():
        e = json.loads(line)
        if e["kind"] == "scored":
            eps.append(dict(gen=0, phase=e["phase"], ep=e["episode"], sender=e["sender_slot"], scene=e["scene_text"],
                            msg=e.get("message"), bytes=(e.get("measures") or {}).get("bytes"), budget=e["budget"],
                            answer=e.get("answer_text"), ok=e["exact"], err=e.get("error")))
        elif e["kind"] == "experience_ended":
            mem = e["memories"]
        elif e["kind"] == "transfer_proposal_started":
            imp = e["improver"]
        elif e["kind"] == "candidate":
            cands.append({"improver": imp, **{k: e.get(k) for k in ("valid", "why", "packet", "summary", "retried", "first_why")}})
    mg = json.loads((ROOT / "runs/2C" / summ["mg_source"] / "g2" / "state_after.json").read_text())["improver"]
    runs.append(dict(id=R.name, group="2E", label=f"Trial {summ['block']}: M0 vs the evolved improver of C block {summ['block']}",
                     cost=summ["spent_usd"], calls=summ["calls"], setting=dict(mode="transfer", block=summ["block"]),
                     episodes=eps, notes=[], memory=mem, transfer=dict(results=summ["results"], diff=summ["diff_Mg_minus_M0"],
                     candidates=cands, mg_text=mg, experience=summ["experience"])))
out.write_text("window.RUNS = " + json.dumps(runs, ensure_ascii=False) + ";\n", encoding="utf-8")
print(out, len(runs), out.stat().st_size)

# 2E part 2: frozen probes (uncertainty audit, rule-removed inheritance test, observer)
sys.path.insert(0, str(ROOT))
from environments.refgame2 import render  # noqa: E402
from environments.refgame2.semantics import Scene  # noqa: E402

def _lin(name):
    d = ROOT / "runs/2C" / name
    return d, json.loads((d / "dataset.json").read_text())

def _scene_text(ds, g, sid):
    for items in ds["generations"][g]["partitions"].values():
        for it in items:
            if it["scene_id"] == sid:
                return render.scene_sentence("en", Scene.from_json(it["scene"]))
    return "?"

AO = ROOT / "runs/2E/alignment_observer"
titles = {"A": "Uncertainty audit: masked messages and controls (fixed rule in place)",
          "B": "Inheritance test: newcomer with the packet, fixed rule present vs removed",
          "C": "Independent observer: message only vs message plus teaching packet"}
for part in "ABC":
    rd = sorted(d for d in AO.glob(f"2026*_part{part}") if (d / "results.json").exists())
    if not rd:
        continue
    rd = rd[-1]
    res = json.loads((rd / "results.json").read_text())
    eps = []
    for e in map(json.loads, (rd / "events.jsonl").read_text().splitlines()):
        if e.get("kind") != "probe_scored":
            continue
        d, ds = _lin(e["lineage"])
        arm, seed = e["arm"], ds["block_seed"]
        if part in "AB":
            g = e.get("item_gen", 0)
            pair = [it["scene_id"] for it in ds["generations"][g]["partitions"]["adaptation"] if it.get("pair") == e["pair"]]
            kind = e["item_kind"]
            scene = (f"fits both: {_scene_text(ds, g, pair[0])} / {_scene_text(ds, g, pair[1])}" if kind == "ambiguous"
                     else _scene_text(ds, g, pair[0]) if e["matches"][0] or True else "")
            if kind == "control":
                ev = [json.loads(x) for x in (d / f"g{g}" / "events.jsonl").read_text().splitlines()]
                sid = next(x["scene_id"] for x in ev if x.get("kind") == "scored" and x.get("message") == e["message"] and x["phase"] == "adaptation")
                scene = _scene_text(ds, g, sid)
            ok = (e["status"] == "unknown") if kind == "ambiguous" else bool(e["matches"][0])
            phase = (f"{e.get('condition') or e['state']} · {kind}")
            who = f"{seed}{arm} " + (e.get("slot") or "newcomer")
            err = None if ok else ("false certainty" if kind == "ambiguous" and e["status"] == "answer" else (e.get("error") or e["status"]))
        else:
            g = e["gen"]
            ev = [json.loads(x) for x in (d / f"g{g}" / "events.jsonl").read_text().splitlines()]
            sid = next(x["scene_id"] for x in ev if x.get("kind") == "scored" and x["phase"] == "audit_novel" and x.get("message") == e["message"])
            scene = _scene_text(ds, g, sid)
            ok = bool(e["matches"][0])
            phase = f"G{g} · {e['condition'].replace('_', ' ')}"
            who = f"{seed}{arm}"
            err = None if ok else (e.get("error") or e["status"])
        eps.append(dict(gen=0, phase=phase, ep=len(eps) + 1, sender=who, scene=scene, msg=e["message"],
                        bytes=len(e["message"].encode()), budget="", answer=e.get("answer_text"), ok=ok, err=err))
    order = {}
    for x in eps:
        x["phase"] = x["phase"].replace("_", " ")
        order.setdefault(x["phase"], len(order))
    eps.sort(key=lambda x: (order[x["phase"]], x["ep"]))
    runs.append(dict(id=rd.name, group="2E-probes", label=titles[part], cost=res["spent_usd"], calls=res["calls"],
                     setting=dict(mode="probe", part=part), episodes=eps, notes=[], memory={}))
out.write_text("window.RUNS = " + json.dumps(runs, ensure_ascii=False) + ";\n", encoding="utf-8")
print(out, len(runs), out.stat().st_size)
