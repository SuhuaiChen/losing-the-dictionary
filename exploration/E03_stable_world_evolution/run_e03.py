"""E03: does language evolve when the meaning space stays fixed? (EXPLORATION_BATCH_1_REVISED.md 9)

Forks community C1 (2C B s201) at the end of G2 into two matched arms and plays further G2-level blocks
(G2.1, G2.2[, G2.3]) with Phase 2's own controller (lineage/controller.py, unchanged; subclassed here):
  transmission  arm B mechanics: the fixed M0 coach writes a packet from the block's records, the
                original selector keeps it or the incumbent, and one player is replaced per block on the
                original alternating schedule (A at G2.1, B at G2.2, A at G2.3). No self-edit.
  practice      the same two G2 players continue; no replacement, no coach call (the contrast therefore
                bundles replacement with teaching, as the plan allows when no equal coaching event exists).
Both arms: the same new level-2 draws (block seed 52011, Phase 2's dataset builder, 2C sizes), 14-byte
cap, memory cap 2,500 (matched; the 2C cap of 1,500 caused 156 rejected rewrites), packet 1,500, feedback
and memory updates as in 2C, notes off. Frozen audit panel common to every block: the G2.1 novel level-2
items, the block's common level-0 items, plus fresh retention items and the missing-message probe.
Block count (frozen rule): after both arms finish G2.1, a third block runs only if
  spent_E03 + 2 x (cost of G2.1 in both arms) x 1.15 <= $8; otherwise two blocks.
Usage (from GlossoGen/): PYTHONDONTWRITEBYTECODE=1 VIRTUAL_ENV= uv run --no-sync python ../exploration/E03_stable_world_evolution/run_e03.py [--mock]
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import frozen as F  # noqa: E402  (imports xenv first)
import xenv  # noqa: E402

P2C = F.P2C
TEST = "E03"
SEED = 52011
SCHEDULE = [0, 1, 2, 2, 2, 2]  # indices 3, 4, 5 = G2.1, G2.2, G2.3
CAPS = {"memory": 2500, "packet": 1500, "state": 2000, "improver": 2500, "summary": 400, "note": 300, "note_total": 3000}


class Fork(P2C.Lineage):
    def __init__(self, arm: str, src: dict, model, run_dir: Path, guard: float) -> None:
        self.arm_kind = arm
        cfg = P2C.LineageConfig(**{**src["cfg"], "block_seed": SEED, "schedule": list(SCHEDULE),
                                   "caps": F.Caps(**CAPS), "max_usd": guard})
        super().__init__(cfg, model, run_dir)
        self.caller = F.XCaller(model, self.log, guard)
        gens = self.block["generations"]
        for g in (4, 5):  # common frozen audit panel: G2.1's novel items at every block
            gens[g]["partitions"]["audit_novel"] = copy.deepcopy(gens[3]["partitions"]["audit_novel"])
        (self.run_dir / "dataset.json").write_text(json.dumps(self.block, ensure_ascii=False), encoding="utf-8")
        (self.run_dir / "fork.json").write_text(json.dumps({"arm": arm, "source": src["dir"], "seed": SEED, "caps": CAPS,
                                                            "schedule": SCHEDULE}, indent=1))

    def _speakers(self, state, g):
        if self.arm_kind == "transmission":
            return super()._speakers(state, g)
        return {k: F.Speaker(v["slot"], v["uid"], F.LANG, memory=v["memory"], has_sent=v["has_sent"],
                             inherited=True, joined="survivor") for k, v in state["speakers"].items()}

    def propose(self, g, state, sp, gs, recs):
        if self.arm_kind == "transmission":
            return super().propose(g, state, sp, gs, recs)
        rec = {"valid": False, "why": "continued-practice arm: no transmission", "retried": False, "first_why": None}
        self.log("candidate", generation=g, **rec)
        return {**rec, "record": dict(rec)}

    def bridge(self, src: dict) -> dict:
        """The transition the original lineage never made: M0 proposal from G2's own records, then the
        original selector on G2's selection-dev items, with the G2.1 survivor (B) frozen."""
        state = copy.deepcopy(src["gens"][2]["state_after"])
        gdir = self.run_dir / "g2_bridge"
        gdir.mkdir(exist_ok=True)
        self._log_path = gdir / "events.jsonl"
        sp = {s: F.R.speaker_from_log(src, 2, s) for s in ("A", "B")}
        for s in sp.values():
            s.memory = src["gens"][2]["frozen"][s.slot]
        gs = F.GameSettings(F.LANG, 2, self.cfg.budgets, self.cfg.caps, False, self.cfg.history_k, extended=False)
        recs = {"cold_start": [r for r in F.g2_records(src) if r["phase"] == "cold_start"],
                "adaptation": [r for r in F.g2_records(src) if r["phase"] == "adaptation"]}
        cand = self.propose(2, state, sp, gs, recs)
        sel_items = src["dataset"]["generations"][2]["partitions"]["selection_dev"]
        sel = self.select(2, state, cand, sp, gs, sel_items)
        if sel["accepted"]:
            state.update(packet=cand["packet"], language_state=cand["language_state"])
        state["lineage"].append({"generation": 2, "bridge": True, "candidate": cand["record"], "selection": sel,
                                 "packet_sha_out": F.sha(state["packet"])})
        (gdir / "state_after.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
        return state


def e03_mock_responder(purpose, system, user, schema):
    if purpose == "propose":
        return {"language_state": "st", "teaching_packet": "Mock packet. R=red.", "summary": "s"}
    if purpose == "reflect":
        return {"memory": "mock memory"}
    return F.mock_responder(purpose, system, user, schema)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--mock", action="store_true")
    p.add_argument("--blocks", type=int, choices=[2, 3], help="mock only: force the block count")
    a = p.parse_args()
    src = F.load("C1")
    root = xenv.run_dir("E03_stable_world_evolution", "fork_C1", a.mock)
    if not a.mock:
        print("balance:", xenv.check(TEST, xenv.remaining(TEST)))
    mdl = F.mock_model() if a.mock else xenv.model("opus")
    if a.mock:
        mdl.responder = e03_mock_responder

    def guard():
        return 99.0 if a.mock else xenv.remaining(TEST)

    arms = {k: Fork(k, src, mdl, root / k, guard()) for k in ("transmission", "practice")}
    paid = {k: 0.0 for k in arms}

    def charge(arm, label):
        c = arms[arm].caller.spent - paid[arm]
        paid[arm] = arms[arm].caller.spent
        if not a.mock:
            xenv.record(TEST, f"{arm}_{label}", c, run_dir=str(arms[arm].run_dir), calls=arms[arm].caller.calls, model="claude-opus-5-5")
        return c

    def refresh_guard():
        for f in arms.values():
            f.caller.max_usd = f.caller.spent + guard()

    states = {"practice": copy.deepcopy(src["gens"][2]["state_after"])}
    log = {"root": str(root), "steps": []}
    try:
        states["transmission"] = arms["transmission"].bridge(src)
        log["steps"].append({"arm": "transmission", "step": "bridge", "cost": charge("transmission", "bridge")})
        cost_b1 = 0.0
        for g in (3, 4, 5):
            if g == 4:  # frozen block-count rule
                n_blocks = a.blocks or (3 if xenv.spent(TEST) + 2 * cost_b1 * 1.15 <= xenv.TEST_CAPS[TEST] else 2)
                log["n_blocks"] = n_blocks
                if n_blocks == 2:
                    for f in arms.values():
                        f.cfg.schedule = SCHEDULE[:5]
            if g == 5 and log["n_blocks"] == 2:
                break
            for arm in ("transmission", "practice"):
                refresh_guard()
                states[arm] = arms[arm].generation(g, states[arm])
                c = charge(arm, f"g{g}")
                if g == 3:
                    cost_b1 += c
                log["steps"].append({"arm": arm, "step": f"g{g}", "cost": round(c, 4),
                                     "summary": json.loads((arms[arm].run_dir / f"g{g}" / "done.json").read_text())})
                print(json.dumps({"arm": arm, "g": g, "cost": round(c, 3)}), flush=True)
    except P2C.GuardStop as exc:
        log["stopped"] = str(exc)
    finally:
        for arm in arms:
            if paid[arm] != arms[arm].caller.spent:
                charge(arm, "partial")
        log["spent_E03"] = round(xenv.spent(TEST), 4)
        (root / "e03_result.json").write_text(json.dumps(log, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in log.items() if k != "steps"}))


if __name__ == "__main__":
    main()
