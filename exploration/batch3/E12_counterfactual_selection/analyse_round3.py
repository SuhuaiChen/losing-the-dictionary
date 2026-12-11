"""E12 round 3 (stdlib, read-only):
(1) three samples per reading per condition (original full run + 2 repeats): per-sample Opus results and
    a two-level bootstrap (resample lineages, then pick one of the three samples per reading);
(2) reader-model swap on the 33 Opus selection tests: Opus (original full run) vs Sonnet vs Haiku readers."""
import collections, glob, json, random, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
latest = lambda tag: Path(sorted(glob.glob(str(HERE / "runs" / f"2*_{tag}" / "results.jsonl")))[-1])
load = lambda tag: [r for r in map(json.loads, latest(tag).read_text().splitlines()) if "class" in r]
C3 = ("A_rule_kept", "B_rule_removed", "C_calibrated")
orig = load("full_AB") + load("full_C")
rep = load("rep2")
spent = {t: round(sum(r["cost_usd"] for r in load(t)), 4) for t in ("rep2", "xmodel_sonnet", "xmodel_haiku")}
print("spent this round:", spent, "total $%.4f" % sum(spent.values()))


def rank(recs, pb):
    ok = [x for x in recs if x["exact"]]
    mb = sum(x["bytes"] for x in ok) / len(ok) if ok else 0
    return (len(ok), sum(1 for x in ok if x["retention"]), -mb, -pb)


STEPS = {}
for f in sorted({r["file"] for r in orig}):
    eps, sel = [], None
    for l in (ROOT / f).read_text().splitlines():
        e = json.loads(l)
        if e.get("kind") in ("community_selection", "selection"):
            sel = e
        if e.get("kind") == "scored" and str(e.get("phase", "")).startswith("selection_"):
            m = e.get("measures") if isinstance(e.get("measures"), dict) else {}
            eps.append((e["phase"], str(e["episode"]), e.get("retention") in (True, "True"), m.get("bytes") or 0, e["exact"] in (True, "True")))
    STEPS[f] = (eps, {s: sel["scores"][s]["packet_bytes"] for s in ("incumbent", "candidate")})
MODEL = {r["file"]: r["model"][7:-4] for r in orig}
OPUS = [f for f in STEPS if MODEL[f] == "opus"]


def decide(f, lk):
    eps, pb = STEPS[f]
    side = {s: [{"exact": lk.get((p, ep), lg), "retention": rt, "bytes": b} for p, ep, rt, b, lg in eps if p.endswith(s)]
            for s in ("incumbent", "candidate")}
    ri, rc = rank(side["incumbent"], pb["incumbent"]), rank(side["candidate"], pb["candidate"])
    return rc > ri, rc[0] - ri[0]


def lookup(rows):
    d = collections.defaultdict(dict)
    for r in rows:
        d[(r["file"], r["condition"])][(r["phase"], str(r["episode"]))] = r["exact"]
    return d


# ---- (1) samples
samples = [lookup(orig), lookup([r for r in rep if r["sample"] == 0]), lookup([r for r in rep if r["sample"] == 1])]
print("\n== Opus, 33 selection tests, per sample: keep-updated / gap")
for c in C3:
    cells = []
    for s in samples:
        d = [decide(f, s[(f, c)]) for f in OPUS]
        cells.append(f"{sum(x[0] for x in d):>2}/33 gap {sum(x[1] for x in d):>3}")
    print(f"  {c:15s} " + " | ".join(cells))
print("\n== Opus readings, all 3 samples pooled: correct / wrong / cannot tell")
allr = orig + rep
for side in ("incumbent", "candidate"):
    for c in C3:
        k = collections.Counter(r["class"] for r in allr if r["file"] in OPUS and r["condition"] == c and r["phase"].endswith(side))
        ans = k["correct"] + k["wrong"]
        print(f"  {'old' if side == 'incumbent' else 'updated':7s} notes {c:15s} {k['correct']:>4} /{k['wrong']:>4} /{k['cannot_tell']:>4}   wrong share {100 * k['wrong'] / max(ans, 1):.0f}%")

# per-reading stability: same answer class in all 3 samples?
cls = collections.defaultdict(list)
for r in allr:
    if r["file"] in OPUS:
        cls[(r["condition"], r["file"], r["phase"], str(r["episode"]))].append(r["class"])
for c in C3:
    v = [x for k, x in cls.items() if k[0] == c and len(x) == 3]
    print(f"  stability {c:15s}: same class in all 3 samples for {sum(len(set(x)) == 1 for x in v)}/{len(v)} readings")

lineage = lambda f: re.sub(r"/g\d/events\.jsonl$", "", f)
clusters = collections.defaultdict(list)
for f in OPUS:
    clusters[lineage(f)].append(f)
keys, rng, B = list(clusters), random.Random(2026121003), 5000
reads = collections.defaultdict(dict)
for r in allr:
    if r["file"] in OPUS:
        reads[(r["file"], r["condition"])].setdefault((r["phase"], str(r["episode"])), []).append(r["exact"])
st = collections.defaultdict(list)
for _ in range(B):
    fs = [f for k in (rng.choice(keys) for _ in keys) for f in clusters[k]]
    g, kp = {}, {}
    for c in C3:
        res = [decide(f, {k2: rng.choice(v) for k2, v in reads[(f, c)].items()}) for f in fs]
        g[c], kp[c] = sum(x[1] for x in res), sum(x[0] for x in res)
    st["gap A-B"].append(g["A_rule_kept"] - g["B_rule_removed"])
    st["gap C-B"].append(g["C_calibrated"] - g["B_rule_removed"])
    st["gap A-C"].append(g["A_rule_kept"] - g["C_calibrated"])
    st["share kept by C"].append((g["C_calibrated"] - g["B_rule_removed"]) / max(1, g["A_rule_kept"] - g["B_rule_removed"]))
    st["decisions A-B"].append(kp["A_rule_kept"] - kp["B_rule_removed"])
    st["decisions A-C"].append(kp["A_rule_kept"] - kp["C_calibrated"])
print(f"\n== two-level bootstrap ({B}: lineages, then one of 3 samples per reading), 95% intervals")
for k, v in st.items():
    v.sort()
    print(f"  {k:16s} median {v[B // 2]:.2f}  [{v[int(.025 * B)]:.2f}, {v[int(.975 * B)]:.2f}]  P(<=0) {sum(x <= 0 for x in v) / B:.4f}")

# ---- (2) reader swap
print("\n== Reader-model swap on the 33 Opus selection tests (one sample each)")
readers = {"opus": orig, "sonnet": load("xmodel_sonnet"), "haiku": load("xmodel_haiku")}
for name, rows in readers.items():
    rows = [r for r in rows if r["file"] in OPUS]
    lk = lookup(rows)
    print(f"  reader {name}:")
    for c in C3:
        d = [decide(f, lk[(f, c)]) for f in OPUS]
        k = collections.Counter(r["class"] for r in rows if r["condition"] == c and r["phase"].endswith("incumbent"))
        ku = collections.Counter(r["class"] for r in rows if r["condition"] == c and r["phase"].endswith("candidate"))
        ans = k["correct"] + k["wrong"]
        print(f"    {c:15s} keep-updated {sum(x[0] for x in d):>2}/33 gap {sum(x[1] for x in d):>3} | old notes {k['correct']:>3}/{k['wrong']:>3}/{k['cannot_tell']:>3}"
              f" (wrong {100 * k['wrong'] / max(ans, 1):.0f}%) | updated notes {ku['correct']:>3}/{ku['wrong']:>3}/{ku['cannot_tell']:>3}")
