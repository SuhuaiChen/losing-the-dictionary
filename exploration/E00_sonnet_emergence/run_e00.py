"""E00: can Sonnet establish a code under the Phase 3 constraints? (EXPLORATION_BATCH_1_REVISED.md 4A)

Reuses Phase 3's controller and run_3b.py configuration unchanged, with the model set to Sonnet 5.5 in
every role: block 391's shared G0 (same seed, scenes, 5-byte cap, prompts, feedback, memory 2,500 and
scorer as the Opus 3B and Haiku 3X runs). Frozen decision rule (design/batch1_frozen.json):
  shared code = G0 practice >= 6/12 exact AND novel audit >= 4/8 exact
  - yes: continue one lineage to G1 with the fixed coach (arm B, Phase 3 transition as in 3B/3X)
  - no:  play a second matched G0 (block 392) with Sonnet, Haiku and Opus, budget permitting
Usage (from GlossoGen/): PYTHONDONTWRITEBYTECODE=1 VIRTUAL_ENV= uv run --no-sync python ../exploration/E00_sonnet_emergence/run_e00.py [--mock]
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import xenv  # noqa: E402  (first: no bytecode)

sys.path.insert(0, str(xenv.PHASE3))
sys.path.insert(0, str(xenv.PHASE3 / "scripts"))
import run_3b  # noqa: E402  (PILOT_3B / HARD_JOBS / config: the exact 3B/3X settings)
from lineage import controller as C  # noqa: E402

TEST = "E00"
CRITERION = {"practice_min": 6, "novel_min": 4}


def make_model(name: str, mock: bool, block: int):
    if not mock:
        return xenv.model(name)
    sys.path.insert(0, str(xenv.PHASE3 / "tests"))
    from meta import bank as BANK  # noqa: PLC0415
    from mock_world import World  # noqa: PLC0415

    sizes = BANK.JobSizes(**run_3b.HARD_JOBS)
    jobs = [BANK.pool_job("support", BANK.FAMILIES[block % 3], block, sizes)]
    jobs += [BANK.pool_job("selection", f, s, sizes) for f, s in BANK.selection_jobs(block, 1, 2)[:1]]
    return World(jobs, {}).model


def lineage(root: Path, name: str, block: int, n_gen: int, guard: float, mock: bool, label: str) -> dict:
    cfg = replace(run_3b.config(block, "B", guard, root / "shared", {"memory": 2500}), n_generations=n_gen)
    lin = C.Lineage(cfg, make_model(name, mock, block), root / label)
    summary = None
    try:
        summary = lin.run()
    finally:
        if not mock:
            xenv.record(TEST, label, lin.caller.spent, run_dir=str(root / label), calls=lin.caller.calls,
                        model=xenv.MODELS[name], block=block, crashed=summary is None)
    return summary


def g0_summary(root: Path, block: int) -> dict:
    ev = [json.loads(x) for x in (root / "shared" / f"g0_b{block}" / "events.jsonl").read_text().splitlines()]
    sc = [e for e in ev if e["kind"] == "scored"]
    f = lambda ph: [e for e in sc if e["phase"] == ph]  # noqa: E731
    return {"practice": sum(e["exact"] for e in f("adaptation")), "practice_n": len(f("adaptation")),
            "novel": sum(e["exact"] for e in f("audit_novel")), "novel_n": len(f("audit_novel")),
            "abstained": sum(e["error"] == "abstained" for e in sc), "n": len(sc)}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--mock", action="store_true")
    p.add_argument("--force-no-code", action="store_true", help="mock only: exercise the second-seed branch")
    a = p.parse_args()
    assert a.mock or not a.force_no_code
    if not a.mock:
        print("balance:", xenv.check(TEST, 1.0))
    root = xenv.run_dir("E00_sonnet_emergence", "sonnet_b391", a.mock)
    out = {"root": str(root), "steps": []}
    s = lineage(root, "sonnet", 391, 1, 1.0 if not a.mock else 99, a.mock, "sonnet_g0_b391")
    g0 = g0_summary(root, 391)
    code = g0["practice"] >= CRITERION["practice_min"] and g0["novel"] >= CRITERION["novel_min"] and not a.force_no_code
    out["steps"].append({"step": "G0 b391 sonnet", "summary": s, "g0": g0, "shared_code": code})
    print(json.dumps(out["steps"][-1]), flush=True)
    if code:
        guard = xenv.remaining(TEST) if not a.mock else 99
        if not a.mock:
            xenv.check(TEST, guard)
        s = lineage(root, "sonnet", 391, 2, guard, a.mock, "sonnet_B_b391_g1")
        out["steps"].append({"step": "G1 continuation (arm B)", "summary": s})
    else:
        for name, bound in (("sonnet", 1.0), ("haiku", 0.2), ("opus", 1.6)):
            if not a.mock and xenv.remaining(TEST) < bound:
                out["steps"].append({"step": f"G0 b392 {name}", "skipped": "budget"})
                continue
            if not a.mock:
                xenv.check(TEST, bound)
            r = root.parent / f"{root.name}_b392_{name}"
            s = lineage(r, name, 392, 1, bound if not a.mock else 99, a.mock, f"{name}_g0_b392")
            out["steps"].append({"step": f"G0 b392 {name}", "summary": s, "g0": g0_summary(r, 392)})
            print(json.dumps(out["steps"][-1]), flush=True)
    out["spent_E00"] = round(xenv.spent(TEST), 4)
    (root / "e00_result.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
