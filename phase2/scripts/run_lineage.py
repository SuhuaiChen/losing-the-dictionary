"""Run one Phase 2 lineage (arm A, B or C) and record its spend in the ledger under a stage.

The 2B pilot setting (researcher's decision of 2026-12-08: notes off) is the default:
English, schedule G0 -> G1 -> G2, limits 5/9/14 bytes, no notes between players, audit of
3 retention + 6 novel + 3 common scenes plus the missing-message probe, block seed 151.

Usage (from GlossoGen/, which has the SDK and the .env with the API key):
  VIRTUAL_ENV= uv run --no-sync python ../phase2/scripts/run_lineage.py --stage 2B --arm B --max-usd 5
  add --mock to check the plumbing offline with the scripted oracle (no API calls, no ledger entry)
  re-run with --run-dir <existing dir> to resume an interrupted lineage (finished generations are kept)
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE2 = HERE.parent
sys.path.insert(0, str(PHASE2))
sys.path.insert(0, str(HERE))

import ledger  # noqa: E402
from environments.refgame2 import datasets  # noqa: E402
from lineage.client import AnthropicModel, MockModel  # noqa: E402
from lineage.controller import Lineage, LineageConfig  # noqa: E402

RUNS = PHASE2 / "runs"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--stage", required=True, choices=sorted(ledger.STAGE_CAPS))
    p.add_argument("--arm", required=True, choices=["A", "B", "C"])
    p.add_argument("--lang", default="en", choices=["en", "pt-BR"])
    p.add_argument("--seed", type=int, default=151)
    p.add_argument("--schedule", default="0,1,2")
    p.add_argument("--budgets", default="0:5,1:9,2:14")
    p.add_argument("--notes", default="off", choices=["on", "off"])
    p.add_argument("--audit-novel", type=int, default=6)
    p.add_argument("--max-usd", type=float, required=True)
    p.add_argument("--effort", default="medium")
    p.add_argument("--provider", default="openrouter", choices=["openrouter", "anthropic"])
    p.add_argument("--run-dir", default="")
    p.add_argument("--mock", action="store_true")
    a = p.parse_args()

    cfg = LineageConfig(block_seed=a.seed, arm=a.arm, lang=a.lang, schedule=[int(x) for x in a.schedule.split(",")],
                        budgets={int(k): int(v) for k, v in (x.split(":") for x in a.budgets.split(","))},
                        sizes=datasets.Sizes(audit_novel=a.audit_novel), discussion=a.notes == "on", max_usd=a.max_usd)
    tag = f"{a.arm}_{a.lang}_s{a.seed}_{a.budgets.replace(':', '-').replace(',', '_')}_notes{a.notes}"
    run_dir = Path(a.run_dir) if a.run_dir else RUNS / a.stage / ("mock" if a.mock else "") / f"{time.strftime('%Y%m%d-%H%M%S')}_{tag}"

    if a.mock:
        sys.path.insert(0, str(PHASE2 / "tests"))
        from test_lineage import Oracle  # noqa: PLC0415

        lin = Lineage(cfg, MockModel(lambda *x: None), run_dir)
        lin.model = MockModel(Oracle(lin.block, lang=a.lang))
        lin.caller.model = lin.model
    else:
        from dotenv import load_dotenv  # noqa: PLC0415

        load_dotenv(PHASE2.parent / "GlossoGen" / ".env")
        ledger.check(a.stage, a.max_usd)
        lin = Lineage(cfg, AnthropicModel("claude-opus-5-5", effort=a.effort, provider=a.provider), run_dir)
    print(f"[{a.stage}] arm {a.arm} -> {run_dir}; stage spent ${ledger.spent(a.stage):.3f}", flush=True)
    summary = None
    try:
        summary = lin.run()
    finally:
        if not a.mock:
            ledger.record(a.stage, tag, lin.caller.spent, run_dir=str(run_dir.relative_to(PHASE2)), calls=lin.caller.calls,
                          model="claude-opus-5-5", effort=a.effort, provider=a.provider, crashed=summary is None)
    gens = []
    for g in range(len(cfg.schedule)):
        f = run_dir / f"g{g}" / "done.json"
        if f.exists():
            s = json.loads(f.read_text())
            gens.append({b: (s[b]["exact"], s[b]["n"]) for b in ("cold_start", "adaptation", "audit_retention", "audit_novel", "audit_common") if s.get(b)}
                        | {"probes": s.get("probes"), "selection": (s.get("selection") or {}).get("accepted")})
    print(json.dumps({**summary, "generations": gens}, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
