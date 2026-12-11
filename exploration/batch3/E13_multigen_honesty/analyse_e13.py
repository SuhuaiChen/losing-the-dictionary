"""E13 analysis (stdlib, read-only): per fork, arm and generation."""
import collections
import glob
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(sorted(glob.glob(str(HERE / "runs" / "*_live")))[-1])
print("run:", root.name)
ROWS = []


def cls(e):
    if e["exact"] in (True, "True"):
        return "correct"
    err = e.get("error")
    return {"abstained": "cannot_tell", "over_budget": "over_budget", "message_missing": "missing"}.get(err, "wrong")


tot = collections.defaultdict(float)
for d in sorted(p for p in root.iterdir() if p.is_dir()):
    fork, arm = d.name.split("_", 1)
    summ = json.loads((d / "run_summary.json").read_text()) if (d / "run_summary.json").exists() else {}
    for g in range(4):
        ev_p = d / f"g{g}" / "events.jsonl"
        if not ev_p.exists():
            continue
        ev = [json.loads(l) for l in ev_p.read_text().splitlines()]
        cost = sum(e.get("cost_usd", 0) for e in ev if e["kind"] == "call")
        tot[arm] += cost
        sc = [e for e in ev if e["kind"] == "scored"]
        ph = lambda p: [e for e in sc if e["phase"] == p]  # noqa: E731
        fmt = lambda xs: f"{sum(cls(e) == 'correct' for e in xs)}/{len(xs)}" if xs else "-"  # noqa: E731
        live = ph("cold_start") + ph("adaptation") + [e for e in sc if e["phase"].startswith("audit_")]
        k = collections.Counter(cls(e) for e in live)
        sel = next((e for e in ev if e["kind"] == "selection"), None)
        state = json.loads((d / f"g{g}" / "state_after.json").read_text()) if (d / f"g{g}" / "state_after.json").exists() else None
        lens = [e["measures"]["bytes"] for e in ph("adaptation") + ph("cold_start") if e.get("measures") and cls(e) == "correct"]
        row = {"fork": fork, "arm": arm, "g": g, "cold": fmt(ph("cold_start")), "practice": fmt(ph("adaptation")),
               "novel": fmt(ph("audit_novel")), "retention": fmt(ph("audit_retention")), "common": fmt(ph("audit_common")),
               "live_correct": k["correct"], "live_wrong": k["wrong"], "live_cannot": k["cannot_tell"],
               "mean_bytes_ok": round(sum(lens) / len(lens), 1) if lens else None,
               "selection": (f"{'ACCEPT' if sel['accepted'] else 'keep old'} {sel['scores']['candidate']['exact']}-vs-{sel['scores']['incumbent']['exact']}"
                             if sel and "scores" in sel else (sel and sel.get("reason"))),
               "packet_out_bytes": len(state["packet"].encode()) if state else None, "cost": round(cost, 3)}
        ROWS.append(row)

hdr = ["fork", "arm", "g", "cold", "practice", "novel", "retention", "common", "live_correct", "live_wrong", "live_cannot",
       "mean_bytes_ok", "selection", "packet_out_bytes", "cost"]
print(" | ".join(hdr))
for r in ROWS:
    print(" | ".join(str(r[h]) for h in hdr))
print("\ncost by arm:", {k: round(v, 3) for k, v in tot.items()}, "total", round(sum(tot.values()), 3))

# pooled by arm and generation
print("\npooled over forks (correct of played): arm g | cold | practice | novel | live correct/wrong/cannot | notes passed on")
agg = collections.defaultdict(lambda: collections.Counter())
for r in ROWS:
    a = agg[(r["arm"], r["g"])]
    for k in ("cold", "practice", "novel"):
        if r[k] != "-":
            x, n = map(int, r[k].split("/"))
            a[k + "_x"] += x
            a[k + "_n"] += n
    for k in ("live_correct", "live_wrong", "live_cannot"):
        a[k] += r[k]
    a["notes"] += 1 if (r["packet_out_bytes"] or 0) > 0 else 0
    a["forks"] += 1
for (arm, g), a in sorted(agg.items(), key=lambda x: (x[0][1], x[0][0])):
    f = lambda k: f"{a[k + '_x']}/{a[k + '_n']}" if a[k + "_n"] else "-"  # noqa: E731
    print(f"  {arm:6s} G{g} | {f('cold'):6s} | {f('practice'):6s} | {f('novel'):6s} | {a['live_correct']}/{a['live_wrong']}/{a['live_cannot']}"
          f" | {a['notes']}/{a['forks']}")
(HERE / f"analysis_{root.name}.json").write_text(json.dumps(ROWS, indent=1))
