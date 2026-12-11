"""Exploration Batch 2: budget, ledger and paths (EXPLORATION_BATCH_2.md 2, 8).

Reuses Batch 1's xenv (no bytecode, Phase 3 provider-checked client, balance check) but points its
ledger and caps at Batch 2, so Batch 1's ledger is never read for limits or written to.
Researcher approval, 2026-12-10: "I approve a hard total spending cap of $24."
Per-test caps are the plan's section 2; no reallocation between tests.
"""

from __future__ import annotations

import sys
from pathlib import Path

B2 = Path(__file__).resolve().parent
sys.path.insert(0, str(B2.parent))
import xenv  # noqa: E402

xenv.LEDGER = B2 / "ledger.jsonl"
xenv.TEST_CAPS = {"E08": 4.0, "E09": 6.0, "E10": 10.0, "E11": 4.0}
xenv.BATCH_CAP = 24.0
xenv.ACCOUNT_RESERVE = 20.0
E09B_CAP = 2.0  # reserved inside E09 for the constructed-pool selector assay
E09A_CAP = 4.0  # E09A at most $4 initially

DIRS = {"E08": "E08_semantic_drift", "E09": "E09_rewriting_objectives", "E10": "E10_incomplete_inheritance",
        "E11": "E11_sonnet_replication"}


def spent_label(prefix: str) -> float:
    """Spend of ledger rows whose label starts with prefix (E09A / E09B sub-budgets)."""
    import json  # noqa: PLC0415

    if not xenv.LEDGER.exists():
        return 0.0
    return sum(json.loads(x)["cost_usd"] for x in xenv.LEDGER.read_text().splitlines()
               if x.strip() and json.loads(x)["label"].startswith(prefix))


def run_dir(test: str, label: str, mock: bool) -> Path:
    import time  # noqa: PLC0415

    d = B2 / DIRS[test] / "runs" / ("mock" if mock else "") / f"{time.strftime('%Y%m%d-%H%M%S')}_{label}"
    d.mkdir(parents=True, exist_ok=True)
    return d
