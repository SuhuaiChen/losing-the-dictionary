"""The immutable lineage controller (phase_2.md 6, 7, 8). No agent can edit anything in this file.

One lineage = one (block seed, arm, working language). Arms:
  A  fresh       both players start fresh at every generation; no proposal, no inheritance
  B  cumulative  one player replaced per boundary; the newcomer starts from the teaching packet;
                 the improver is M0 at every generation (enforced)
  C  recursive   as B, but the accepted proposal also sets the next improver M_(g+1), which is the
                 text actually sent in the next proposal call

Generation g (level L = schedule[g]), indexing convention (frozen): the state *played* in g is
audited in g; the proposal made at the end of g is the candidate state for g+1.
  1 acquire     instantiate the pair (fresh / newcomer + survivor)
  2 cold start  (g > 0) frozen episodes, no feedback while playing; results then join both histories
  3 practice    adaptation episodes with feedback, memory rewrites and bounded notes
  4 audit       frozen, no feedback: retention, novel, common, probes. Never shown to any agent.
  5 propose     (B, C; not after the last generation) one call with the improver in force
  6 select      incumbent vs candidate on selection_dev: a fresh newcomer starting from each
                packet plays with a frozen copy of the player who stays. Candidate must be strictly
                better on (exact, retention exact, -mean bytes of successful messages, -packet bytes).
  7 transmit    the accepted state passes on; the scheduled slot is replaced next generation
State is written after every generation (state_after.json); a rerun resumes after the last
completed generation and moves any half-finished generation directory aside (never deletes it).
"""

from __future__ import annotations

import copy
import hashlib
import json
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

from environments.refgame2 import datasets, render
from environments.refgame2.semantics import SEMANTICS_VERSION
from prompts.texts import PROMPTS_VERSION, T

from .play import Caller, Caps, GameSettings, GuardStop, Speaker, add_history, nbytes, play_episode

CONTROLLER_VERSION = "p2-controller-v2"  # v2: one fixed retry when a proposal is over a byte cap


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


@dataclass
class LineageConfig:
    block_seed: int
    arm: str  # A | B | C
    lang: str  # en | pt-BR
    schedule: list[int]
    budgets: dict[int, int]  # scene level -> message byte limit
    caps: Caps = field(default_factory=Caps)
    sizes: datasets.Sizes = field(default_factory=datasets.Sizes)
    discussion: bool = True
    first_sender: str = "A"  # sends first in every generation's first episode
    first_replaced: str = "A"  # replaced at the boundary into g1; then alternates
    history_k: int = 6
    probes: tuple[str, ...] = ("missing",)
    max_usd: float = 10.0
    improver_max_tokens: int = 16000
    speaker_max_tokens: int = 4000

    def __post_init__(self) -> None:
        assert self.arm in ("A", "B", "C") and self.lang in T
        self.budgets = {int(k): int(v) for k, v in self.budgets.items()}
        if isinstance(self.caps, dict):
            self.caps = Caps(**self.caps)
        if isinstance(self.sizes, dict):
            self.sizes = datasets.Sizes(**self.sizes)
        assert self.caps.packet <= self.caps.memory


def other(slot: str) -> str:
    return "B" if slot == "A" else "A"


def replaced_slot(cfg: LineageConfig, g: int) -> str:
    """The slot whose player is new at generation g (g >= 1): first_replaced, then alternating."""
    return cfg.first_replaced if g % 2 == 1 else other(cfg.first_replaced)


def initial_state(cfg: LineageConfig) -> dict:
    return {"generation": 0, "speakers": {}, "packet": "", "language_state": "", "improver": T[cfg.lang]["m0"],
            "improver_origin": "M0", "lineage": []}


