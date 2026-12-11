"""E14: a selector whose test newcomer cannot guess. Does documentation keep its value without the rule?

The 33 Opus selection tests of E12. In each test game the newcomer (who starts from the old or the updated
notes) is played by Haiku 5.5 instead of Opus; the staying player is Opus, exactly as logged. Replay from
logged prompts (no reconstruction of memories):
  staying player sends  -> its logged message (it does not depend on the newcomer); Haiku newcomer reads
                           the logged receive prompt.
  newcomer sends        -> Haiku writes a new message from the logged send prompt; if within the logged byte
                           limit, Opus (staying player) reads it: the staying player's logged receive prompt for
                           that game with the message line replaced (or, if the logged message was over budget
                           and never read, another of its logged receive prompts in the same test with episode
                           number and message replaced; the answer form keys then come from that prompt).
Rules A/B/C applied to every system prompt (both players), as in E12. Selection recomputed with the
controller's rank: (exact, retention exact, -mean bytes of successful messages, -packet bytes).
Usage (from GlossoGen/): .venv/bin/python ../exploration/batch3/E14_haiku_tester/run_e14.py [--mock|--live]
"""

from __future__ import annotations

import argparse
import collections
import glob
import json
import random
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
E12 = HERE.parent / "E12_counterfactual_selection"
sys.path.insert(0, str(E12))
import e12_full as E  # noqa: E402
import e12_pilot as P  # noqa: E402
from lineage import play as PL  # noqa: E402

ROOT = HERE.parents[2]
MSG_RE = re.compile(r"«[^»]*»")


def steps() -> list[dict]:
    rows = [json.loads(l) for l in open(sorted(glob.glob(str(E12 / "runs" / "2*_full_AB" / "results.jsonl")))[-1])]
    files = sorted({r["file"] for r in rows if "class" in r and "opus" in r["model"]})
    out = []
    for f in files:
        systems, eps, sel = {}, collections.defaultdict(dict), None
        for line in (ROOT / f).read_text().splitlines():
            e = json.loads(line)
            k = e.get("kind")
            if k == "system_prompt":
                systems[e["system_sha"]] = e["text"]
            if k in ("selection", "community_selection"):
                sel = e
            ph = str(e.get("phase", ""))
            if not ph.startswith("selection_"):
                continue
            d = eps[(ph, str(e.get("episode")))]
            if k == "episode_started":
                d["start"] = e
            elif k == "call":
                d[e["purpose"]] = e
            elif k == "scored":
                d["scored"] = e
        lang = P.lang_of(next(iter(systems.values())))
        surv_receives = [d["receive"] for d in eps.values() if "receive" in d and "@sel" not in str(d["scored"]["receiver"])]
        games = []
        for (ph, ep), d in sorted(eps.items(), key=lambda x: (x[0][0], int(x[0][1]))):
            sc, st = d["scored"], d["start"]
            newcomer_sends = "@sel" in str(sc["sender"])
            g = {"side": ph.split("_")[1], "phase": ph, "episode": ep, "scene": st["scene"], "budget": st["budget"],
                 "retention": sc.get("retention") in (True, "True"), "newcomer_sends": newcomer_sends,
                 "logged_message": sc["message"], "logged_exact": sc["exact"] in (True, "True")}
            if newcomer_sends:
                g["send_system"], g["send_user"] = systems[d["send"]["system_sha"]], d["send"]["user_prompt"]
                tmpl = d.get("receive") or surv_receives[0]
                g["read_system"], g["read_user"], g["key_to_field"] = systems[tmpl["system_sha"]], tmpl["user_prompt"], tmpl["key_to_field"]
                g["read_from_template"] = "receive" not in d
                g["episode_line"] = tmpl["user_prompt"].splitlines()[0]
            elif "receive" in d:
                g["read_system"], g["read_user"], g["key_to_field"] = systems[d["receive"]["system_sha"]], d["receive"]["user_prompt"], d["receive"]["key_to_field"]
            games.append(g)
        out.append({"file": f, "lang": lang, "games": games,
                    "packet_bytes": {s: sel["scores"][s]["packet_bytes"] for s in ("incumbent", "candidate")},
                    "logged_accepted": sel["accepted"]})
    return out


def survivor_prompt(g: dict, message: str, lang: str) -> str:
    """The staying player's logged receive prompt with only the partner's-message line replaced."""
    pre, post = PL.T[lang]["partner_message"].split("{message}")
    lines = g["read_user"].splitlines()
    idx = [i for i, l in enumerate(lines) if l.startswith(pre) and l.endswith(post)]
    assert len(idx) == 1, "expected exactly one partner-message line"
    lines[idx[0]] = pre + message + post
    if g["read_from_template"]:
        lines[0] = re.sub(r"\d+", g["episode"], lines[0], count=1)
    return "\n".join(lines)


