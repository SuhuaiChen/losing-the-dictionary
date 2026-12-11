"""Builds explainer/data.json for the Batch 2 explainer from the logged runs (no model calls)."""

import glob
import json
import re
from pathlib import Path

B2 = Path(__file__).resolve().parents[1]
out = {}

# E08: every receiver answer
rows = []
for p in sorted(glob.glob(str(B2 / "E08_semantic_drift/runs/2*/rows.json"))):
    rows += json.loads(Path(p).read_text())
items = json.loads((B2 / "shared/items.json").read_text())
truth = {}
for cid in items:
    for bank, its in items[cid].items():
        for it in its:
            truth[it["item_id"]] = it
out["e08"] = [{"model": r["model"], "arm": r["arm"], "cid": r["community"], "item": r["item"].split("/", 2)[-1],
               "kind": r["kind"], "msg": r["message"], "cat": r["category"], "ans": r["answer_text"],
               "n_read": len(truth[r["item"]]["truths"])} for r in rows]
pk = json.loads((B2 / "shared/packets.json").read_text())
out["e08_clauses"] = pk["clauses"]

# E09: drafts and annotations
st = json.loads((B2 / "E09_rewriting_objectives/e09_state.json").read_text())
ann = {(d["lineage"], d["transition"], d["attempt"]): d for d in
       json.loads((B2 / "E09_rewriting_objectives/annotations.json").read_text())["drafts"]}
drafts = []
for k, l in st["lineages"].items():
    for t, step in enumerate(l["steps"], 1):
        for i, a in enumerate(step["attempts"]):
            d = ann.get((k, t, i), {})
            unc = [s.strip() for s in re.split(r"(?<=[.!])\s+|\n", a["packet"] or "")
                   if re.search(r"cannot tell|abstain|guess|unparsable|ambiguous|more than one", s, re.I)]
            drafts.append({"lineage": k, "t": t, "attempt": i, "bytes": a["bytes"], "valid": a["valid"],
                           "class": d.get("class"), "note": d.get("note"), "uncertainty_lines": unc[:4]})
out["e09_drafts"] = drafts
b = json.loads((B2 / "E09_rewriting_objectives/e09b.json").read_text())
out["e09b"] = {"dev": b["dev_scores"], "held": b["held_scores"], "held_opus": b.get("held_opus_scores"), "selected": b["selected"]}

# E10: every scored game per arm, plus final memories
root = sorted(glob.glob(str(B2 / "E10_incomplete_inheritance/runs/2*_fork_C1")))[-1]
e10 = {}
for arm in ["U-N", "U-S", "P", "S-N", "S-S"]:
    ev = [json.loads(x) for x in open(f"{root}/{arm}/g3/events.jsonl")]
    games = [{"ep": e["episode"], "phase": e["phase"], "who": e["sender"], "msg": e["message"], "ok": bool(e["exact"]),
              "err": e.get("error"), "scene": e["scene_text"], "ans": e.get("answer_text")} for e in ev if e["kind"] == "scored"]
    sa = json.loads(open(f"{root}/{arm}/g3/state_after.json").read())
    mem = {k: v["memory"] for k, v in sa["speakers"].items()}
    e10[arm] = {"games": games, "memory_after": mem}
out["e10"] = e10

# E11: every scored game per generation
e11 = {}
runs = sorted(glob.glob(str(B2 / "E11_sonnet_replication/runs/2*_sonnet_b393")))
if runs:
    for p in sorted(glob.glob(runs[-1] + "/**/events.jsonl", recursive=True)):
        g = Path(p).parent.name
        ev = [json.loads(x) for x in open(p)]
        e11[g] = [{"ep": e["episode"], "phase": e["phase"], "who": e["sender"], "msg": e["message"], "ok": bool(e["exact"]),
                   "err": e.get("error"), "scene": e["scene_text"], "ans": e.get("answer_text")}
                  for e in ev if e["kind"] == "scored"]
out["e11"] = e11
(B2 / "explainer/data.json").write_text(json.dumps(out, ensure_ascii=False))
print({k: (len(v) if hasattr(v, "__len__") else v) for k, v in out.items()})

# E11 packets after each generation
if runs:
    out["e11_packets"] = {g: json.loads(open(f"{runs[-1]}/sonnet_B_b393/{g}/state_after.json").read())["packet"] for g in ("g0", "g1")}
    (B2 / "explainer/data.json").write_text(json.dumps(out, ensure_ascii=False))
