"""Phase 2 spending ledger and caps (phase_2.md section 13). Every paid call is recorded here.

Caps are ceilings per stage; reallocation between stages needs the researcher's approval and a
recorded revised plan. The phase total is $100, subject to the actual account balance, which
this ledger cannot see: the researcher confirms it before paid calls.
"""

import json
import time
from pathlib import Path

LEDGER = Path(__file__).resolve().parents[1] / "ledger.jsonl"
STAGE_CAPS = {"2A": 10.0, "2B": 15.0, "2C": 40.0, "2D": 15.0, "2E": 15.0, "reserve": 5.0}
PHASE_CAP = 100.0
PRIOR_PHASES_USD = 155.64  # Phase 0 51.39 + Phase 0.5 4.27 + Phase 1 99.98, from their ledgers


def spent(stage: str | None = None) -> float:
    if not LEDGER.exists():
        return 0.0
    total = 0.0
    for line in LEDGER.read_text().splitlines():
        if line.strip():
            entry = json.loads(line)
            if stage is None or entry["stage"] == stage:
                total += entry["cost_usd"]
    return total


def check(stage: str, bound_usd: float) -> None:
    """Refuse a launch whose worst-case cost would pass its stage cap or the phase cap."""
    if spent(stage) + bound_usd > STAGE_CAPS[stage] + 1e-9:
        raise SystemExit(f"refused: stage {stage} spent ${spent(stage):.3f} + bound ${bound_usd:.2f} > ${STAGE_CAPS[stage]}")
    if spent() + bound_usd > PHASE_CAP + 1e-9:
        raise SystemExit(f"refused: Phase 2 spent ${spent():.3f} + bound ${bound_usd:.2f} > ${PHASE_CAP}")


def record(stage: str, label: str, cost_usd: float, **extra) -> None:
    entry = {"stage": stage, "label": label, "cost_usd": round(cost_usd, 6),
             "time": time.strftime("%Y-%m-%dT%H:%M:%S"), **extra}
    with LEDGER.open("a") as handle:
        handle.write(json.dumps(entry) + "\n")
