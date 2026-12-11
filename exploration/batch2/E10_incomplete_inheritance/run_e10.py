"""E10: does incomplete inheritance cause grammatical change? (EXPLORATION_BATCH_2.md 6)

Forks C1 (2C B s201) at the end of G2 into five arms that each play ONE fixed-world block G2.1 with
Phase 2's own controller (unchanged; subclassed as in E03): the same block seed (52011) and therefore
exactly E03's G2.1 scenes (2 cold-start, 10 practice with feedback and memory rewrites, frozen audit:
3 retention, 6 novel level-2, 3 common level-0, missing-message probe), 14-byte level-2 budget, notes
off, memory cap 2,500 (as E03), packet cap 1,500, Opus 5.5 in every role, fixed system prompt (with the
Phase 2 fixed rule) in every arm.
  U-N  newcomer A starts from the CURRENT packet (C1_p2, M0 from C1's own G2 records); A sends first
  U-S  current packet; survivor B sends first
  S-N  newcomer A starts from the STALE packet (the G1 packet C1's G2 newcomer actually received); A first
  S-S  stale packet; survivor B sends first
  P    no replacement: the G2 pair (A, B) continues with its own memories; A sends first (E03 practice)
In U/S arms the departing player is A (the controller's alternating schedule: A at G2.1); the survivor
is B with its end-of-G2 memory; the newcomer never sees the departed player's memory. Roles alternate
from the first sender; each player sends 6 of the 12 played games. Arms run sequentially in a fixed
shuffled order. No coach call: G2.1 is the last generation (a second block, G2.2, is infeasible by the
frozen forecast and is not run).
Usage (from GlossoGen/): ... python ../exploration/batch2/E10_incomplete_inheritance/run_e10.py [--mock]
"""

from __future__ import annotations

import argparse
import copy
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import b2env  # noqa: E402
import frozen as F  # noqa: E402

xenv = b2env.xenv
P2C = F.P2C
TEST = "E10"
SEED = 52011  # E03's block seed: identical G2.1 scenes
SCHEDULE = [0, 1, 2, 2]  # index 3 = G2.1, the last generation (no proposal, no selection)
CAPS = {"memory": 2500, "packet": 1500, "state": 2000, "improver": 2500, "summary": 400, "note": 300, "note_total": 3000}
ARMS = {"U-N": ("current", "A", True), "U-S": ("current", "B", True), "S-N": ("stale", "A", True),
        "S-S": ("stale", "B", True), "P": (None, "A", False)}
ARM_FORECAST = 1.6  # E03 G2.1: practice $1.09 (69 calls), transmission $1.61 incl. proposal + selection
CURRENT = json.loads((xenv.X / "shared" / "proposals" / "C1_p2.json").read_text())


class Arm(P2C.Lineage):
    def __init__(self, name: str, src: dict, model, run_dir: Path, guard: float) -> None:
        self.arm_name = name
        packet_kind, first, self.replace = ARMS[name]
        cfg = P2C.LineageConfig(**{**src["cfg"], "block_seed": SEED, "schedule": list(SCHEDULE), "caps": F.Caps(**CAPS),
                                   "max_usd": guard, "first_sender": first})
        super().__init__(cfg, model, run_dir)
        self.caller = F.XCaller(model, self.log, guard)
        self.state0 = copy.deepcopy(src["gens"][2]["state_after"])
        if packet_kind == "current":
            self.state0.update(packet=CURRENT["packet"], language_state=CURRENT["language_state"])
        assert F.nbytes(self.state0["packet"]) <= CAPS["packet"], "packet must fit before launch"
        (self.run_dir / "fork.json").write_text(json.dumps({
            "arm": name, "packet_kind": packet_kind, "first_sender": first, "replacement": self.replace,
            "source": src["dir"], "seed": SEED, "schedule": SCHEDULE, "caps": CAPS,
            "packet_sha": F.sha(self.state0["packet"]), "packet_bytes": F.nbytes(self.state0["packet"])}, indent=1))

    def _speakers(self, state, g):
        if self.replace:
            return super()._speakers(state, g)
        return {k: F.Speaker(v["slot"], v["uid"], F.LANG, memory=v["memory"], has_sent=v["has_sent"],
                             inherited=True, joined="survivor") for k, v in state["speakers"].items()}

    def propose(self, g, state, sp, gs, recs):  # never reached: G2.1 is the last generation
        raise AssertionError("E10 plays one block; no proposal")

    def play(self) -> dict:
        return self.generation(3, copy.deepcopy(self.state0))


def e10_mock_responder(purpose, system, user, schema):
    if purpose == "reflect":
        return {"memory": "mock memory"}
    return F.mock_responder(purpose, system, user, schema)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--mock", action="store_true")
    p.add_argument("--arms", default=None, help="mock only: subset")
    a = p.parse_args()
    src = F.load("C1")
    root = b2env.run_dir(TEST, "fork_C1", a.mock)
    order = list(ARMS)
    random.Random("b2/E10/order").shuffle(order)
    if a.arms:
        assert a.mock
        order = [x for x in order if x in a.arms.split(",")]
    total = ARM_FORECAST * len(order)
    print(json.dumps({"order": order, "forecast": total, "cap": xenv.TEST_CAPS[TEST]}))
    if not a.mock:
        assert total <= xenv.remaining(TEST), "the five arms do not fit: E10 blocked (no partial factorial)"
        print("balance:", xenv.check(TEST, total))
    mdl = F.mock_model() if a.mock else xenv.model("opus")
    if a.mock:
        mdl.responder = e10_mock_responder
    out = {"root": str(root), "order": order, "arms": {}}
    try:
        for name in order:
            guard = 99.0 if a.mock else min(2.4, xenv.remaining(TEST))
            if not a.mock:
                xenv.check(TEST, guard)
            arm = Arm(name, src, mdl, root / name, guard)
            done = False
            try:
                st = arm.play()
                done = True
            finally:
                if not a.mock:
                    xenv.record(TEST, f"arm_{name}", arm.caller.spent, run_dir=str((root / name).relative_to(b2env.B2)),
                                calls=arm.caller.calls, model="claude-opus-5-5", crashed=not done)
            out["arms"][name] = {"cost": round(arm.caller.spent, 4), "calls": arm.caller.calls,
                                 "summary": json.loads((root / name / "g3" / "done.json").read_text())}
            s = out["arms"][name]["summary"]
            print(json.dumps({"arm": name, "cost": out["arms"][name]["cost"], "practice": s["adaptation"]["exact"],
                              "cold": s["cold_start"]["exact"], "novel": s["audit_novel"]["exact"]}), flush=True)
    except P2C.GuardStop as exc:
        out["stopped"] = str(exc)
    finally:
        out["spent_E10"] = round(xenv.spent(TEST), 4) if not a.mock else 0
        (root / "e10_result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
