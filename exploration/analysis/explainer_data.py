"""Builds explainer_batch1/data.json from the logged Batch 1 runs (no API calls)."""
import glob
import json
from pathlib import Path

X = Path(__file__).resolve().parents[1]
ROOT = X.parent
OUT = X / "explainer_batch1"
OUT.mkdir(exist_ok=True)


def J(p):
    return json.loads(Path(p).read_text())


def last(pat):
    return J(sorted(glob.glob(str(X / pat)))[-1])


VERB = {"push": "pushes", "pull": "pulls", "follow": "follows"}
MOD = {"none": "", "twice": " twice", "long": " for a long time"}


def key_text(key):
    steps = json.loads(key) if isinstance(key, str) else key
    parts = []
    for step in steps:
        evs = [f"a {a[0]} {a[1]} {VERB.get(r, r)} a {p[0]} {p[1]}{MOD.get(m, ' ' + m)}" for a, r, p, m in step]
        parts.append(" and, at the same time, ".join(evs))
    s = "; then ".join(parts)
    return s[0].upper() + s[1:] + "."


SC = J(X / "design/scene_manifest.json")
ITEMS = {it["item_id"]: it for c in SC.values() for s in c["sets"].values() for it in s}
G2MSG = {m["probe_id"]: m for c in SC.values() for m in c["g2_test_messages"]}


def truth(r):
    pid = r["probe_id"]
    if pid in G2MSG:
        return G2MSG[pid]["scene_text"]
    it = ITEMS.get(pid.rsplit("/", 1)[0])
    return key_text(it["scene_key"]) if it else ""


def row(r, **extra):
    return {"cid": r["cid"], "kind": r["kind"], "message": r["message"], "level": r.get("level"),
            "truth": truth(r), "answer": r["answer_text"], "cat": r["category"], **extra}


data = {"ledger": [json.loads(l) for l in open(X / "ledger.jsonl")]}

# E00
a = J(X / "E00_sonnet_emergence/e00_analysis.json")
names = {"opus_3B": "Opus (3B)", "sonnet_b391:g0_b391": "Sonnet (E00)", "haiku_3X": "Haiku (3X)"}
data["E00"] = {"g0": {names[k]: [{"ep": r["episode"], "sender": r["sender"], "message": r["message"], "scene": r["scene"],
                                   "ok": r["exact"], "error": r["error"]}
                                  for r in v["rows"] if r["phase"] == "adaptation"] for k, v in a.items()}}
g1dir = sorted(glob.glob(str(X / "E00_sonnet_emergence/runs/2*_sonnet_b391/sonnet_B_b391_g1")))[-1]
data["E00"]["packet"] = J(g1dir + "/g0/state_after.json")["packet"]
data["E00"]["g1"] = [{"phase": e["phase"], "message": e["message"], "scene": e["scene_text"], "ok": e["exact"],
                      "error": e["error"]}
                     for e in map(json.loads, open(g1dir + "/g1/events.jsonl"))
                     if e["kind"] == "scored" and e["phase"] in ("cold_start", "adaptation")]

# E01
pk = J(X / "design/e01_packets.json")
data["E01"] = {"rows": [row(r, model=m, arm=r["arm"]) for m in ("opus", "sonnet")
                        for r in last(f"E01_alignment_teaching/runs/2*_e01_{m}/results.json")["rows"]],
               "packets": {c: v["packets"] if "packets" in v else v for c, v in pk["communities"].items()},
               "rule": pk["rule_text"]}

# E02
props = {f"{c}_p{k}": J(X / f"shared/proposals/{c}_p{k}.json") for c in ("C1", "C2") for k in (1, 2)}
snap = J(X / "design/snapshot_manifest.json")
import hashlib
STALE = {}
for c, v in snap["communities"].items():
    txt = J(ROOT / "phase2/runs/2C" / v["dir"] / "g1/state_after.json")["packet"]
    assert hashlib.sha256(txt.encode()).hexdigest()[:16] == v["stale_packet_sha"], c
    STALE[c] = txt
data["E02"] = {"rows": [row(r, arm=r["arm"]) for r in last("E02_documentation_lag/runs/2*_e02_observer/results.json")["rows"]],
               "stale": STALE,
               "updated": {"C1": props["C1_p2"]["packet"], "C2": props["C2_p1"]["packet"]},
               "invalid": {"C1_p1": props["C1_p1"]["why"]}}

# E05
data["E05"] = {"A": [row(r, model=m, cond=r["cond"]) for m in ("haiku", "sonnet", "opus")
                     for r in last(f"E05_cross_model_transmission/runs/2*_e05a_{m}/results.json")["rows"]]}
items = last("E05_cross_model_transmission/runs/2*_e05b_items_opus/results.json")["items"]
b = last("E05_cross_model_transmission/runs/2*_e05b_haiku/results.json")
data["E05"]["B"] = {"generated": {c: items[c + "_all"] for c in ("C1", "C2")},
                    "notes": b["notes"],
                    "rows": [{"cid": r["cid"], "message": r["message"], "answer": r["answer_text"], "cat": r["category"],
                              "cond": r["cond"]} for r in b["rows"]]}

# E07
e7 = last("E07_alignment_selection/runs/2*_e07_selection/results.json")
data["E07"] = {"rows": [row(r, split=r["split"], cand=r["candidate"]) for r in e7["rows"]],
               "selection": e7["selection"],
               "packets": {c: {"incumbent": STALE[c],
                               **{f"p{k}": props[f"{c}_p{k}"]["packet"] for k in (1, 2) if props[f"{c}_p{k}"]["valid"]}}
                           for c in ("C1", "C2")}}

# E03 (if analysed)
p3 = X / "E03_stable_world_evolution/e03_analysis.json"
if p3.exists():
    e3 = J(p3)
    pairs = {}
    for b in e3["arms"]["transmission"]:
        P = {(r["episode"], r["phase"]): r for r in e3["arms"]["practice"].get(b, {}).get("rows", [])}
        pairs[b] = [{"phase": r["phase"], "scene": r["scene"], "t": r["message"], "t_ok": r["exact"], "t_err": r["error"],
                     "t_from": r["sender"], "p": P.get((r["episode"], r["phase"]), {}).get("message"),
                     "p_ok": P.get((r["episode"], r["phase"]), {}).get("exact"),
                     "p_err": P.get((r["episode"], r["phase"]), {}).get("error")}
                    for r in e3["arms"]["transmission"][b]["rows"] if r["message"] and not r["phase"].startswith("selection")]
    e3["pairs"] = pairs
    e3["verdict"] = ("Community C1 forked at the end of G2; the world stays at G2. In the transmission arm a fresh newcomer "
                     "(holding a packet with no frequency devices) wrote x2, ~ and = from its first message; the surviving "
                     "player's old PP/PPP forms were refused, so it switched; the coach wrote the new forms into the packet "
                     "and banned the old; the next newcomer used them at once. The practice arm (same pair) kept PP, PPP and &.")
    data["E03"] = e3

(OUT / "data.json").write_text(json.dumps(data, ensure_ascii=False))
print("wrote", OUT / "data.json", (OUT / "data.json").stat().st_size, "bytes", list(data))
