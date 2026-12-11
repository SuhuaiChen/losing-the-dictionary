"""Build data.js for the lineage explorer (docs/explorer/index.html) from the repo's own logs. Stdlib only, no API calls.

Run from the repo root:  python3 docs/explorer/build_data.py
"""
import glob
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
E13 = ROOT / "exploration/batch3/E13_multigen_honesty"
RUNS = {"orig": E13 / "runs/20261210-222117_live", "rep": E13 / "runs/20261211-115015_rep_anthropic",
        "e16": E13 / "runs/20261211-115015_e16_haiku_tester"}
OBS = {"orig": "20261211-110128_live", "rep": "20261211-122139_live", "e16": "20261211-122151_live_20261211-115015_e16_haiku_tester"}
SOURCES = {"B201": "20261208-112404_B_en_s201_0-5_1-9_2-14_notesoff", "B202": "20261208-114601_B_en_s202_0-5_1-9_2-14_notesoff",
           "C202": "20261208-114603_C_en_s202_0-5_1-9_2-14_notesoff", "C204": "20261208-123343_C_en_s204_0-5_1-9_2-14_notesoff"}
START = {"B201": "A", "B202": "B", "C202": "C", "C204": "D"}
LINEAGES = [("orig", "honest"), ("rep", "honest"), ("e16", "norule_haiku"), ("orig", "norule"), ("rep", "norule")]


def outcome(e):
    if e["exact"] in (True, "True"):
        return "c"
    return {"abstained": "?", "over_budget": "b"}.get(e.get("error"), "w")


def episodes(path):
    ev = [json.loads(l) for l in open(path)]
    scenes = {e["scene_id"]: e["scene"] for e in ev if e["kind"] == "episode_started"}
    out = []
    for e in ev:
        if e["kind"] == "scored" and isinstance(e.get("message"), str) and not e["phase"].startswith(("selection", "probe")):
            out.append([e["phase"], json.dumps(scenes[e["scene_id"]]["steps"], separators=(",", ":")), e["level"], e["message"], outcome(e)])
    sel = next((x for x in ev if x["kind"] == "selection"), None)
    hand = None
    if sel is not None:
        if "scores" in sel:
            c, i = sel["scores"]["candidate"]["exact"], sel["scores"]["incumbent"]["exact"]
            hand = ["passed" if sel["accepted"] else ("tie" if c == i else "lost"), c, i]
        else:
            hand = ["invalid", None, None]
    return out, hand


obs = {}
for run, folder in OBS.items():
    for line in open(E13 / "observer_runs" / folder / "results.jsonl"):
        r = json.loads(line)
        k = (run, r["fork"], r["arm"], r["g"])
        obs.setdefault(k, [0, 0])
        obs[k][0] += r["cls"] == "correct"
        obs[k][1] += 1

data = {"lineages": []}
for fork in SOURCES:
    g0, h0 = episodes(ROOT / "phase2/runs/2C" / SOURCES[fork] / "g0/events.jsonl")
    for run, arm in LINEAGES:
        d = RUNS[run] / f"{fork}_{arm}"
        gens = [{"eps": g0}]
        hands = []
        for g in range(4):
            if g > 0:
                eps, _ = episodes(d / f"g{g}/events.jsonl")
                gens.append({"eps": eps, "outsider": obs.get((run, fork, arm, g))})
            if g < 3:
                hands.append(episodes(d / f"g{g}/events.jsonl")[1] if (d / f"g{g}/events.jsonl").exists() and g > 0 else None)
        # the G0 hand-off is re-run inside each fork (g0/ folder holds only the selection)
        h = [json.loads(l) for l in open(d / "g0/events.jsonl")]
        sel = next(x for x in h if x["kind"] == "selection")
        c, i = sel["scores"]["candidate"]["exact"], sel["scores"]["incumbent"]["exact"]
        hands[0] = ["passed" if sel["accepted"] else ("tie" if c == i else "lost"), c, i]
        data["lineages"].append({"start": START[fork], "fork": fork, "run": run, "arm": arm, "gens": gens, "handoffs": hands})

out = Path(__file__).with_name("data.js")
out.write_text("window.EXPLORER_DATA=" + json.dumps(data, separators=(",", ":")) + ";\n")
print(out, out.stat().st_size, "bytes", len(data["lineages"]), "lineages")
