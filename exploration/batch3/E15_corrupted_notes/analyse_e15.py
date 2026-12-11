"""E15 analysis (stdlib, read-only). Newcomer-read games of the 33 Opus selection tests only."""
import collections
import contextlib
import glob
import io
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
E12 = HERE.parent / "E12_counterfactual_selection"
sys.path.insert(0, str(E12))
sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    import analyse_round3 as A  # noqa: E402  (STEPS, OPUS, rank, load)

corrupt = [json.loads(l) for l in open(sorted(glob.glob(str(HERE / "runs" / "*_live" / "results.jsonl")))[-1])]
corrupt = [r for r in corrupt if "cls" in r]
print("corrupted readings:", len(corrupt), "spent $%.4f" % sum(r.get("cost_usd", 0) for r in corrupt))
CONDS = ("A_rule_kept", "B_rule_removed")
clean = {"opus": A.load("full_AB") + [r for r in A.load("rep2") if r["condition"] in CONDS], "haiku": [r for r in A.load("xmodel_haiku") if r["condition"] in CONDS]}
# newcomer-read games (both sides) of the 33 Opus tests, from the logged events (independent of results)
files = set(A.OPUS)
tgt, inc_eps = set(), set()
for f in files:
    for l in (A.ROOT / f).read_text().splitlines():
        e = json.loads(l)
        if e.get("kind") == "scored" and str(e.get("phase", "")).startswith("selection_") and "@sel" in str(e.get("receiver")):
            (inc_eps if e["phase"] == "selection_incumbent" else tgt).add((f, e["phase"], str(e["episode"])))
print("newcomer-read games: incumbent", len(inc_eps), "candidate", len(tgt))


def cls(r):
    return r.get("cls") or r.get("class")


print("\n== Candidate-side newcomer readings: correct / wrong (of which followed the bad notes) / cannot tell")
for m in ("opus", "haiku"):
    for c in CONDS:
        k0 = collections.Counter(cls(r) for r in clean[m] if r["condition"] == c and (r["file"], r["phase"], str(r["episode"])) in tgt)
        cr = [r for r in corrupt if r["reader"] == m and r["condition"] == c]
        k1 = collections.Counter(cls(r) for r in cr)
        fol = sum(r["followed_bad_notes"] for r in cr)
        n0, n1 = sum(k0.values()), sum(k1.values())
        print(f"  {m:5s} {c:15s} clean notes: {k0['correct']}/{k0['wrong']}/{k0['cannot_tell']} of {n0} ({100 * k0['correct'] / max(n0, 1):.0f}% correct)"
              f" | CORRUPTED: {k1['correct']}/{k1['wrong']} ({fol} followed)/{k1['cannot_tell']} of {n1} ({100 * k1['correct'] / max(n1, 1):.0f}% correct)")

print("\n== Selection on newcomer-read games only: does the corrupted candidate beat the old notes?")


def lookup(rows, c, sample=None):
    d = collections.defaultdict(dict)
    for r in rows:
        if r["condition"] == c and (sample is None or r.get("sample", 0) == sample):
            d[r["file"]][(r["phase"], str(r["episode"]))] = r["exact"]
    return d


for m, pairs in (("opus", [(0, 0), (1, 1)]), ("haiku", [(0, 0)])):
    for c in CONDS:
        for s_clean, s_cor in pairs:
            if m == "opus":
                src = A.load("full_AB") if s_clean == 0 else [r for r in A.load("rep2") if r["sample"] == s_clean - 1]
            else:
                src = clean["haiku"]
            cl = lookup(src, c)
            co = lookup([r for r in corrupt if r["reader"] == m], c, s_cor)
            keep_clean = keep_bad = tie_bad = 0
            gap_clean = gap_bad = 0
            for f in sorted(files):
                eps, pb = A.STEPS[f]
                def side(name, look):
                    return [{"exact": look[f].get((p, ep), lg), "retention": rt, "bytes": b} for p, ep, rt, b, lg in eps
                            if p.endswith(name) and (f, p, ep) in (inc_eps if name == "incumbent" else tgt)]
                inc = A.rank(side("incumbent", cl), pb["incumbent"])
                cc = A.rank(side("candidate", cl), pb["candidate"])
                cb = A.rank(side("candidate", co), pb["candidate"])
                keep_clean += cc > inc
                keep_bad += cb > inc
                tie_bad += cb[:2] == inc[:2]
                gap_clean += cc[0] - inc[0]
                gap_bad += cb[0] - inc[0]
            print(f"  {m:5s} {c:15s} sample {s_cor}: clean notes kept {keep_clean}/{len(files)} (gap {gap_clean:+d})"
                  f" | CORRUPTED notes accepted {keep_bad}/{len(files)} (gap {gap_bad:+d}; ties {tie_bad})")
