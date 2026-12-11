"""E11 analysis (no model calls): per-generation outcomes and an error taxonomy for the new Sonnet seed
(b393) beside E00's Sonnet b391 (same configuration). Writes analysis/e11_summary.json."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

B2 = Path(__file__).resolve().parents[1]
X = B2.parent


def gen_dirs(root: Path) -> dict[int, Path]:
    out = {}
    for p in sorted(root.glob("**/g[0-9]")):
        if p.is_dir() and (p / "events.jsonl").exists():
            out.setdefault(int(p.name[1:]), p)
    return out


def analyse_gen(gdir: Path) -> dict:
    ev = [json.loads(x) for x in (gdir / "events.jsonl").read_text().splitlines()]
    sc = [e for e in ev if e["kind"] == "scored"]
    calls = [e for e in ev if e["kind"] == "call"]
    by = {}
    for ph in sorted({e["phase"] for e in sc}):
        rs = [e for e in sc if e["phase"] == ph]
        by[ph] = {"n": len(rs), "exact": sum(e["exact"] for e in rs), "errors": dict(Counter(e.get("error") for e in rs if not e["exact"]))}
    return {"phases": by, "calls": len(calls), "cost": round(sum(e.get("cost_usd", 0) for e in calls), 4),
            "provider_refusals": sum(e.get("stop_reason") == "refusal" for e in calls),
            "api_errors": sum(bool(e.get("error")) for e in calls),
            "memory_rejected": sum(e["kind"] == "memory_rejected" for e in ev),
            "practice_messages": [(e["sender"], e["message"], int(e["exact"]), e.get("error"), e.get("answer_text"))
                                  for e in sc if e["phase"] in ("cold_start", "adaptation")],
            "novel_messages": [(e["sender"], e["message"], int(e["exact"]), e.get("error")) for e in sc if e["phase"].startswith("audit_novel")],
            "done": json.loads((gdir / "done.json").read_text()) if (gdir / "done.json").exists() else None}


def main() -> None:
    out = {}
    runs = sorted(p for p in (B2 / "E11_sonnet_replication" / "runs").glob("2*_sonnet_b393") if p.is_dir())
    if runs:
        out["E11_b393"] = {g: analyse_gen(d) for g, d in gen_dirs(runs[-1]).items()}
    e00 = X / "E00_sonnet_emergence" / "runs" / "20261210-002131_sonnet_b391"
    out["E00_b391"] = {0: analyse_gen(e00 / "shared" / "g0_b391")}
    g1 = e00 / "sonnet_B_b391_g1" / "g1"
    if g1.exists():
        out["E00_b391"][1] = analyse_gen(g1)
    (B2 / "analysis" / "e11_summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    for k, gens in out.items():
        for g, v in sorted(gens.items()):
            print(k, f"G{g}", {ph: f"{x['exact']}/{x['n']} {x['errors']}" for ph, x in v["phases"].items()},
                  "refusals", v["provider_refusals"], "memrej", v["memory_rejected"], "cost", v["cost"])


if __name__ == "__main__":
    main()
