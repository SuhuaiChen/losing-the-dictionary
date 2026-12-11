"""E12 pilot: paired comparison of the rule-kept control (A) and the rule-removed replay (B) on the
same 51 receptions (stdlib, read-only)."""
import collections, glob, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
def load(tag):
    f = sorted(glob.glob(str(HERE / "runs" / f"2*_pilot_{tag}" / "results.jsonl")))[-1]
    return {(r["file"], r["phase"], r["episode"]): r for r in map(json.loads, open(f))}
A, B = load("rulekept"), load("ruleoff")
assert A.keys() == B.keys() and len(A) == 51
for grp in ("opus", "sonnet", "haiku"):
    keys = [k for k in A if grp in A[k]["model"]]
    t = collections.Counter((A[k]["class"], B[k]["class"]) for k in keys)
    print(f"\n{grp} (n={len(keys)})  rows = A (rule kept), cols = B (rule removed)")
    cls = ["correct", "wrong", "cannot_tell", "invalid"]
    print("            " + "".join(f"{c:>13}" for c in cls))
    for a in cls:
        if any(t[(a, b)] for b in cls): print(f"{a:>12}" + "".join(f"{t[(a, b)]:>13}" for b in cls))
    print("  A:", dict(collections.Counter(A[k]["class"] for k in keys)), " B:", dict(collections.Counter(B[k]["class"] for k in keys)))
print("\ncost A $", round(sum(r["cost_usd"] for r in A.values()), 4), " B $", round(sum(r["cost_usd"] for r in B.values()), 4))
