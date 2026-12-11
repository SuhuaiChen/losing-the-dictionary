"""Stage 2C tables: per lineage x generation, per arm totals, and paired block-level differences.

The unit is the lineage (a matched seed block per arm), never a message or a generation: block-level
paired differences are shown per block with their denominators, and no significance is claimed.
Usage: python3 phase2/scripts/analyze_2c.py [--stage 2C]  -> prints markdown; writes runs/<stage>/summary.json
"""

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

PHASE2 = Path(__file__).resolve().parents[1]
BLOCKS = ("cold_start", "adaptation", "audit_retention", "audit_novel", "audit_common")
SHORT = {"cold_start": "cold", "adaptation": "adapt", "audit_retention": "retain", "audit_novel": "novel", "audit_common": "common"}


def lineages(stage: str):
    for d in sorted((PHASE2 / "runs" / stage).glob("2026*_*_s*")):
        m = re.search(r"_([ABC])_([A-Za-z-]+?)_s(\d+)_", d.name)
        if not m:
            continue
        gens = []
        for g in range(3):
            f = d / f"g{g}" / "done.json"
            if not f.exists():
                gens.append(None)
                continue
            s = json.loads(f.read_text())
            ev = [json.loads(x) for x in (d / f"g{g}" / "events.jsonl").read_text().splitlines()]
            cand = next((e for e in ev if e.get("kind") == "candidate"), None)
            cost = sum(e.get("cost_usd") or 0 for e in ev if e.get("kind") == "call")
            gens.append({b: (s[b]["exact"], s[b]["n"], s[b].get("abstained", 0)) for b in BLOCKS if s.get(b)}
                        | {"selection": (s.get("selection") or {}).get("accepted"),
                           "sel_scores": (s.get("selection") or {}).get("scores"),
                           "valid": cand.get("valid") if cand else None, "retried": cand.get("retried") if cand else None,
                           "cost": cost})
        yield {"arm": m[1], "lang": m[2], "seed": int(m[3]), "dir": d.name, "gens": gens, "complete": all(gens)}


def frac(x):
    return f"{x[0]}/{x[1]}" if x else "–"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--stage", default="2C")
    p.add_argument("--pair-with", default="", help="e.g. 2C: pair each lineage with the same seed and arm in that stage")
    a = p.parse_args()
    rows = list(lineages(a.stage))
    incomplete = [r["dir"] for r in rows if not r["complete"]]
    out = ["## Per lineage and generation", "",
           "| seed | arm | gen | " + " | ".join(SHORT[b] for b in BLOCKS) + " | packet valid (retried) | accepted | cost |",
           "|---|---|---|" + "---|" * len(BLOCKS) + "---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["seed"], r["arm"])):
        for g, x in enumerate(r["gens"]):
            if x is None:
                out.append(f"| {r['seed']} | {r['arm']} | g{g} | missing |")
                continue
            v = "–" if x["valid"] is None else f"{'yes' if x['valid'] else 'no'}{' (r)' if x['retried'] else ''}"
            acc = "–" if x["selection"] is None else ("yes" if x["selection"] else "no")
            out.append(f"| {r['seed']} | {r['arm']} | g{g} | " + " | ".join(frac(x.get(b)) for b in BLOCKS)
                       + f" | {v} | {acc} | ${x['cost']:.2f} |")

    # Arm totals over generations 1-2 (after the first transmission); g0 is common ground for all arms.
    out += ["", "## Arm totals, generations 1–2 (after transmission), summed over blocks", "",
            "| arm | complete lineages | " + " | ".join(SHORT[b] for b in BLOCKS) + " | cost/lineage |", "|---|---|" + "---|" * len(BLOCKS) + "---|"]
    by_arm = defaultdict(list)
    for r in rows:
        if r["complete"]:
            by_arm[r["arm"]].append(r)
    summary = {"arms": {}, "paired": {}}
    for arm in "ABC":
        rs = by_arm.get(arm, [])
        tot = {b: [0, 0] for b in BLOCKS}
        for r in rs:
            for x in r["gens"][1:]:
                for b in BLOCKS:
                    if x and x.get(b):
                        tot[b][0] += x[b][0]; tot[b][1] += x[b][1]
        cost = sum(x["cost"] for r in rs for x in r["gens"] if x) / max(len(rs), 1)
        summary["arms"][arm] = {"lineages": len(rs), **{b: tot[b] for b in BLOCKS}, "cost_per_lineage": cost}
        out.append(f"| {arm} | {len(rs)} | " + " | ".join(frac(tot[b]) for b in BLOCKS) + f" | ${cost:.2f} |")

    # Paired, per block: exact successes in g1+g2 for cold start, adaptation and novel audit.
    out += ["", "## Paired by block: exact successes in g1+g2 (cold start · adaptation · novel audit)", "",
            "| seed | A | B | C | C−B | B−A |", "|---|---|---|---|---|---|"]
    seeds = sorted({r["seed"] for r in rows})
    for s in seeds:
        cell = {}
        for r in rows:
            if r["seed"] == s and r["complete"]:
                cell[r["arm"]] = [sum(x[b][0] for x in r["gens"][1:] if x and x.get(b)) for b in ("cold_start", "adaptation", "audit_novel")]
        fmt = lambda v: "·".join(map(str, v)) if v else "–"  # noqa: E731
        diff = lambda u, v: "·".join(f"{p - q:+d}" for p, q in zip(u, v)) if u and v else "–"  # noqa: E731
        out.append(f"| {s} | {fmt(cell.get('A'))} | {fmt(cell.get('B'))} | {fmt(cell.get('C'))} | {diff(cell.get('C'), cell.get('B'))} | {diff(cell.get('B'), cell.get('A'))} |")
        summary["paired"][s] = cell
    if a.pair_with:
        other_rows = {(r["seed"], r["arm"]): r for r in lineages(a.pair_with) if r["complete"]}
        out += ["", f"## Paired with {a.pair_with} on the same seed and arm: g1+g2 (cold start · practice · novel audit)", "",
                f"| seed | arm | {a.stage} | {a.pair_with} | {a.stage} − {a.pair_with} |", "|---|---|---|---|---|"]
        for r in sorted(rows, key=lambda r: (r["seed"], r["arm"])):
            o = other_rows.get((r["seed"], r["arm"]))
            if not r["complete"] or o is None:
                continue
            v = lambda x: [sum(g[b][0] for g in x["gens"][1:] if g and g.get(b)) for b in ("cold_start", "adaptation", "audit_novel")]  # noqa: E731
            u, w = v(r), v(o)
            out.append(f"| {r['seed']} | {r['arm']} | {'·'.join(map(str, u))} | {'·'.join(map(str, w))} | "
                       + "·".join(f"{x - y:+d}" for x, y in zip(u, w)) + " |")
    if incomplete:
        out += ["", "Incomplete lineages (shown above, left out of totals and pairs): " + ", ".join(incomplete)]
    print("\n".join(out))
    (PHASE2 / "runs" / a.stage / "summary.json").write_text(json.dumps({"rows": rows, **summary}, indent=1, default=str))


if __name__ == "__main__":
    main()
