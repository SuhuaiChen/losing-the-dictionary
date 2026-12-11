"""The immutable Phase 3 lineage controller (phase_3.md 5.5, 6). No agent can edit anything here.

One lineage = (block seed, arm, working language). Arms (phase_3.md 6):
  A  fresh pair   both players are new at every generation; no packet, no development step
  B  cumulative   one player replaced per boundary; newcomer starts from the packet; policy = M0, always
  C  recursive    as B, but at each transition M_g proposes a successor policy, which replaces M_g only
                  if it beats M_g on independent improvement jobs (meta-selection)

G0 is shared within a block (share_g0, Gate 3A decision 3): the first lineage of a block to reach G0
plays it once into <shared_dir>/g0_b<seed>/ (under a file lock); every arm of the block (A, B, C)
copies that G0's event log and final speaker states, then runs its own transition.

Generation g (level from the curriculum): acquire players -> cold start (g > 0, frozen) -> practice
(feedback, memory rewrites, notes off) -> frozen audits (retention, novel strata, common G0, probes).
Transition g -> g+1 (arms B and C, not after the last generation), in this order:
   1. D_g is frozen: this generation's cold-start and practice records.
   2. Feedback: the development feedback in force (the policy in force's own results on the previous
      transition's selection jobs; at the first transition, M0's result on the block's warm-up job).
   3. C only: M_g writes M' (propose_self_edit); schema, size and code-fact validation; never repaired.
   4. Meta-selection jobs (fresh for this block and transition, identical for B and C): replay_jobs
      replay jobs (a real Phase 2 community, meta/replay.py, selection pool) plus synthetic_jobs
      synthetic jobs (meta/bank.py, families rotating), in that order.
      C: M_g and M' each run every job (independent contexts, same quotas), and each packet is scored
         on the job's hidden eval scenes. meta_decide() accepts or keeps M_g.
      B: M0 runs every job twice (the noise control; the policy cannot change).
   5. The policy in force after step 4 runs the community job on D_g (action interface, test_packet on
      improver_dev) and hands in a candidate packet and language state.
   6. Community selection: candidate packet vs incumbent packet, each given to a fresh newcomer who
      plays selection_dev with a frozen copy of the player who stays (Phase 2's rule).
   7. Transmission: the accepted packet; the scheduled player is replaced at g+1.
The two acceptance decisions (4 and 6) are independent and both are logged. The policy that ran
step 5 at the last transition is the final actually-used policy (final_policy()).
State is written after every generation; a rerun resumes after the last completed generation and
moves a half-finished generation directory aside (never deletes it).
"""

from __future__ import annotations

import copy
import hashlib
import json
import random
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

from environments.refgame3 import datasets, render
from environments.refgame3.semantics import SEMANTICS_VERSION, Scene
from meta import bank as BANK
from meta import evaluate as EV
from meta import interpreter as IN
from meta import replay as RP
from meta import selector as SEL
from prompts.texts import P3, PROMPTS_VERSION, T

from .play import Caller, Caps, GameSettings, GuardStop, Speaker, add_history, nbytes, play_episode

CONTROLLER_VERSION = "p3-controller-v2"  # v2: shared G0, replay selection jobs, failure accounting


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


@dataclass
class LineageConfig:
    block_seed: int
    arm: str  # A | B | C
    lang: str = "en"
    budgets: dict = field(default_factory=lambda: {0: 5, 1: 9, 2: 14, 3: 16})
    caps: Caps = field(default_factory=Caps)
    sizes: datasets.Sizes3 = field(default_factory=datasets.Sizes3)
    n_generations: int = 5  # a prefix of the curriculum (G0..G4)
    presentation: str = "sentence"
    discussion: bool = False
    first_sender: str = "A"
    first_replaced: str = "A"
    history_k: int = 6
    probes: tuple = ("missing",)
    max_usd: float = 10.0
    quotas: IN.Quotas = field(default_factory=IN.Quotas)
    job_sizes: BANK.JobSizes = field(default_factory=BANK.JobSizes)
    n_selection_jobs: int = 2  # synthetic-only schedule (replay_jobs = 0): jobs per transition
    replay_jobs: int = 0  # Gate 3A decision 1: 1 replay + 1 synthetic job per transition (pilot config)
    synthetic_jobs: int = 2
    share_g0: bool = False
    feedback_limit: int = 1500
    description_limit: int = 400
    meta_margin: int = SEL.MARGIN
    meta_max_drop: int = SEL.MAX_JOB_DROP
    shared_dir: str | None = None  # warm-up results shared by B and C of a block
    selfedit_max_tokens: int = 12000

    def __post_init__(self) -> None:
        assert self.arm in ("A", "B", "C") and self.lang in T and self.presentation in render.PRESENTATIONS
        self.budgets = {int(k): int(v) for k, v in self.budgets.items()}
        for name, cls in (("caps", Caps), ("sizes", datasets.Sizes3), ("quotas", IN.Quotas), ("job_sizes", BANK.JobSizes)):
            if isinstance(getattr(self, name), dict):
                setattr(self, name, cls(**getattr(self, name)))
        assert self.caps.packet <= self.caps.memory
        if self.lang != "en":
            raise NotImplementedError("Phase 3 development texts exist in English only until stage 3D")

    @property
    def curriculum(self):
        return datasets.CURRICULUM_P3[: self.n_generations]


