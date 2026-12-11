"""Stage driver (generalised from run_2c.py, which is kept as the record of the 2C run): arms in
parallel within a block, blocks one after another.

Before each block, the lineage guards are sized so that their sum cannot pass the stage cap:
guard = min(4.50, (cap - spent) / number of arms). If that is below MIN_GUARD (a full C lineage measured $3.01
in 2B), the block is not started and the driver stops, so no lineage is cut short by a starved guard.
Run under caffeinate -i (from GlossoGen/), e.g. 2D:
  caffeinate -i uv run python ../phase2/scripts/run_blocks.py --stage 2D --lang pt-BR --seeds 201,202 --arms B,C
"""

import argparse
import subprocess
import sys
import time
from pathlib import Path

PHASE2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PHASE2 / "scripts"))
import ledger  # noqa: E402

MAX_GUARD, MIN_GUARD = 4.50, 3.40
LOGS = None


def say(msg: str) -> None:
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    with (LOGS / "driver.log").open("a") as f:
        f.write(line + "\n")


def main() -> None:
    global LOGS
    p = argparse.ArgumentParser()
    p.add_argument("--stage", required=True, choices=sorted(ledger.STAGE_CAPS))
    p.add_argument("--lang", required=True, choices=["en", "pt-BR"])
    p.add_argument("--seeds", required=True)
    p.add_argument("--arms", required=True)
    a = p.parse_args()
    STAGE, SEEDS, ARMS = a.stage, [int(x) for x in a.seeds.split(",")], a.arms.split(",")
    LOGS = PHASE2 / "runs" / STAGE / "logs"
    LOGS.mkdir(parents=True, exist_ok=True)
    for seed in SEEDS:
        left = ledger.STAGE_CAPS[STAGE] - ledger.spent(STAGE)
        guard = round(min(MAX_GUARD, left / len(ARMS) - 0.01), 2)
        if guard < MIN_GUARD:
            say(f"stop before block {seed}: {STAGE} spent ${ledger.spent(STAGE):.2f}, guard would be ${guard:.2f} < ${MIN_GUARD}")
            return
        say(f"block {seed}: launching {",".join(ARMS)} with guard ${guard:.2f} each; {STAGE} spent ${ledger.spent(STAGE):.2f}")
        procs = {}
        for arm in ARMS:
            out = (LOGS / f"s{seed}_{arm}.log").open("w")
            procs[arm] = subprocess.Popen(
                [sys.executable, str(PHASE2 / "scripts" / "run_lineage.py"), "--stage", STAGE, "--arm", arm, "--lang", a.lang,
                 "--seed", str(seed), "--max-usd", str(guard)], stdout=out, stderr=subprocess.STDOUT)
            time.sleep(2)  # distinct run-dir timestamps
        codes = {arm: p.wait() for arm, p in procs.items()}
        say(f"block {seed}: exit codes {codes}; {STAGE} spent ${ledger.spent(STAGE):.2f}")
    say(f"done; {STAGE} spent ${ledger.spent(STAGE):.2f}; phase 2 spent ${ledger.spent():.2f}")


if __name__ == "__main__":
    main()