def rank(games: list[dict], pb: int) -> tuple:
    ok = [g for g in games if g["exact"]]
    mb = sum(g["bytes"] for g in ok) / len(ok) if ok else 0
    return (len(ok), sum(1 for g in ok if g["retention"]), -mb, -pb)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--max-usd", type=float, default=7.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--conds", default="A,B,C")
    a = ap.parse_args()
    assert a.live != a.mock
    conds = [E.ALL_CONDS[c] for c in a.conds.split(",")]
    S = steps()
    for s in S:  # fidelity checks before any call
        for g in s["games"]:
            for k in ("send_system", "read_system"):
                if k in g:
                    for c in conds:
                        E.system_for(c, g[k])
            if g["newcomer_sends"]:
                assert "@sel" not in g["read_user"].splitlines()[0]
                if not g["read_from_template"]:
                    assert survivor_prompt(g, g["logged_message"], s["lang"]) == g["read_user"]
    run_dir = HERE / "runs" / f"{time.strftime('%Y%m%d-%H%M%S')}_{'live' if a.live else 'mock'}"
    run_dir.mkdir(parents=True)
    if a.live:
        b = P.xenv.balance()
        head = min(x for x in (b.get("key_limit_remaining"), b.get("account_remaining")) if isinstance(x, (int, float)))
        assert head - a.max_usd >= P.xenv.ACCOUNT_RESERVE, f"refused: headroom {head}"
        haiku, opus = P.xenv.model("haiku"), P.xenv.model("opus")
    else:
        class Mock:
            def call(self, system, user, schema, max_tokens=4000, purpose=""):
                rng = random.Random(user)
                if purpose == "send":
                    data = {"message": rng.choice(["RSPBC", "YT>GS", "x" * 20])}
                else:
                    data = None
                return type("R", (), {"data": data, "raw_text": "", "usage": {}, "cost_usd": 0.0, "error": None})()
        haiku = opus = Mock()
    lock, spent, max_call = threading.Lock(), [0.0], [0.0]
    out_path = run_dir / "results.jsonl"

    def call(model, purpose, system, user, schema):
        with lock:
            if spent[0] + max(max_call[0] * 1.5, 0.05) > a.max_usd:
                raise RuntimeError("guard")
        r = model.call(system=system, user=user, schema=schema, max_tokens=4000, purpose=purpose)
        with lock:
            spent[0] += r.cost_usd
            max_call[0] = max(max_call[0], r.cost_usd)
        return r

    def job(args):
        c, si, gi = args
        s, g = S[si], S[si]["games"][gi]
        row = {"condition": c, "file": s["file"], "phase": g["phase"], "episode": g["episode"],
               "newcomer_sends": g["newcomer_sends"], "retention": g["retention"]}
        scene = P.Scene.from_json(g["scene"])
        try:
            if g["newcomer_sends"]:
                r = call(haiku, "send", E.system_for(c, g["send_system"]), g["send_user"], PL.sender_schema(s["lang"]))
                msg = r.data.get("message") if isinstance(r.data, dict) else None
                row.update(message=msg, send_cost=r.cost_usd)
                if not isinstance(msg, str):
                    row.update(exact=False, why="no message", bytes=None)
                    return row
                nb = PL.lengths.measure(msg)["bytes"]
                row["bytes"] = nb
                if nb > g["budget"]:
                    row.update(exact=False, why="over budget")
                    return row
                rr = call(opus, "receive", E.system_for(c, g["read_system"]), survivor_prompt(g, msg, s["lang"]),
                          P.build_schema(s["lang"], g["key_to_field"]))
                row["read_by"] = "opus"
            else:
                msg = g["logged_message"]
                row["message"] = msg
                row["bytes"] = PL.lengths.measure(msg)["bytes"] if isinstance(msg, str) else None
                if "read_system" not in g:
                    row.update(exact=g["logged_exact"], why="logged: never delivered")
                    return row
                rr = call(haiku, "receive", E.system_for(c, g["read_system"]), g["read_user"],
                          P.build_schema(s["lang"], g["key_to_field"]))
                row["read_by"] = "haiku"
            o = P.outcome(s["lang"], scene, rr.data, g["key_to_field"])
            row.update(exact=o["exact"], why=o.get("error"), reply=rr.data, read_cost=rr.cost_usd,
                       cls="correct" if o["exact"] else ("cannot_tell" if o.get("error") == "abstained" else "wrong"))
        except Exception as exc:  # noqa: BLE001
            row.update(exact=None, exception=repr(exc)[:300])
        return row

    jobs = [(c, si, gi) for c in conds for si, s in enumerate(S) for gi in range(len(s["games"]))]
    random.Random("e14-order").shuffle(jobs)
    print(json.dumps({"steps": len(S), "jobs": len(jobs), "newcomer_send_jobs": sum(S[si]["games"][gi]["newcomer_sends"] for _, si, gi in jobs)}), flush=True)
    rows = []
    with ThreadPoolExecutor(a.workers) as ex, out_path.open("w") as fh:
        for i, row in enumerate(ex.map(job, jobs)):
            rows.append(row)
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
            if i % 100 == 0:
                print(json.dumps({"done": i, "spent": round(spent[0], 4)}), flush=True)
    # selection recompute
    by = {(r["condition"], r["file"], r["phase"], r["episode"]): r for r in rows}
    summ = {"spent_usd": round(spent[0], 4), "exceptions": sum(1 for r in rows if r.get("exception")), "by_condition": {}}
    for c in conds:
        keep = gap = 0
        for s in S:
            side = {}
            for sd in ("incumbent", "candidate"):
                gs = [by[(c, s["file"], g["phase"], g["episode"])] for g in s["games"] if g["side"] == sd]
                side[sd] = [{"exact": bool(x["exact"]), "retention": x["retention"], "bytes": x.get("bytes") or 0} for x in gs]
            ri, rc = rank(side["incumbent"], s["packet_bytes"]["incumbent"]), rank(side["candidate"], s["packet_bytes"]["candidate"])
            keep += rc > ri
            gap += rc[0] - ri[0]
        summ["by_condition"][c] = {"keep_updated": keep, "of": len(S), "gap": gap}
    (run_dir / "summary.json").write_text(json.dumps(summ, indent=1))
    print(json.dumps(summ), flush=True)
    if a.live:
        with (HERE / "ledger.jsonl").open("a") as fh:
            fh.write(json.dumps({"run_dir": str(run_dir), **summ, "t": time.strftime("%Y-%m-%dT%H:%M:%S")}) + "\n")


if __name__ == "__main__":
    main()