class Lineage:
    def __init__(self, cfg: LineageConfig, model, run_dir: Path) -> None:
        self.cfg = cfg
        self.model = model
        self.run_dir = Path(run_dir)
        self.run_dir.mkdir(parents=True, exist_ok=True)
        self.block = datasets.build_block(cfg.block_seed, cfg.schedule, cfg.sizes)
        self._log_path: Path | None = None
        self.caller = Caller(model, self.log, cfg.max_usd)
        meta = {"config": _jsonable(asdict(cfg)), "model": model.settings(), "versions": {
            "controller": CONTROLLER_VERSION, "prompts": PROMPTS_VERSION, "render": render.RENDER_VERSION,
            "semantics": SEMANTICS_VERSION, "datasets": datasets.DATASET_VERSION}, "dataset_hashes": self.block["hashes"],
            "m0_sha": sha(T[cfg.lang]["m0"])}
        (self.run_dir / "lineage.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        (self.run_dir / "dataset.json").write_text(json.dumps(self.block, ensure_ascii=False), encoding="utf-8")

    # ------------------------------------------------------------ logging and persistence
    def log(self, kind: str, **data) -> None:
        rec = {"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "kind": kind, **data}
        path = self._log_path or (self.run_dir / "events.jsonl")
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

    # ------------------------------------------------------------ the loop
    def run(self) -> dict:
        state = self._resume()
        stopped = None
        try:
            for g in range(state["generation"], len(self.cfg.schedule)):
                state = self.generation(g, state)
        except GuardStop as exc:
            stopped = str(exc)
            self.log("lineage_stopped", reason=stopped)
        summary = {"run_dir": str(self.run_dir), "spent_usd": round(self.caller.spent, 5), "calls": self.caller.calls,
                   "stopped": stopped, "completed_generations": state["generation"]}
        (self.run_dir / "run_summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
        return summary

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

    def generation(self, g: int, state: dict) -> dict:
        cfg = self.cfg
        level = cfg.schedule[g]
        gdir = self.run_dir / f"g{g}"
        gdir.mkdir(parents=True, exist_ok=True)
        self._log_path = gdir / "events.jsonl"
        self.caller.seen_systems.clear()  # each generation's log carries the full system texts it used
        parts = self.block["generations"][g]["partitions"]
        sp = self._speakers(state, g)
        gs = GameSettings(cfg.lang, level, cfg.budgets, cfg.caps, cfg.discussion, cfg.history_k,
                          extended=g > 0 and level > cfg.schedule[g - 1])
        self.log("generation_started", generation=g, level=level, arm=cfg.arm,
                 speakers={k: v.snapshot() for k, v in sp.items()}, packet_sha=sha(state["packet"]),
                 improver_sha=sha(state["improver"]), state_sha=sha(state["language_state"]))
        seed = lambda phase, i: f"{cfg.block_seed}/g{g}/{phase}/{i}"  # noqa: E731  (same in every arm)
        n = 0
        recs: dict[str, list] = {"cold_start": [], "adaptation": [], "audit": []}

        if g > 0:
            for i, item in enumerate(parts["cold_start"]):
                n += 1
                snd, rcv = self._order(sp, i, cfg.first_sender)
                recs["cold_start"].append(play_episode(self.caller, self.log, gs, snd, rcv, n, item, "cold_start",
                                                       seed("cold", i), practice=False))
            for r in recs["cold_start"]:  # results become visible only after the block
                for s in sp.values():
                    add_history(s, r, is_sender=(s.uid == r["sender"]))
        notes_left = [cfg.caps.note_total]
        for i, item in enumerate(parts["adaptation"]):
            n += 1
            snd, rcv = self._order(sp, i, cfg.first_sender)
            recs["adaptation"].append(play_episode(self.caller, self.log, gs, snd, rcv, n, item, "adaptation",
                                                   seed("adapt", i), practice=True, notes_left=notes_left))
        frozen_mem = {k: v.memory for k, v in sp.items()}
        self.log("audit_started", frozen_memory=frozen_mem)
        audit_items = ([("audit_retention", it) for it in parts["audit_retention"]]
                       + [("audit_novel", it) for it in parts["audit_novel"]]
                       + [("audit_common", it) for it in parts["audit_common"]])
        audit_sp = {k: copy.deepcopy(v) for k, v in sp.items()}  # audit never changes the players
        for i, (name, item) in enumerate(audit_items):
            n += 1
            snd, rcv = self._order(audit_sp, i, cfg.first_sender)
            recs["audit"].append(play_episode(self.caller, self.log, gs, snd, rcv, n, item, name, seed("audit", i),
                                              practice=False))
        for j, probe in enumerate(cfg.probes):
            n += 1
            item = parts["audit_novel"][j % len(parts["audit_novel"])]
            snd, rcv = self._order(audit_sp, j, other(cfg.first_sender))
            recs["audit"].append(play_episode(self.caller, self.log, gs, snd, rcv, n, item, f"probe_{probe}",
                                              seed("probe", j), practice=False, probe=probe))
        assert {k: v.memory for k, v in sp.items()} == frozen_mem

        lineage_rec = {"generation": g, "level": level, "improver_sha_in": sha(state["improver"]),
                       "packet_sha_in": sha(state["packet"]), "state_sha_in": sha(state["language_state"])}
        next_state = {"generation": g + 1, "speakers": {k: v.snapshot() for k, v in sp.items()},
                      "packet": state["packet"], "language_state": state["language_state"],
                      "improver": state["improver"], "improver_origin": state["improver_origin"],
                      "lineage": list(state["lineage"])}
        selection = None
        if cfg.arm in ("B", "C") and g + 1 < len(cfg.schedule):
            candidate = self.propose(g, state, sp, gs, recs)
            selection = self.select(g, state, candidate, sp, gs, parts["selection_dev"])
            lineage_rec.update(candidate=candidate["record"], selection=selection)
            if selection["accepted"]:
                next_state.update(packet=candidate["packet"], language_state=candidate["language_state"])
                if cfg.arm == "C":
                    next_state["improver"] = candidate["improver"]
                    next_state["improver_origin"] = f"g{g}"
        if cfg.arm == "B":
            assert next_state["improver"] == T[cfg.lang]["m0"], "fixed arm: the improver must stay M0"
        lineage_rec.update(packet_sha_out=sha(next_state["packet"]), improver_sha_out=sha(next_state["improver"]),
                           improver_changed=sha(next_state["improver"]) != sha(state["improver"]))
        next_state["lineage"].append(lineage_rec)
        summary = summarize(g, level, recs, selection)
        (gdir / "state_after.json").write_text(json.dumps(next_state, ensure_ascii=False, indent=1), encoding="utf-8")
        (gdir / "done.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
        self.log("generation_ended", summary=summary, lineage=lineage_rec)
        return next_state

    # ------------------------------------------------------------ proposal and selection
    def improver_request(self, g: int, state: dict, sp: dict[str, Speaker], gs: GameSettings, recs: dict) -> tuple[str, str, dict]:
        cfg, t = self.cfg, T[self.cfg.lang]
        leaving = replaced_slot(cfg, g + 1)
        inv = render.inventory(cfg.lang)
        system = t["improver_system"].format(
            domain=render.DOMAIN[cfg.lang][gs.level], modifiers=t["modifiers"] if gs.level >= 2 else "",
            memory_limit=cfg.caps.memory, leaving=leaving, staying=other(leaving), state_limit=cfg.caps.state,
            packet_limit=cfg.caps.packet, summary_limit=cfg.caps.summary,
            next_instructions=(t["next_instructions_field"].format(improver_limit=cfg.caps.improver)
                               if cfg.arm == "C" else ""), **inv)
        lines = [t["improver_user_header"], state["improver"], "", t["improver_level"].format(domain=render.DOMAIN[cfg.lang][gs.level]),
                 "", t["improver_state"], state["language_state"] or "(—)", "", t["improver_packet"], state["packet"] or "(—)",
                 "", t["improver_memories"]]
        for slot in ("A", "B"):
            lines.append(f"{slot}: {sp[slot].memory or '(—)'}")
        lines += ["", f"{t['improver_records']}:"]
        notes = _notes_by_episode(self._log_path)
        for r in recs["cold_start"] + recs["adaptation"]:
            lines.append(t["improver_episode"].format(
                n=r["episode"], phase=t["phase_names"][r["phase"]], sender=r["sender_slot"], scene=r["scene_text"],
                message=r["message"] if r["message"] is not None else "—",
                length=r["measures"]["bytes"] if r.get("measures") else 0, budget=r["budget"],
                answer=r.get("answer_text") or "—", outcome=_outcome(t, r)))
            for nt in notes.get(r["episode"], []):
                lines.append(t["improver_note"].format(frm=nt["from"], to=nt["to"], n=r["episode"], text=nt["text"]))
        props = {"language_state": {"type": "string", "description": t["state_description"]},
                 "teaching_packet": {"type": "string", "description": t["packet_description"]},
                 "summary": {"type": "string", "description": t["summary_description"]}}
        if cfg.arm == "C":
            props["next_instructions"] = {"type": "string", "description": t["next_description"]}
        schema = {"type": "object", "additionalProperties": False, "required": list(props), "properties": props}
        return system, "\n".join(lines), schema

    def _check_proposal(self, d) -> tuple[str | None, list[tuple[str, int, int]]]:
        """(why invalid or None, [(field, bytes, limit)] for every field over its byte cap)."""
        cfg = self.cfg
        if not isinstance(d, dict):
            return "no structured reply", []
        limits = {"language_state": cfg.caps.state, "teaching_packet": cfg.caps.packet, "summary": cfg.caps.summary}
        if cfg.arm == "C":
            limits["next_instructions"] = cfg.caps.improver
        for k in limits:
            if not isinstance(d.get(k), str):
                return f"{k} missing", []
        over = [(k, nbytes(d[k]), lim) for k, lim in limits.items() if nbytes(d[k]) > lim]
        if over:
            return "; ".join(f"{k} {n} bytes > {lim}" for k, n, lim in over), over
        if cfg.arm == "C" and not d["next_instructions"].strip():
            return "next_instructions empty", []
        return None, []

    def propose(self, g: int, state: dict, sp: dict[str, Speaker], gs: GameSettings, recs: dict) -> dict:
        """One proposal. If it breaks only byte caps, the improver gets exactly one retry: the same
        request plus a fixed message naming each field, its size and its limit, and its own previous
        reply unchanged. Identical in arms B and C; nothing is rewritten for the model."""
        cfg, t = self.cfg, T[self.cfg.lang]
        system, user, schema = self.improver_request(g, state, sp, gs, recs)
        reply = self.caller("propose", "improver", system, user, schema, max_tokens=cfg.improver_max_tokens,
                            generation=g, improver_sha=sha(state["improver"]))
        d = reply.data if isinstance(reply.data, dict) else None
        why, over = self._check_proposal(d)
        if d is None:
            why = f"no structured reply ({reply.error})"
        first_why, retried = None, False
        if over:
            first_why, retried = why, True
            problems = "\n".join(t["improver_retry_line"].format(field=k, size=n, limit=lim) for k, n, lim in over)
            retry_user = user + "\n\n" + t["improver_retry"].format(
                problems=problems, previous=json.dumps(d, ensure_ascii=False))
            reply = self.caller("propose", "improver", system, retry_user, schema, max_tokens=cfg.improver_max_tokens,
                                generation=g, improver_sha=sha(state["improver"]), retry=True)
            d = reply.data if isinstance(reply.data, dict) else None
            why, _ = self._check_proposal(d)
            if d is None:
                why = f"no structured reply on retry ({reply.error})"
        cand = {"valid": why is None, "why": why, "retried": retried, "first_why": first_why}
        if why is None:
            cand.update(packet=d["teaching_packet"], language_state=d["language_state"], summary=d["summary"],
                        improver=d.get("next_instructions", state["improver"]))
        cand["record"] = {"valid": why is None, "why": why, "retried": retried, "first_why": first_why,
                          **({"packet_sha": sha(cand["packet"]), "state_sha": sha(cand["language_state"]),
                              "improver_sha": sha(cand["improver"]), "summary": cand["summary"],
                              "packet_bytes": nbytes(cand["packet"]), "improver_bytes": nbytes(cand["improver"])}
                             if why is None else {})}
        self.log("candidate", generation=g, **{k: v for k, v in cand.items() if k != "record"})
        return cand

    def select(self, g: int, state: dict, cand: dict, sp: dict[str, Speaker], gs: GameSettings, items: list) -> dict:
        if not cand["valid"]:
            return {"accepted": False, "reason": f"invalid candidate: {cand['why']}"}
        leaving = replaced_slot(self.cfg, g + 1)
        stay = sp[other(leaving)]
        sel_gs = GameSettings(gs.lang, gs.level, gs.budgets, gs.caps, gs.discussion, gs.history_k, extended=False)
        scores = {}
        for name, packet in (("incumbent", state["packet"]), ("candidate", cand["packet"])):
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
        accepted = rank(scores["candidate"]) > rank(scores["incumbent"])
        result = {"accepted": accepted, "scores": scores}
        self.log("selection", generation=g, **result)
        return result


def rank(s: dict) -> tuple:
    """Lexicographic fitness on selection_dev (frozen): higher is better."""
    mean = s["mean_bytes_success"] if s["mean_bytes_success"] is not None else float("inf")
    return (s["exact"], s["retention_exact"], -mean, -s["packet_bytes"])


def _outcome(t: dict, r: dict) -> str:
    if r["exact"]:
        return t["outcome_success"]
    if r.get("over_budget"):
        return t["outcome_over_budget"].format(length=r["measures"]["bytes"], budget=r["budget"])
    return t["outcome_failure"]


def _notes_by_episode(path: Path | None) -> dict[int, list]:
    out: dict[int, list] = {}
    if path is None or not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        rec = json.loads(line)
        if rec["kind"] == "note":
            out.setdefault(rec["episode"], []).append({"from": rec["who"].split("@")[0], "to": rec["to"].split("@")[0],
                                                       "text": rec["text"]})
    return out


def summarize(g: int, level: int, recs: dict, selection: dict | None) -> dict:
    def block(rs):
        if not rs:
            return None
        ok = [r for r in rs if r["exact"]]
        return {"n": len(rs), "exact": len(ok), "over_budget": sum(bool(r.get("over_budget")) for r in rs),
                "abstained": sum(r["error"] == "abstained" for r in rs),
                "errors": {e: sum(r["error"] == e for r in rs) for e in sorted({r["error"] for r in rs if r["error"]})},
                "mean_bytes": round(sum(r["measures"]["bytes"] for r in rs if r.get("measures")) / max(1, sum(1 for r in rs if r.get("measures"))), 1)}
    audit = recs["audit"]
    return {"generation": g, "level": level, "cold_start": block(recs["cold_start"]), "adaptation": block(recs["adaptation"]),
            "audit_retention": block([r for r in audit if r["phase"] == "audit_retention"]),
            "audit_novel": block([r for r in audit if r["phase"] == "audit_novel"]),
            "audit_common": block([r for r in audit if r["phase"] == "audit_common"]),
            "probes": [{"probe": r["probe"], "error": r["error"], "abstained": r["error"] == "abstained"}
                       for r in audit if r["probe"]],
            "selection": selection}


def _jsonable(x):
    return json.loads(json.dumps(x, default=str))
