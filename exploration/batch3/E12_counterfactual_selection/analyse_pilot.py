"""E12 pilot analysis (stdlib, read-only): outcome classes by model, and how many logged selection
decisions would change if ONLY the replayed refusals took their rule-removed outcome (everything else
as logged). Selector rank as in phase2 controller: (exact, retention_exact, -mean_bytes_success,
-packet_bytes); the candidate must be strictly better."""
import collections, glob, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
run = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(sorted(glob.glob(str(HERE / "runs" / "2*" / "results.jsonl")))[-1])
rows = [json.loads(l) for l in run.read_text().splitlines()]
print("run:", run.parent.name, "| spent $", round(sum(r["cost_usd"] for r in rows), 4))
by = collections.defaultdict(collections.Counter)
for r in rows: by[(r["model"][7:], r["lang"])][r["class"]] += 1
for k, v in sorted(by.items()): print(k, dict(v))
tot = collections.Counter(r["class"] for r in rows); print("ALL", dict(tot))
new = {(r["file"], r["episode"]): r for r in rows}
def rank(recs, packet_bytes):
    ok = [x for x in recs if x["exact"]]
    mb = sum(x["bytes"] for x in ok) / len(ok) if ok else 0
    return (len(ok), sum(1 for x in ok if x["retention"]), -mb, -packet_bytes)
flips, steps, changed = [], 0, 0
for f in sorted({r["file"] for r in rows}):
    sides = collections.defaultdict(list); orig = collections.defaultdict(list); sel = None
    for l in (ROOT / f).read_text().splitlines():
        e = json.loads(l)
        if e.get("kind") == "scored" and str(e.get("phase", "")).startswith("selection_"):
            side = e["phase"].split("_")[1]
            ex = ex0 = e["exact"] in (True, "True")
            if side == "incumbent" and (f, str(e["episode"])) in new:
                ex = new[(f, str(e["episode"]))]["exact"]
            m = e.get("measures") or {}
            if isinstance(m, str): m = {}
            orig[side].append({"exact": ex0, "retention": e.get("retention") in (True, "True"), "bytes": (e.get("measures") or {}).get("bytes") or 0 if isinstance(e.get("measures"), dict) else 0})
            sides[side].append({"exact": ex, "retention": e.get("retention") in (True, "True"), "bytes": m.get("bytes") or 0})
        if e.get("kind") in ("community_selection", "selection"): sel = e
    if sel is None: continue
    sc = sel["scores"] if isinstance(sel["scores"], dict) else {}
    pb = {s: sc.get(s, {}).get("packet_bytes", 0) for s in ("incumbent", "candidate")}
    steps += 1
    repro = (rank(orig["candidate"], pb["candidate"]) > rank(orig["incumbent"], pb["incumbent"])) == (sel["accepted"] in (True, "True"))
    if not repro: print("  WARNING: logged decision not reproduced:", f)
    gain = sum(a["exact"] for a in sides["incumbent"]) - sum(a["exact"] for a in orig["incumbent"])
    print(f"  {f[:75]:75s} old-notes exact {sum(a['exact'] for a in orig['incumbent'])}->{sum(a['exact'] for a in sides['incumbent'])}  updated {sum(a['exact'] for a in sides['candidate'])}")
    accepted_new = rank(sides["candidate"], pb["candidate"]) > rank(sides["incumbent"], pb["incumbent"])
    logged = sel["accepted"] in (True, "True")
    if accepted_new != logged: flips.append((f, logged, accepted_new))
print(f"selection steps touched: {steps}; decisions that change (candidate accepted logged -> after): {len(flips)}")
for x in flips: print("  ", x)
