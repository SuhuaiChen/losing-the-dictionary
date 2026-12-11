"""E12 full analysis (stdlib, read-only): all 39 selection steps recomputed three ways (logged, A rule
kept, B rule removed), with every reception replaced by its replay in that condition. Selector rank as
in the phase2 controller: (exact, retention_exact, -mean_bytes_success, -packet_bytes); the candidate
(updated notes) is accepted only if strictly better. Usage: analyse_full.py [results.jsonl]"""
import collections, glob, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
run = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(sorted(glob.glob(str(HERE / "runs" / "2*_full_AB" / "results.jsonl")))[-1])
rows = [json.loads(l) for l in run.read_text().splitlines()]
exc = [r for r in rows if "exception" in r]
rows = [r for r in rows if "class" in r]
rep = {(r["condition"], r["file"], r["phase"], str(r["episode"])): r for r in rows}
print(f"run {run.parent.name}: {len(rows)} replies, {len(exc)} exceptions, spent ${sum(r['cost_usd'] for r in rows):.4f}")

# 1. reception outcomes by model, side and receiver
def key(r):
    side = "old notes" if r["phase"].endswith("incumbent") else "updated notes"
    who = "newcomer reads" if "@sel" in str(r["receiver"]) else "staying player reads"
    return (r["model"][7:-4], side, who)
tab = collections.defaultdict(lambda: {c: collections.Counter() for c in ("logged", "A", "B")})
for r in rows:
    if r["condition"] != "A_rule_kept":
        continue
    k = key(r)
    lg = "correct" if r["logged_exact"] else ("cannot_tell" if r["logged_error"] == "abstained" else "wrong")
    tab[k]["logged"][lg] += 1
    tab[k]["A"][r["class"]] += 1
    b = rep.get(("B_rule_removed", r["file"], r["phase"], str(r["episode"])))
    if b:
        tab[k]["B"][b["class"]] += 1
print("\nreceptions: correct / wrong / cannot tell (invalid)")
for k in sorted(tab):
    f = lambda c: f"{c['correct']:>3} /{c['wrong']:>3} /{c['cannot_tell']:>3}" + (f" ({c['invalid']})" if c['invalid'] else "")
    print(f"  {k[0]:7s} {k[1]:13s} {k[2]:20s} logged {f(tab[k]['logged'])} | A {f(tab[k]['A'])} | B {f(tab[k]['B'])}")

# 2. selection recomputed
def rank(recs, pb):
    ok = [x for x in recs if x["exact"]]
    mb = sum(x["bytes"] for x in ok) / len(ok) if ok else 0
    return (len(ok), sum(1 for x in ok if x["retention"]), -mb, -pb)

files = sorted({r["file"] for r in rows})
res = collections.defaultdict(list)
for f in files:
    sides = {c: collections.defaultdict(list) for c in ("logged", "A", "B")}
    sel = None
    for l in (ROOT / f).read_text().splitlines():
        e = json.loads(l)
        if e.get("kind") in ("community_selection", "selection"):
            sel = e
        if e.get("kind") != "scored" or not str(e.get("phase", "")).startswith("selection_"):
            continue
        side = e["phase"].split("_")[1]
        m = e.get("measures") if isinstance(e.get("measures"), dict) else {}
        base = {"retention": e.get("retention") in (True, "True"), "bytes": m.get("bytes") or 0}
        lg = e["exact"] in (True, "True")
        sides["logged"][side].append({**base, "exact": lg})
        for c, cname in (("A", "A_rule_kept"), ("B", "B_rule_removed")):
            r = rep.get((cname, f, e["phase"], str(e["episode"])))
            sides[c][side].append({**base, "exact": r["exact"] if r else lg})
    if sel is None:
        continue
    pb = {s: (sel.get("scores") or {}).get(s, {}).get("packet_bytes", 0) for s in ("incumbent", "candidate")}
    model = next(r["model"] for r in rows if r["file"] == f)[7:-4]
    for c in ("logged", "A", "B"):
        inc, cand = sides[c]["incumbent"], sides[c]["candidate"]
        acc = rank(cand, pb["candidate"]) > rank(inc, pb["incumbent"])
        res[c].append({"file": f, "model": model, "accepted": acc, "old": sum(x["exact"] for x in inc),
                       "new": sum(x["exact"] for x in cand)})
    assert res["logged"][-1]["accepted"] == (sel["accepted"] in (True, "True")), f"logged decision not reproduced: {f}"
print(f"\nselection steps: {len(res['logged'])} (all logged decisions reproduced)")
for grp in ("all", "opus", "sonnet", "haiku"):
    line = []
    for c in ("logged", "A", "B"):
        xs = [x for x in res[c] if grp == "all" or x["model"] == grp]
        old, new, acc = sum(x["old"] for x in xs), sum(x["new"] for x in xs), sum(x["accepted"] for x in xs)
        line.append(f"{c}: old {old:>3} new {new:>3} gap {new - old:>3} keep-updated {acc:>2}/{len(xs)}")
    print(f"  {grp:7s} " + " | ".join(line))
flipAB = [(a["file"], a["accepted"], b["accepted"]) for a, b in zip(res["A"], res["B"]) if a["accepted"] != b["accepted"]]
print(f"\ndecisions that differ between A and B: {len(flipAB)}")
for x in flipAB:
    print("  ", x)
