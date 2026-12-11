"""Stage 2C driver: EN, blocks 201-204, arms A/B/C in parallel within a block, blocks one after another.

Before each block, the three lineage guards are sized so that their sum cannot pass the 2C cap:
guard = min(4.50, (cap - spent) / 3). If that is below MIN_GUARD (a full C lineage measured $3.01
in 2B), the block is not started and the driver stops, so no lineage is cut short by a starved guard.
Run under caffeinate -i (from GlossoGen/): caffeinate -i uv run python ../phase2/scripts/run_2c.py
"""

import subprocess
import sys
import time
from pathlib import Path

PHASE2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PHASE2 / "scripts"))
import ledger  # noqa: E402

SEEDS = [201, 202, 203, 204]
ARMS = ["A", "B", "C"]
MAX_GUARD, MIN_GUARD = 4.50, 3.40
LOGS = PHASE2 / "runs" / "2C" / "logs"


def say(msg: str) -> None:
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    with (LOGS / "driver.log").open("a") as f:
        f.write(line + "\n")


def main() -> None:
    LOGS.mkdir(parents=True, exist_ok=True)
    for seed in SEEDS:
        left = ledger.STAGE_CAPS["2C"] - ledger.spent("2C")
        guard = round(min(MAX_GUARD, left / len(ARMS) - 0.01), 2)
        if guard < MIN_GUARD:
            say(f"stop before block {seed}: 2C spent ${ledger.spent('2C'):.2f}, guard would be ${guard:.2f} < ${MIN_GUARD}")
            return
        say(f"block {seed}: launching A/B/C with guard ${guard:.2f} each; 2C spent ${ledger.spent('2C'):.2f}")
        procs = {}
        for arm in ARMS:
            out = (LOGS / f"s{seed}_{arm}.log").open("w")
            procs[arm] = subprocess.Popen(
                [sys.executable, str(PHASE2 / "scripts" / "run_lineage.py"), "--stage", "2C", "--arm", arm, "--lang", "en",
                 "--seed", str(seed), "--max-usd", str(guard)], stdout=out, stderr=subprocess.STDOUT)
            time.sleep(2)  # distinct run-dir timestamps
        codes = {arm: p.wait() for arm, p in procs.items()}
        say(f"block {seed}: exit codes {codes}; 2C spent ${ledger.spent('2C'):.2f}")
    say(f"done; 2C spent ${ledger.spent('2C'):.2f}; phase 2 spent ${ledger.spent():.2f}")


if __name__ == "__main__":
    main()
