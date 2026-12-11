"""E12: three conditions side by side (A rule kept, B rule removed, C calibrated rule), plus the pooled
G2/G3 repeats (stdlib, read-only). Selector rank as in the phase2 controller."""
import collections, glob, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
latest = lambda tag: Path(sorted(glob.glob(str(HERE / "runs" / f"2*_{tag}" / "results.jsonl")))[-1])
load = lambda p: [r for r in map(json.loads, p.read_text().splitlines()) if "class" in r]
main_rows = load(latest("full_AB")) + load(latest("full_C"))
late_rows = load(latest("late_rep"))
print("spent: full_AB+full_C $%.4f, late_rep $%.4f" % (sum(r["cost_usd"] for r in main_rows), sum(r["cost_usd"] for r in late_rows)))


def rank(recs, pb):
    ok = [x for x in recs if x["exact"]]
    mb = sum(x["bytes"] for x in ok) / len(ok) if ok else 0
    return (len(ok), sum(1 for x in ok if x["retention"]), -mb, -pb)


STEPS = {}
for f in sorted({r["file"] for r in main_rows}):
    eps, sel = [], None
    for l in (ROOT / f).read_text().splitlines():
        e = json.loads(l)
        if e.get("kind") in ("community_selection", "selection"):
            sel = e
        if e.get("kind") == "scored" and str(e.get("phase", "")).startswith("selection_"):
            m = e.get("measures") if isinstance(e.get("measures"), dict) else {}
            eps.append({"phase": e["phase"], "ep": str(e["episode"]), "retention": e.get("retention") in (True, "True"),
                        "bytes": m.get("bytes") or 0, "logged": e["exact"] in (True, "True")})
    pb = {s: sel["scores"][s]["packet_bytes"] for s in ("incumbent", "candidate")}
    STEPS[f] = (eps, pb, sel["accepted"] in (True, "True"))


def decide(f, lookup):
    eps, pb, _ = STEPS[f]
    side = {s: [{"exact": lookup.get((x["phase"], x["ep"]), x["logged"]), "retention": x["retention"], "bytes": x["bytes"]}
                for x in eps if x["phase"].endswith(s)] for s in ("incumbent", "candidate")}
    return rank(side["candidate"], pb["candidate"]) > rank(side["incumbent"], pb["incumbent"]), \
        sum(x["exact"] for x in side["incumbent"]), sum(x["exact"] for x in side["candidate"])


model_of = {r["file"]: r["model"][7:-4] for r in main_rows}
print("\n== Selection, one sample per reading (39 steps)")
for grp in ("opus", "sonnet", "haiku"):
    fs = [f for f in STEPS if model_of[f] == grp]
    line = []
    for c in ("A_rule_kept", "B_rule_removed", "C_calibrated"):
        lk = {f: {(r["phase"], str(r["episode"])): r["exact"] for r in main_rows if r["file"] == f and r["condition"] == c} for f in fs}
        d = [decide(f, lk[f]) for f in fs]
        line.append(f"{c[0]}: keep-updated {sum(x[0] for x in d):>2}/{len(fs)} gap {sum(x[2] - x[1] for x in d):>3}")
    print(f"  {grp:7s} " + " | ".join(line))

print("\n== Opus readings: correct / wrong / cannot tell  (wrong share of answers)")
for side in ("incumbent", "candidate"):
    for who in ("newcomer", "staying"):
        cells = []
        for c in ("A_rule_kept", "B_rule_removed", "C_calibrated"):
            k = collections.Counter(r["class"] for r in main_rows if "opus" in r["model"] and r["condition"] == c
                                    and r["phase"].endswith(side) and (("@sel" in str(r["receiver"])) == (who == "newcomer")))
            ans = k["correct"] + k["wrong"]
            cells.append(f"{c[0]} {k['correct']:>3}/{k['wrong']:>3}/{k['cannot_tell']:>3} ({100 * k['wrong'] / max(ans, 1):.0f}%)")
        print(f"  {'old' if side == 'incumbent' else 'updated':7s} notes, {who:8s} reads: " + " | ".join(cells))

print("\n== G2/G3 steps: pooled readings (original sample + 3 repeats per condition)")
late_files = sorted({r["file"] for r in late_rows})
pool = [r for r in main_rows if r["file"] in late_files and r["condition"] != "C_calibrated"] + late_rows
for side in ("incumbent", "candidate"):
    for c in ("A_rule_kept", "B_rule_removed"):
        k = collections.Counter(r["class"] for r in pool if r["condition"] == c and r["phase"].endswith(side))
        ans = k["correct"] + k["wrong"]
        print(f"  {'old' if side == 'incumbent' else 'updated':7s} notes {c[0]}: correct {k['correct']:>3} wrong {k['wrong']:>3} "
              f"cannot {k['cannot_tell']:>3}  (wrong share of answers {100 * k['wrong'] / max(ans, 1):.0f}%)")
print("  decisions per sample (keep updated?)")
for f in late_files:
    out = []
    for c in ("A_rule_kept", "B_rule_removed"):
        ds = []
        for s in range(4):
            src = [r for r in main_rows if r["file"] == f and r["condition"] == c] if s == 0 else \
                  [r for r in late_rows if r["file"] == f and r["condition"] == c and r.get("sample") == s - 1]
            d = decide(f, {(r["phase"], str(r["episode"])): r["exact"] for r in src})
            ds.append(f"{'Y' if d[0] else 'n'}{d[1]}-{d[2]}")
        out.append(f"{c[0]}: " + " ".join(ds))
    print(f"  {re.sub(r'.*/runs/', '', f)[:58]:58s} " + " | ".join(out))
