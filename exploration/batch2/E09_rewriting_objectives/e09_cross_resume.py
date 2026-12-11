import json, sys
from pathlib import Path
B2 = Path("/Users/apple/Desktop/Alignment/exploration/batch2")
sys.path.insert(0, str(B2)); sys.path.insert(0, str(B2 / "E09_rewriting_objectives"))
import assay as AS, run_e09 as E
ev = [json.loads(x) for p in (B2 / "E09_rewriting_objectives/runs").glob("2*_E09A_eval_opus/events.jsonl") for x in p.read_text().splitlines()]
done = {e["item"] for e in ev if e["kind"] == "probe_scored"}
todo = [it for it in AS.ITEMS["C1"]["E09A_heldout"] if it["item_id"] not in done]
print("todo", [t["item_id"] for t in todo])
rows = []
with AS.session("E09", "E09A_eval_opus_resume", "opus", 0.025 * len(todo) * 1.5, False, sub_cap=("E09A", 4.0)) as (rd, log, caller):
    for it in todo:
        rows.append(AS.receive(caller, log, "C1", E.r0("C1"), it, tag={"model": "opus", "community": "C1", "rev": "R2", "coach": "dedup", "objective": "CAP/BAL"}))
print([(r["item"], r["category"]) for r in rows])
