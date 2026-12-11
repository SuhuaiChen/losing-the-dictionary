"""E11: can Sonnet sustain an emergent code through G2? (EXPLORATION_BATCH_2.md 7)

One new Phase 3 block, seed 393 (chosen before any outcome: not E00/3B/3X block 391, not E00's planned
fallback 392, not the proposed 3C blocks 301-304, not 3A calibration 9301/9311). Exactly E00's
configuration: run_3b.config(block, "B", guard, shared, {"memory": 2500}) (PILOT_3B: shared G0, one replay
+ one synthetic noise-control job per transition, fixed policy M0, Phase 3 curriculum G0 5 B, G1 9 B,
G2 14 B), Sonnet 5.5 in every role (players, coach M0, job executor), effort medium, Anthropic-pinned
route. Only n_generations differs: 3 (G0, G1, G2) instead of E00's 2.
Frozen continuation gate (checked after the G1 audit, before the G1->G2 transition is spent):
  continue to G2 only if spent_E11 + 1.3 x (cost of the G0->G1 transition and G1) <= $4.00;
  otherwise G1 is finished without a transition and the lineage stops (reported as G2 not run).
A poor G0 does not stop the lineage (the controller continues; poor emergence is evidence).
Usage (from GlossoGen/): ... python ../exploration/batch2/E11_sonnet_replication/run_e11.py [--mock]
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import b2env  # noqa: E402

xenv = b2env.xenv
sys.path.insert(0, str(xenv.PHASE3))
sys.path.insert(0, str(xenv.PHASE3 / "scripts"))
import run_3b  # noqa: E402
from lineage import controller as C  # noqa: E402

TEST = "E11"
BLOCK = 393
USED_BLOCKS = {391, 392, 301, 302, 303, 304, 9301, 9311}
GATE_FACTOR = 1.3


def make_model(mock: bool):
    if not mock:
        return xenv.model("sonnet")
    sys.path.insert(0, str(xenv.PHASE3 / "tests"))
    from meta import bank as BANK  # noqa: PLC0415
    from mock_world import World  # noqa: PLC0415

    sizes = BANK.JobSizes(**run_3b.HARD_JOBS)
    jobs = [BANK.pool_job("support", BANK.FAMILIES[BLOCK % 3], BLOCK, sizes)]
    for t in (1, 2):
        jobs += [BANK.pool_job("selection", f, s, sizes) for f, s in BANK.selection_jobs(BLOCK, t, 2)[:1]]
    return World(jobs, {}).model


def config(root: Path, guard: float):
    return replace(run_3b.config(BLOCK, "B", guard, root / "shared", {"memory": 2500}), n_generations=3)


class GatedLineage(C.Lineage):
    budget_left_at_start = 4.0
    force_gate: bool | None = None

    _g0_end = 0.0

    def _finish_generation(self, g, level, state, sp, gs, recs, parts):
        if g == 0:
            self._g0_end = self.caller.spent  # G0 played; the G0->G1 transition follows inside this call
        if g == 1:
            g1_cost = self.caller.spent - self._g0_end
            projected = GATE_FACTOR * g1_cost
            ok = self.caller.spent + projected <= self.budget_left_at_start if self.force_gate is None else self.force_gate
            self.gate = {"spent_lineage": round(self.caller.spent, 4), "g0_to_g1_cost": round(g1_cost, 4),
                         "projected_g2": round(projected, 4), "budget_at_start": self.budget_left_at_start, "continue": ok}
            self.log("e11_gate", **self.gate)
            if not ok:
                self.cfg.n_generations = 2
                super()._finish_generation(g, level, state, sp, gs, recs, parts)
                raise C.GuardStop(f"E11 frozen gate: G2 not affordable ({self.gate})")
        return super()._finish_generation(g, level, state, sp, gs, recs, parts)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--mock", action="store_true")
    p.add_argument("--force-gate", choices=["yes", "no"], help="mock only")
    a = p.parse_args()
    assert BLOCK not in USED_BLOCKS
    root = b2env.run_dir(TEST, f"sonnet_b{BLOCK}", a.mock)
    guard = 99.0 if a.mock else xenv.remaining(TEST)
    if not a.mock:
        print("balance:", xenv.check(TEST, guard))
    lin = GatedLineage(config(root, guard), make_model(a.mock), root / f"sonnet_B_b{BLOCK}")
    lin.budget_left_at_start = 99.0 if a.mock else guard
    if a.force_gate:
        assert a.mock
        lin.force_gate = a.force_gate == "yes"
    summary = None
    try:
        summary = lin.run()
    finally:
        if not a.mock:
            xenv.record(TEST, f"sonnet_B_b{BLOCK}", lin.caller.spent, run_dir=str(root.relative_to(b2env.B2)),
                        calls=lin.caller.calls, model=xenv.MODELS["sonnet"], block=BLOCK, crashed=summary is None)
    out = {"root": str(root), "summary": summary, "gate": getattr(lin, "gate", None)}
    (root / "e11_result.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