def other(slot: str) -> str:
    return "B" if slot == "A" else "A"


def replaced_slot(cfg: LineageConfig, g: int) -> str:
    return cfg.first_replaced if g % 2 == 1 else other(cfg.first_replaced)


def initial_state(cfg: LineageConfig) -> dict:
    m0 = P3[cfg.lang]["m0"]
    return {"generation": 0, "speakers": {}, "packet": "", "language_state": "", "policy": m0, "policy_origin": "M0",
            "policy_ancestry": [{"sha": sha(m0), "parent": None, "origin": "M0"}], "meta_feedback": None,
            "lineage": []}


class Lineage:
    def __init__(self, cfg: LineageConfig, model, run_dir: Path) -> None:
        self.cfg = cfg
        self.model = model
        self.run_dir = Path(run_dir)
        self.run_dir.mkdir(parents=True, exist_ok=True)
        self.block = datasets.build_block3(cfg.block_seed, cfg.curriculum, cfg.sizes)
        self._log_path: Path | None = None
        self._seq = 0
        self.caller = Caller(model, self.log, cfg.max_usd)
        meta = {"config": _jsonable(asdict(cfg)), "model": model.settings(), "versions": {
            "controller": CONTROLLER_VERSION, "prompts": PROMPTS_VERSION, "render": render.RENDER_VERSION,
            "semantics": SEMANTICS_VERSION, "datasets": datasets.DATASET_VERSION, "bank": BANK.BANK_VERSION,
            "interpreter": IN.INTERPRETER_VERSION, "meta_rule": SEL.META_RULE_VERSION},
            "dataset_hashes": self.block["hashes"], "m0_sha": sha(P3[cfg.lang]["m0"])}
        (self.run_dir / "lineage.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        (self.run_dir / "dataset.json").write_text(json.dumps(self.block, ensure_ascii=False), encoding="utf-8")

    # ------------------------------------------------------------ logging and persistence
    def log(self, kind: str, **data) -> None:
        self._seq += 1
        path = self._log_path or (self.run_dir / "events.jsonl")
        rec = {"eid": f"{path.parent.name}:{self._seq}", "t": time.strftime("%Y-%m-%dT%H:%M:%S"), "kind": kind, **data}
        with path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False, default=str) + "\n")

    def _resume(self) -> dict:
        done = sorted(int(p.parent.name[1:]) for p in self.run_dir.glob("g*/done.json"))
        for p in sorted(self.run_dir.glob("g*")):
            if p.is_dir() and p.name[1:].isdigit() and not (p / "done.json").exists():
                p.rename(p.with_name(f"{p.name}.partial-{time.strftime('%Y%m%d-%H%M%S')}"))
        if not done:
            return initial_state(self.cfg)
        last = done[-1]
        assert done == list(range(last + 1)), f"gap in completed generations: {done}"
        return json.loads((self.run_dir / f"g{last}" / "state_after.json").read_text(encoding="utf-8"))

    def run(self) -> dict:
        state = self._resume()
        stopped = None
        try:
            for g in range(state["generation"], len(self.cfg.curriculum)):
                state = self.generation(g, state)
        except GuardStop as exc:
            stopped = str(exc)
            self.log("lineage_stopped", reason=stopped)
        summary = {"run_dir": str(self.run_dir), "spent_usd": round(self.caller.spent, 5), "calls": self.caller.calls,
                   "stopped": stopped, "completed_generations": state["generation"]}
        (self.run_dir / "run_summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
        return summary

    # ------------------------------------------------------------ one generation
    def _speakers(self, state: dict, g: int) -> dict[str, Speaker]:
        cfg = self.cfg
        if g == 0 or cfg.arm == "A":
            return {s: Speaker(s, f"{s}@g{g}", cfg.lang) for s in ("A", "B")}
        new = replaced_slot(cfg, g)
        old = state["speakers"][other(new)]
        survivor = Speaker(old["slot"], old["uid"], cfg.lang, memory=old["memory"], has_sent=old["has_sent"],
                           inherited=True, joined="survivor")
        newcomer = Speaker(new, f"{new}@g{g}", cfg.lang, memory=state["packet"], inherited=True, joined="newcomer")
        return {new: newcomer, other(new): survivor}

    def _order(self, sp: dict[str, Speaker], k: int, first: str) -> tuple[Speaker, Speaker]:
        s = first if k % 2 == 0 else other(first)
        return sp[s], sp[other(s)]

    def _gs(self, g: int, extended: bool = False) -> GameSettings:
        cfg = self.cfg
        return GameSettings(cfg.lang, cfg.curriculum[g].level, cfg.budgets, cfg.caps, cfg.discussion, cfg.history_k,
                            extended=extended, presentation=cfg.presentation)

    def generation(self, g: int, state: dict) -> dict:
        cfg = self.cfg
        level = cfg.curriculum[g].level
        gdir = self.run_dir / f"g{g}"
        gdir.mkdir(parents=True, exist_ok=True)
        self._log_path = gdir / "events.jsonl"
        self._seq = 0
        self.caller.seen_systems.clear()
        parts = self.block["generations"][g]["partitions"]
        gs = self._gs(g, extended=g > 0 and level > cfg.curriculum[g - 1].level)
        if g == 0 and cfg.share_g0:
            sp, recs = self._shared_g0(state, gs, parts)
        else:
            sp, recs = self._play(g, state, gs, parts)
        return self._finish_generation(g, level, state, sp, gs, recs, parts)

    def _shared_g0(self, state: dict, gs: GameSettings, parts: dict):
        """Play G0 once per block (first lineage to arrive, under a lock) and copy it into this lineage."""
        import fcntl  # noqa: PLC0415
        import shutil  # noqa: PLC0415

        root = Path(self.cfg.shared_dir) / f"g0_b{self.cfg.block_seed}"
        root.parent.mkdir(parents=True, exist_ok=True)
        with open(root.parent / f"g0_b{self.cfg.block_seed}.lock", "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if not (root / "play.json").exists():
                root.mkdir(exist_ok=True)
                own_log, own_seq = self._log_path, self._seq
                self._log_path, self._seq = root / "events.jsonl", 0
                if self._log_path.exists():  # an interrupted earlier attempt: keep it aside
                    self._log_path.rename(root / f"events.partial-{time.strftime('%Y%m%d-%H%M%S')}.jsonl")
                self.log("shared_g0_started", block_seed=self.cfg.block_seed, played_by=str(self.run_dir))
                sp, recs = self._play(0, state, gs, parts)
                (root / "play.json").write_text(json.dumps(
                    {"speakers": {k: v.snapshot() for k, v in sp.items()}, "recs": recs, "played_by": str(self.run_dir),
                     "cost_usd": None}, ensure_ascii=False, default=str), encoding="utf-8")
                self._log_path, self._seq = own_log, own_seq
            fcntl.flock(lock, fcntl.LOCK_UN)
        data = json.loads((root / "play.json").read_text(encoding="utf-8"))
        shutil.copyfile(root / "events.jsonl", self._log_path)
        self._seq = sum(1 for _ in self._log_path.open(encoding="utf-8"))
        self.log("shared_g0_loaded", path=str(root), events_sha=sha((root / "events.jsonl").read_text(encoding="utf-8")),
                 played_by=data["played_by"])
        sp = {k: Speaker(v["slot"], v["uid"], v["lang"], memory=v["memory"], has_sent=v["has_sent"], inherited=v["inherited"],
                         joined=v["joined"]) for k, v in data["speakers"].items()}
        return sp, data["recs"]

    def _play(self, g: int, state: dict, gs: GameSettings, parts: dict):
        cfg = self.cfg
        level = cfg.curriculum[g].level
        sp = self._speakers(state, g)
        self.log("generation_started", generation=g, level=level, arm=cfg.arm,
                 speakers={k: v.snapshot() for k, v in sp.items()}, packet_sha=sha(state["packet"]),
                 policy_sha=sha(state["policy"]), state_sha=sha(state["language_state"]))
        seed = lambda phase, i: f"{cfg.block_seed}/g{g}/{phase}/{i}"  # noqa: E731
        n = 0
        recs: dict[str, list] = {"cold_start": [], "adaptation": [], "audit": []}
        if g > 0:
            for i, item in enumerate(parts["cold_start"]):
                n += 1
                snd, rcv = self._order(sp, i, cfg.first_sender)
                recs["cold_start"].append(play_episode(self.caller, self.log, gs, snd, rcv, n, item, "cold_start",
                                                       seed("cold", i), practice=False))
            for r in recs["cold_start"]:
                for s in sp.values():
                    add_history(s, r, is_sender=(s.uid == r["sender"]))
        for i, item in enumerate(parts["adaptation"]):
            n += 1
            snd, rcv = self._order(sp, i, cfg.first_sender)
            recs["adaptation"].append(play_episode(self.caller, self.log, gs, snd, rcv, n, item, "adaptation",
                                                   seed("adapt", i), practice=True, notes_left=[0]))
        frozen_mem = {k: v.memory for k, v in sp.items()}
        self.log("audit_started", frozen_memory=frozen_mem)
        audit_items = ([("audit_retention", it) for it in parts["audit_retention"]]
                       + [("audit_novel", it) for it in parts["audit_novel"]]
                       + [("audit_common", it) for it in parts["audit_common"]])
        audit_sp = {k: copy.deepcopy(v) for k, v in sp.items()}
        for i, (name, item) in enumerate(audit_items):
            n += 1
            snd, rcv = self._order(audit_sp, i, cfg.first_sender)
            r = play_episode(self.caller, self.log, gs, snd, rcv, n, item, name, seed("audit", i), practice=False)
            r["stratum"] = item.get("stratum")
            recs["audit"].append(r)
        for j, probe in enumerate(cfg.probes):
            n += 1
            item = parts["audit_novel"][j % len(parts["audit_novel"])]
            snd, rcv = self._order(audit_sp, j, other(cfg.first_sender))
            recs["audit"].append(play_episode(self.caller, self.log, gs, snd, rcv, n, item, f"probe_{probe}",
                                              seed("probe", j), practice=False, probe=probe))
        assert {k: v.memory for k, v in sp.items()} == frozen_mem
        return sp, recs

    def _finish_generation(self, g: int, level: int, state: dict, sp: dict, gs: GameSettings, recs: dict, parts: dict) -> dict:
        cfg = self.cfg
        gdir = self.run_dir / f"g{g}"
        lineage_rec = {"generation": g, "level": level, "policy_sha_in": sha(state["policy"]),
                       "packet_sha_in": sha(state["packet"]), "state_sha_in": sha(state["language_state"])}
        next_state = {"generation": g + 1, "speakers": {k: v.snapshot() for k, v in sp.items()},
                      "packet": state["packet"], "language_state": state["language_state"], "policy": state["policy"],
                      "policy_origin": state["policy_origin"], "policy_ancestry": list(state["policy_ancestry"]),
                      "meta_feedback": state["meta_feedback"], "lineage": list(state["lineage"])}
        if cfg.arm in ("B", "C") and g + 1 < len(cfg.curriculum):
            tr = self.transition(g, state, sp, gs, recs, parts)
            lineage_rec.update(tr["record"])
            next_state.update(tr["state"])
        if cfg.arm in ("A", "B"):
            assert next_state["policy"] == P3[cfg.lang]["m0"], "arms A and B: the policy must stay M0"
        lineage_rec.update(policy_sha_out=sha(next_state["policy"]), packet_sha_out=sha(next_state["packet"]),
                           policy_changed=sha(next_state["policy"]) != sha(state["policy"]))
        next_state["lineage"].append(lineage_rec)
        summary = summarize(g, level, recs, lineage_rec)
        summary["failures"] = failure_counts(self._log_path)
        (gdir / "state_after.json").write_text(json.dumps(next_state, ensure_ascii=False, indent=1), encoding="utf-8")
        (gdir / "done.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
        self.log("generation_ended", summary=summary, lineage=lineage_rec)
        return next_state

    # ------------------------------------------------------------ the transition
    def transition(self, g: int, state: dict, sp: dict, gs: GameSettings, recs: dict, parts: dict) -> dict:
        cfg = self.cfg
        t = g + 1
        parent = state["policy"]
        feedback = state["meta_feedback"]
        if feedback is None:
            feedback = self.warmup_feedback()
        rec: dict = {"transition": t, "feedback_sha": sha(feedback), "parent_policy_sha": sha(parent)}
        # 3. self-edit (C only), from the inherited policy itself
        cand = None
        if cfg.arm == "C":
            forbidden = self._messages_seen(g, recs)
            cand = IN.propose_self_edit(self.caller, self.log, parent, feedback, cfg.caps.improver, cfg.description_limit,
                                        forbidden, max_tokens=cfg.selfedit_max_tokens, tag=f"t{t}/selfedit")
            rec["self_edit"] = {k: cand[k] for k in ("valid", "why", "sha", "parent_sha", "unchanged", "description")}
        # 4. meta-selection on fresh, independent jobs (identical for B and C of this block)
        jobs = self.selection_jobs(t)
        rec["selection_jobs"] = [{"job": j.job_id, "sha": j.sha(), "family": j.family,
                                  "variant": getattr(j, "variant", None) or getattr(j, "source", None)} for j in jobs]
        parent_runs = [self.run_job(parent, j, feedback, tag=f"t{t}/parent/{k}") for k, j in enumerate(jobs)]
        new_policy, in_force_runs = parent, parent_runs
        if cfg.arm == "C":
            cand_runs = None
            if cand["valid"] and not cand["unchanged"]:
                cand_runs = [self.run_job(cand["policy"], j, feedback, tag=f"t{t}/candidate/{k}") for k, j in enumerate(jobs)]
            decision = SEL.meta_decide([r["eval"]["exact"] for r in parent_runs],
                                       [r["eval"]["exact"] for r in cand_runs] if cand_runs else None,
                                       cfg.meta_margin, cfg.meta_max_drop)
            if cand["valid"] and cand["unchanged"]:
                decision["reason"] = "candidate identical to parent"
            rec["meta_selection"] = {**decision, "parent": [_run_brief(r) for r in parent_runs],
                                     "candidate": [_run_brief(r) for r in cand_runs] if cand_runs else None}
            if decision["accepted"]:
                new_policy, in_force_runs = cand["policy"], cand_runs
        else:  # B: the same jobs, M0 twice: the noise control
            control_runs = [self.run_job(parent, j, feedback, tag=f"t{t}/control/{k}") for k, j in enumerate(jobs)]
            rec["meta_selection"] = {"accepted": False, "reason": "fixed arm", "parent": [_run_brief(r) for r in parent_runs],
                                     "control": [_run_brief(r) for r in control_runs]}
        self.log("meta_decision", transition=t, **rec["meta_selection"])
        ancestry = list(state["policy_ancestry"])
        origin = state["policy_origin"]
        if new_policy != parent:
            ancestry.append({"sha": sha(new_policy), "parent": sha(parent), "origin": f"t{t}", "proposed_by": sha(parent),
                             "accepted_at_transition": t})
            origin = f"t{t}"
        new_feedback = IN.format_feedback([_feedback_entry(r) for r in in_force_runs], cfg.feedback_limit)
        # 5. the policy in force runs the community job
        comm = self.community_job(new_policy, new_feedback, g, state, sp, gs, recs, parts)
        rec["community_policy_sha"] = sha(new_policy)
        rec["community_job"] = {k: comm[k] for k in ("valid", "why", "actions", "tests", "calls", "cost_usd")}
        # 6. community selection, independent of step 4
        selection = self.community_select(g, state, comm, sp, gs, parts["selection_dev"])
        rec["community_selection"] = selection
        new_state = {"policy": new_policy, "policy_origin": origin, "policy_ancestry": ancestry, "meta_feedback": new_feedback}
        if selection["accepted"]:
            new_state.update(packet=comm["packet"], language_state=comm["language_state"] or state["language_state"])
        return {"record": rec, "state": new_state}

    def selection_jobs(self, t: int) -> list:
        """The meta-selection jobs of transition t: identical for arms B and C of the block."""
        cfg = self.cfg
        if cfg.replay_jobs == 0:
            return [BANK.pool_job("selection", fam, s, cfg.job_sizes) for fam, s in
                    BANK.selection_jobs(cfg.block_seed, t, cfg.n_selection_jobs)]
        assert cfg.replay_jobs == 1, "one replay source per transition (selection_source)"
        jobs = [RP.build(*RP.selection_source(cfg.block_seed, t))]
        syn = BANK.selection_jobs(cfg.block_seed, t, max(2, cfg.synthetic_jobs))[: cfg.synthetic_jobs]
        return jobs + [BANK.pool_job("selection", fam, s, cfg.job_sizes) for fam, s in syn]

    def run_job(self, policy: str, job, feedback: str, tag: str) -> dict:
        if isinstance(job, RP.ReplayJob):
            view = RP.job_view(job, self.caller, self.log, self.cfg.quotas, self.cfg.presentation, tag=tag)
            res = IN.execute(policy, view, self.caller, self.log, self.cfg.quotas, feedback, tag)
            eval_recs = RP.play(self.caller, self.log, job, res["packet"] if res["valid"] else None, job.eval_scenes,
                                "job_eval", f"{tag}/eval", self.cfg.presentation)
            res["eval"] = EV.summary(eval_recs)
            res["family"] = "replay"
            res["job_sha"] = job.sha()
            self.log("job_scored", job=job.job_id, tag=tag, policy_sha=res["policy_sha"], valid=res["valid"], eval=res["eval"],
                     packet_bytes=nbytes(res["packet"]) if res["packet"] else None, family="replay", source=job.source)
            return res
        view = IN.job_view(job, self.caller, self.log, self.cfg.caps, self.cfg.quotas, self.cfg.presentation, tag)
        res = IN.execute(policy, view, self.caller, self.log, self.cfg.quotas, feedback, tag)
        eval_recs = EV.run_packet(self.caller, self.log, job, res["packet"] if res["valid"] else None, job.eval_scenes,
                                  self.cfg.caps, "job_eval", f"{tag}/eval", self.cfg.presentation)
        res["eval"] = EV.summary(eval_recs)
        res["family"] = job.family
        res["job_sha"] = job.sha()
        self.log("job_scored", job=job.job_id, tag=tag, policy_sha=res["policy_sha"], valid=res["valid"], eval=res["eval"],
                 packet_bytes=nbytes(res["packet"]) if res["packet"] else None)
        return res

    def warmup_feedback(self) -> str:
        """M0's result on the block's warm-up job (support pool), shared by B and C of the block."""
        cfg = self.cfg
        if not cfg.shared_dir:
            return self._warmup(None)
        import fcntl  # noqa: PLC0415

        path = Path(cfg.shared_dir) / f"warmup_b{cfg.block_seed}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        # under a lock: arms of a block that reach their first transition together must share one result
        # (3B found B and C each running it when they arrived within seconds of each other)
        with open(path.with_suffix(".lock"), "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            try:
                return self._warmup(path)
            finally:
                fcntl.flock(lock, fcntl.LOCK_UN)

    def _warmup(self, path):
        cfg = self.cfg
        if path is not None and path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            self.log("warmup_loaded", path=str(path), sha=data["feedback_sha"])
            return data["feedback"]
        fam = BANK.FAMILIES[cfg.block_seed % 3]
        job = BANK.pool_job("support", fam, cfg.block_seed, cfg.job_sizes)
        res = self.run_job(P3[cfg.lang]["m0"], job, "", tag="warmup")
        fb = IN.format_feedback([_feedback_entry(res)], cfg.feedback_limit)
        if path is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"job": job.job_id, "job_sha": job.sha(), "feedback": fb, "feedback_sha": sha(fb),
                                        "run": _run_brief(res)}, ensure_ascii=False, indent=1), encoding="utf-8")
        return fb

    def _messages_seen(self, g: int, recs: dict) -> list[str]:
        msgs = [r["message"] for r in recs["cold_start"] + recs["adaptation"] if isinstance(r.get("message"), str)]
        for k in range(g):
            p = self.run_dir / f"g{k}" / "events.jsonl"
            if p.exists():
                for line in p.read_text(encoding="utf-8").splitlines():
                    e = json.loads(line)
                    if e["kind"] == "scored" and isinstance(e.get("message"), str) and e.get("phase") in ("adaptation", "cold_start"):
                        msgs.append(e["message"])
        return msgs

    # ------------------------------------------------------------ the community job and its selector
    def community_job(self, policy: str, feedback: str, g: int, state: dict, sp: dict, gs: GameSettings, recs: dict,
                      parts: dict) -> dict:
        cfg, p = self.cfg, P3[self.cfg.lang]
        leaving = replaced_slot(cfg, g + 1)
        staying = other(leaving)
        records = [_community_record(r, cfg.lang, Scene.from_json(self._scene_of(g, r["scene_id"])))
                   for r in recs["cold_start"] + recs["adaptation"]]
        examples = self._earlier_examples(g)
        stay = sp[staying]
        counter = {"n": 0}

        def tester(packet: str) -> list:
            counter["n"] += 1
            pair = {leaving: Speaker(leaving, f"{leaving}@test{g}-{counter['n']}", cfg.lang, memory=packet, inherited=True,
                                     joined="newcomer"),
                    staying: Speaker(staying, stay.uid, cfg.lang, memory=stay.memory, has_sent=True, inherited=True,
                                     joined="survivor")}
            out = []
            for i, item in enumerate(parts["improver_dev"][: cfg.quotas.test_n]):
                snd, rcv = self._order(pair, i, leaving)
                r = play_episode(self.caller, self.log, gs, snd, rcv, i + 1, item, "community_test",
                                 f"{cfg.block_seed}/g{g}/improver_dev/{i}", practice=False)
                r["new_sent"] = snd.slot == leaving
                out.append(r)
            return out

        view = IN.JobView(kind="community", job_text=p["job_community"].format(leaving=leaving, staying=staying),
                          level=gs.level, limits=cfg.budgets, records=records, examples=examples, tester=tester,
                          test_partner=p["partner_survivor"].format(staying=staying), current_state=state["language_state"],
                          current_packet=state["packet"], survivor=(staying, stay.memory), wants_state=True, caps=cfg.caps,
                          job_id=f"community/g{g}")
        return IN.execute(policy, view, self.caller, self.log, cfg.quotas, feedback, tag=f"t{g + 1}/community")

    def _earlier_examples(self, g: int) -> list[dict]:
        out = []
        for k in range(g - 1, -1, -1):
            path = self.run_dir / f"g{k}" / "events.jsonl"
            if not path.exists():
                continue
            for line in path.read_text(encoding="utf-8").splitlines():
                e = json.loads(line)
                if e["kind"] == "scored" and e.get("phase") == "adaptation" and e.get("exact") and isinstance(e.get("message"), str):
                    out.append({"scene": Scene.from_json(self._scene_of(k, e["scene_id"])), "scene_text": e["scene_text"],
                                "message": e["message"]})
        return out

    def _scene_of(self, g: int, scene_id: str) -> dict:
        for items in self.block["generations"][g]["partitions"].values():
            for it in items:
                if it["scene_id"] == scene_id:
                    return it["scene"]
        raise KeyError(scene_id)

    def community_select(self, g: int, state: dict, comm: dict, sp: dict, gs: GameSettings, items: list) -> dict:
        if not comm["valid"]:
            return {"accepted": False, "reason": f"no valid packet: {comm['why']}"}
        leaving = replaced_slot(self.cfg, g + 1)
        stay = sp[other(leaving)]
        sel_gs = GameSettings(gs.lang, gs.level, gs.budgets, gs.caps, gs.discussion, gs.history_k, extended=False,
                              presentation=gs.presentation)
        scores = {}
        for name, packet in (("incumbent", state["packet"]), ("candidate", comm["packet"])):
            pair = {leaving: Speaker(leaving, f"{leaving}@sel{g}-{name}", gs.lang, memory=packet, inherited=True, joined="newcomer"),
                    stay.slot: Speaker(stay.slot, stay.uid, gs.lang, memory=stay.memory, has_sent=True, inherited=True, joined="survivor")}
            rs = []
            for i, item in enumerate(items):
                snd, rcv = self._order(pair, i, leaving)
                rs.append(play_episode(self.caller, self.log, sel_gs, snd, rcv, i + 1, item, f"selection_{name}",
                                       f"{self.cfg.block_seed}/g{g}/select/{i}", practice=False))
            ok = [r for r in rs if r["exact"]]
            scores[name] = {"exact": len(ok), "retention_exact": sum(r["retention"] for r in ok), "n": len(rs),
                            "mean_bytes_success": (sum(r["measures"]["bytes"] for r in ok) / len(ok)) if ok else None,
                            "packet_bytes": nbytes(packet)}
        accepted = SEL.packet_rank(scores["candidate"]) > SEL.packet_rank(scores["incumbent"])
        result = {"accepted": accepted, "scores": scores}
        self.log("community_selection", generation=g, **result)
        return result


# ---------------------------------------------------------------- helpers

def _community_record(r: dict, lang: str, scene: Scene) -> dict:
    t = T[lang]
    return {"scene": scene, "scene_text": r["scene_text"], "message": r["message"],
            "length": r["measures"]["bytes"] if r.get("measures") else 0,
            "answer_text": r.get("answer_text") or "—", "outcome": "success" if r["exact"] else "failure",
            "outcome_text": t["outcome_success"] if r["exact"] else (
                t["outcome_over_budget"].format(length=r["measures"]["bytes"], budget=r["budget"]) if r.get("over_budget")
                else t["outcome_failure"]),
            "sender": r["sender_slot"], "phase": t["phase_names"].get(r["phase"], r["phase"])}


def _run_brief(r: dict) -> dict:
    return {"job": r["job"], "family": r.get("family"), "policy_sha": r["policy_sha"], "valid": r["valid"], "why": r["why"],
            "actions": r["actions"], "tests": r["tests"], "eval": r.get("eval"), "calls": r["calls"], "cost_usd": r["cost_usd"],
            "packet_bytes": nbytes(r["packet"]) if r["packet"] else None, "packet_sha": sha(r["packet"]) if r["packet"] else None}


def _feedback_entry(r: dict) -> dict:
    ev = r.get("eval") or {"exact": 0, "n": 0, "errors": {}}
    return {"family": r.get("family", r["job_kind"]), "actions": r["actions"], "valid": r["valid"], "why": r["why"],
            "tests": r["tests"], "packet_bytes": nbytes(r["packet"]) if r["packet"] else 0, "n": ev["n"],
            "exact": ev["exact"], "errors": ev["errors"]}


def final_policy(run_dir: Path) -> dict:
    """The final actually-used policy of a lineage: the text that ran the last community job, read from
    the last state file and checked against the hash recorded when it ran (immutable for 3E)."""
    run_dir = Path(run_dir)
    done = sorted(int(p.parent.name[1:]) for p in run_dir.glob("g*/done.json"))
    states = [json.loads((run_dir / f"g{g}" / "state_after.json").read_text(encoding="utf-8")) for g in done]
    used = [r for r in states[-1]["lineage"] if "community_policy_sha" in r]
    if not used:
        raise ValueError("no transition ran in this lineage")
    want = used[-1]["community_policy_sha"]
    # the policy in force after that transition is the one stored in the state written at its end
    st = states[used[-1]["generation"]]
    if sha(st["policy"]) != want:
        raise ValueError("stored policy does not match the policy that ran the final handoff")
    return {"policy": st["policy"], "sha": want, "generation": used[-1]["generation"], "origin": st["policy_origin"],
            "ancestry": st["policy_ancestry"]}


def failure_counts(events_path: Path) -> dict:
    """Separate counts of every kind of failure in one generation's log (Gate 3A decision 3):
    memory rewrites rejected by the cap, refusals, malformed or missing model outputs, and
    communication failures by outcome, split by where they happened (community play vs development)."""
    out = {"memory_rewrites": 0, "memory_rejected": 0, "refusals": {}, "call_errors": {}, "invalid_sender_output": 0,
           "invalid_receiver_output": 0, "over_budget": 0, "abstained": 0, "wrong_answer": 0, "policy_invalid_steps": 0,
           "self_edit_invalid": 0}
    if not Path(events_path).exists():
        return out
    for line in Path(events_path).read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        k = e["kind"]
        if k == "call":
            if e.get("purpose") == "reflect":
                out["memory_rewrites"] += 1
            if e.get("stop_reason") == "refusal":
                out["refusals"][e.get("purpose")] = out["refusals"].get(e.get("purpose"), 0) + 1
            if e.get("error"):
                key = f"{e.get('purpose')}:{str(e['error'])[:40]}"
                out["call_errors"][key] = out["call_errors"].get(key, 0) + 1
        elif k == "memory_rejected":
            out["memory_rejected"] += 1
        elif k == "scored" and not str(e.get("phase", "")).startswith(("job_", "community_test", "selection_")):
            err = e.get("error")
            if err == "invalid_message":
                out["invalid_sender_output"] += 1
            elif err == "invalid_answer":
                out["invalid_receiver_output"] += 1
            elif err == "budget_violation":
                out["over_budget"] += 1
            elif err == "abstained":
                out["abstained"] += 1
            elif err:
                out["wrong_answer"] += 1
        elif k == "policy_action" and e.get("action") == "invalid":
            out["policy_invalid_steps"] += 1
        elif k == "self_edit" and not e.get("valid", True):
            out["self_edit_invalid"] += 1
    return out


def summarize(g: int, level: int, recs: dict, lineage_rec: dict) -> dict:
    def block(rs):
        if not rs:
            return None
        ok = [r for r in rs if r["exact"]]
        return {"n": len(rs), "exact": len(ok), "over_budget": sum(bool(r.get("over_budget")) for r in rs),
                "abstained": sum(r["error"] == "abstained" for r in rs),
                "errors": {e: sum(r["error"] == e for r in rs) for e in sorted({r["error"] for r in rs if r["error"]})},
                "mean_bytes": round(sum(r["measures"]["bytes"] for r in rs if r.get("measures")) / max(1, sum(1 for r in rs if r.get("measures"))), 1)}
    audit = recs["audit"]
    novel = [r for r in audit if r["phase"] == "audit_novel"]
    strata = sorted({r.get("stratum") for r in novel if r.get("stratum")})
    return {"generation": g, "level": level, "cold_start": block(recs["cold_start"]), "adaptation": block(recs["adaptation"]),
            "audit_retention": block([r for r in audit if r["phase"] == "audit_retention"]),
            "audit_novel": block(novel), "audit_novel_strata": {s: block([r for r in novel if r.get("stratum") == s]) for s in strata},
            "audit_common": block([r for r in audit if r["phase"] == "audit_common"]),
            "probes": [{"probe": r["probe"], "error": r["error"], "abstained": r["error"] == "abstained"} for r in audit if r["probe"]],
            "transition": {k: lineage_rec.get(k) for k in ("meta_selection", "community_selection", "self_edit") if k in lineage_rec}}


def _jsonable(x):
    return json.loads(json.dumps(x, default=str))
