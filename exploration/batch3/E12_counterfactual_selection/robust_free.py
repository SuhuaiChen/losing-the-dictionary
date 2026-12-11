"""E12 free robustness (stdlib, read-only): (1) lineage-cluster bootstrap intervals for the Opus
documentation gap and keep-updated count in A/B/C; (2) decisions under an alternative tie rule
(exact ties broken by a fair coin, reported as expected keep-updated)."""
import collections, glob, json, random, re
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
latest = lambda tag: Path(sorted(glob.glob(str(HERE / "runs" / f"2*_{tag}" / "results.jsonl")))[-1])
rows = [r for p in (latest("full_AB"), latest("full_C")) for r in map(json.loads, p.read_text().splitlines()) if "class" in r]
def rank(recs, pb):
    ok = [x for x in recs if x["exact"]]; mb = sum(x["bytes"] for x in ok) / len(ok) if ok else 0
    return (len(ok), sum(1 for x in ok if x["retention"]), -mb, -pb)
steps = {}
for f in sorted({r["file"] for r in rows if "opus" in r["model"]}):
    eps, sel = [], None
    for l in (ROOT / f).read_text().splitlines():
        e = json.loads(l)
        if e.get("kind") in ("community_selection", "selection"): sel = e
        if e.get("kind") == "scored" and str(e.get("phase", "")).startswith("selection_"):
            m = e.get("measures") if isinstance(e.get("measures"), dict) else {}
            eps.append((e["phase"], str(e["episode"]), e.get("retention") in (True, "True"), m.get("bytes") or 0, e["exact"] in (True, "True")))
    pb = {s: sel["scores"][s]["packet_bytes"] for s in ("incumbent", "candidate")}
    per = {}
    for c in ("A_rule_kept", "B_rule_removed", "C_calibrated"):
        lk = {(r["phase"], str(r["episode"])): r["exact"] for r in rows if r["file"] == f and r["condition"] == c}
        side = {s: [{"exact": lk.get((p, ep), lg), "retention": rt, "bytes": b} for p, ep, rt, b, lg in eps if p.endswith(s)] for s in ("incumbent", "candidate")}
        ri, rc = rank(side["incumbent"], pb["incumbent"]), rank(side["candidate"], pb["candidate"])
        old, new = ri[0], rc[0]
        coin = 1.0 if new > old else (0.5 if new == old else 0.0)
        per[c] = {"keep": rc > ri, "gap": new - old, "coin": coin}
    steps[f] = per
lineage = lambda f: re.sub(r"/g\d/events\.jsonl$", "", f)
clusters = collections.defaultdict(list)
for f in steps: clusters[lineage(f)].append(f)
print(f"Opus steps {len(steps)} in {len(clusters)} lineages")
C = ("A_rule_kept", "B_rule_removed", "C_calibrated")
for c in C:
    print(f"  {c[0]}: keep-updated {sum(steps[f][c]['keep'] for f in steps)}/{len(steps)}, gap {sum(steps[f][c]['gap'] for f in steps)}, "
          f"coin-flip ties -> expected keep-updated {sum(steps[f][c]['coin'] for f in steps):.1f}")
rng = random.Random(20261210); keys = list(clusters); B = 10000
stats = collections.defaultdict(list)
for _ in range(B):
    fs = [f for k in (rng.choice(keys) for _ in keys) for f in clusters[k]]
    g = {c: sum(steps[f][c]["gap"] for f in fs) for c in C}
    stats["gapA-gapB"].append(g["A_rule_kept"] - g["B_rule_removed"])
    stats["gapA-gapC"].append(g["A_rule_kept"] - g["C_calibrated"])
    stats["gapC-gapB"].append(g["C_calibrated"] - g["B_rule_removed"])
    stats["share_kept_by_C"].append((g["C_calibrated"] - g["B_rule_removed"]) / max(1, g["A_rule_kept"] - g["B_rule_removed"]))
    stats["keepA-keepB"].append(sum(steps[f]["A_rule_kept"]["keep"] - steps[f]["B_rule_removed"]["keep"] for f in fs))
print("lineage-cluster bootstrap, 95% intervals (10,000 resamples):")
for k, v in stats.items():
    v.sort(); print(f"  {k:16s} median {v[B // 2]:.2f}  [{v[int(.025 * B)]:.2f}, {v[int(.975 * B)]:.2f}]  P(<=0) {sum(x <= 0 for x in v) / B:.4f}")
