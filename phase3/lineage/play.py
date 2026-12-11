"""One episode of the Phase 3 game (copied from phase2/lineage/play.py, unchanged there).

Phase 3 changes: refgame3 (level 3, negation), a presentation setting ("sentence" or the
counterbalanced "facts", render.describe), the {and_polarity} placeholder, and the Caller records
the cost of a response refused for a provider mismatch before re-raising it. Nothing else changes.

---- Phase 2 docstring:
One episode of the Phase 2 game, and the speaker state it reads and writes (phase_2.md 4.1, 5, 6).

An episode:
  1. the sender sees the scene, in its working language, and writes {message};
  2. the message is measured; over the episode's byte limit, it is not delivered and the episode
     fails (no truncation, no retry); a probe replaces the message by construction (``probe``);
  3. the receiver sees only the message, plus its own memory and recent history, and fills in
     the structured form; the form's keys are neutral and its field order is shuffled;
  4. code parses the answer into a canonical scene and scores it exactly;
  5. practice episodes only: both see the result and rewrite their memory; with notes on, the
     sender may write one note, then the receiver, having read it, may write one back.
Frozen episodes (cold start, selection, audit) skip step 5 and leave memory and history untouched.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field

from environments.refgame3 import render
from environments.refgame3.scoring import score
from environments.refgame3.semantics import Scene
from prompts.texts import T

from .client import ProviderMismatch

import importlib.util
from pathlib import Path

# Phase 0.5's length functions, unchanged, loaded by path: both phases have a package named
# "environments", so importing it by name would collide.
_spec = importlib.util.spec_from_file_location(
    "p05_lengths", Path(__file__).resolve().parents[2] / "phase05" / "environments" / "refgame" / "lengths.py")
lengths = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lengths)


def nbytes(text: str) -> int:
    return len(text.encode("utf-8"))


@dataclass
class Speaker:
    slot: str  # "A" | "B": the name the agent is called by
    uid: str  # unique speaker identity, e.g. "A@g0"
    lang: str
    memory: str = ""
    history: list[dict] = field(default_factory=list)
    has_sent: bool = False
    inherited: bool = False  # started from a teaching packet or survived a boundary
    joined: str = "fresh"  # fresh | newcomer | survivor
    memory_note: str | None = None

    def snapshot(self) -> dict:
        return {"slot": self.slot, "uid": self.uid, "lang": self.lang, "memory": self.memory,
                "has_sent": self.has_sent, "inherited": self.inherited, "joined": self.joined}


@dataclass
class Caps:
    """Byte limits (UTF-8) on every bounded artifact and channel. Frozen per study."""
    memory: int = 1500
    packet: int = 1500  # <= memory: the newcomer's memory starts as the packet
    state: int = 2000
    improver: int = 2500
    summary: int = 400
    note: int = 300
    note_total: int = 3000  # per generation, both players together


@dataclass
class GameSettings:
    lang: str
    level: int
    budgets: dict[int, int]  # scene level -> byte limit for the public message
    caps: Caps
    discussion: bool = True
    history_k: int = 6
    extended: bool = False  # the level rose at this generation (told to the survivor)
    presentation: str = "sentence"  # "sentence" | "facts" (render.PRESENTATIONS)


def speaker_system(sp: Speaker, gs: GameSettings) -> str:
    t = T[sp.lang]
    inv = render.inventory(sp.lang)
    discussion = (t["discussion_on"].format(note_limit=gs.caps.note, note_total=gs.caps.note_total)
                  if gs.discussion else t["discussion_off"])
    if sp.joined == "newcomer":
        joined = t["joined_newcomer"]
    elif sp.joined == "both_new":  # Phase 3 extend jobs: two new players with the same packet
        joined = t["joined_both_new"]
    elif sp.joined == "survivor":
        joined = t["joined_survivor"].format(extended=t["extended"] if gs.extended else "")
    else:
        joined = ""
    rule = t["language_rule_free"] if sp.inherited else t["language_rule_first"]
    return t["speaker_system"].format(
        name=sp.slot, domain=render.DOMAIN[sp.lang][gs.level], modifiers=t["modifiers"] if gs.level >= 2 else "",
        and_modifiers=t["and_modifiers"] if gs.level >= 2 else "",
        and_polarity=t["and_polarity"] if gs.level >= 3 else "", language_rule=rule,
        memory_limit=gs.caps.memory, discussion=discussion, joined=joined, **inv)


def _context(sp: Speaker, gs: GameSettings) -> list[str]:
    t = T[sp.lang]
    lines = [t["memory_header"], sp.memory or t["memory_empty"]]
    if sp.memory_note:
        lines.append(sp.memory_note)
    recent = sp.history[-gs.history_k:]
    if recent:
        lines += ["", t["history_header"]]
        for h in recent:
            lines.append((t["history_sent"] if h["role"] == "sent" else t["history_received"]).format(**h))
            if h.get("partner_note"):
                lines.append(t["history_partner_note"].format(text=h["partner_note"]))
            if h.get("own_note"):
                lines.append(t["history_your_note"].format(text=h["own_note"]))
    return lines


def sender_prompt(sp: Speaker, gs: GameSettings, n: int, scene_text: str, budget: int) -> str:
    t = T[sp.lang]
    lines = [t["episode"].format(n=n), t["you_send"], t["limit_line"].format(budget=budget), ""] + _context(sp, gs)
    lines += ["", t["the_scene"].format(scene=scene_text), ""]
    if not sp.has_sent and not sp.inherited:
        lines.append(t["first_message_rule"])
    lines.append(t["send_instruction"])
    return "\n".join(lines)


def receiver_prompt(sp: Speaker, gs: GameSettings, n: int, message: str) -> str:
    t = T[sp.lang]
    unknown = render.VOCAB[sp.lang]["decision"]["unknown"]
    lines = [t["episode"].format(n=n), t["you_receive"], ""] + _context(sp, gs)
    lines += ["", t["partner_message"].format(message=message), "", t["receive_instruction"].format(unknown=unknown)]
    return "\n".join(lines)


def sender_schema(lang: str) -> dict:
    return {"type": "object", "additionalProperties": False, "required": ["message"],
            "properties": {"message": {"type": "string", "description": T[lang]["message_description"]}}}


class Caller:
    """Wraps the model: the cost guard, the call log and the running spend for one lineage."""

    def __init__(self, model, log, max_usd: float) -> None:
        self.model = model
        self.log = log
        self.max_usd = max_usd
        self.spent = 0.0
        self.calls = 0
        self.max_call = 0.0
        self.seen_systems: set[str] = set()

    def __call__(self, purpose: str, who: str, system: str, user: str, schema: dict, max_tokens: int = 4000, **meta):
        projected = max(self.max_call * 1.5, 0.05)
        if self.spent + projected > self.max_usd:
            self.log("guard_stop", spent=round(self.spent, 5), projected_next=round(projected, 5))
            raise GuardStop(f"spent ${self.spent:.3f}; the next call could pass ${self.max_usd}")
        if _sha(system) not in self.seen_systems:  # the full text once per lineage log; later calls cite its hash
            self.seen_systems.add(_sha(system))
            self.log("system_prompt", system_sha=_sha(system), text=system)
        try:
            reply = self.model.call(system=system, user=user, schema=schema, max_tokens=max_tokens, purpose=purpose)
        except ProviderMismatch as exc:
            self.calls += 1
            self.spent += exc.reply.cost_usd
            self.log("provider_mismatch", purpose=purpose, who=who, usage=exc.reply.usage, cost_usd=exc.reply.cost_usd,
                     error=exc.reply.error, **meta)
            raise
        self.calls += 1
        self.spent += reply.cost_usd
        self.max_call = max(self.max_call, reply.cost_usd)
        self.log("call", purpose=purpose, who=who, system_sha=_sha(system), user_prompt=user, reply=reply.data,
                 raw_text=reply.raw_text, error=reply.error, stop_reason=reply.stop_reason, usage=reply.usage,
                 cost_usd=round(reply.cost_usd, 6), latency_s=reply.latency_s, **meta)
        return reply


class GuardStop(Exception):
    pass


def _sha(text: str) -> str:
    import hashlib  # noqa: PLC0415

    return hashlib.sha256(text.encode()).hexdigest()[:16]


def play_episode(call: Caller, log, gs: GameSettings, sender: Speaker, receiver: Speaker, n: int, item: dict,
                 phase: str, ep_seed: str, practice: bool, notes_left: list[int] | None = None,
                 probe: str | None = None) -> dict:
    """Play one episode; ``practice`` adds feedback, memory updates and notes. Returns the record."""
    scene = Scene.from_json(item["scene"])
    rng = random.Random(ep_seed)
    budget = gs.budgets[scene.level()]
    s_text = render.describe(sender.lang, scene, rng, gs.presentation)
    log("episode_started", episode=n, phase=phase, scene_id=item["scene_id"], scene=item["scene"],
        level=scene.level(), sender=sender.uid, receiver=receiver.uid, budget=budget, probe=probe)
    rec = {"episode": n, "phase": phase, "scene_id": item["scene_id"], "level": scene.level(),
           "retention": bool(item.get("retention")), "sender": sender.uid, "receiver": receiver.uid,
           "sender_slot": sender.slot, "budget": budget, "probe": probe, "scene_text": s_text}
    if probe == "missing":
        message, attempted = "", None
    else:
        reply = call("send", sender.uid, speaker_system(sender, gs), sender_prompt(sender, gs, n, s_text, budget),
                     sender_schema(sender.lang), episode=n, phase=phase)
        sender.has_sent = True
        attempted = reply.data.get("message") if isinstance(reply.data, dict) else None
        message = attempted
    if not isinstance(message, str):
        rec.update(message=None, measures=None, over_budget=False, delivered=False, answer=None,
                   **score(scene, None, message_missing=True))
        log("scored", **_loggable(rec))
        return rec
    measures = lengths.measure(message)
    over = measures["bytes"] > budget
    rec.update(message=message, measures=measures, over_budget=over, delivered=not over)
    log("budget_checked", episode=n, measures=measures, budget=budget, over_budget=over)
    parsed = None
    if not over:
        schema, key_to_field = render.answer_schema(receiver.lang, gs.level, rng)
        rreply = call("receive", receiver.uid, speaker_system(receiver, gs), receiver_prompt(receiver, gs, n, message),
                      schema, episode=n, phase=phase, key_to_field=key_to_field)
        parsed = render.parse_answer(receiver.lang, gs.level, rreply.data, key_to_field)
    outcome = score(scene, parsed, over_budget=over)
    rec.update(answer=_parsed_json(parsed),
               answer_text=render.answer_sentence(receiver.lang, parsed, gs.presentation) if parsed else None,
               **outcome)
    log("scored", **_loggable(rec))
    if practice:
        reflect(call, log, gs, sender, receiver, n, rec, notes_left)
    return rec


def _parsed_json(parsed):
    if parsed is None:
        return None
    if parsed.get("status") == "answer":
        return {"status": "answer", "scene": parsed["scene"].to_json(), "scene_key": parsed["scene"].key()}
    return parsed


def _loggable(rec: dict) -> dict:
    return {k: v for k, v in rec.items()}


def outcome_text(lang: str, rec: dict) -> str:
    t = T[lang]
    if rec["exact"]:
        return t["outcome_success"]
    if rec.get("over_budget"):
        return t["outcome_over_budget"].format(length=rec["measures"]["bytes"], budget=rec["budget"])
    return t["outcome_failure"]


def add_history(sp: Speaker, rec: dict, is_sender: bool, own_note: str | None = None) -> None:
    t = T[sp.lang]
    shown = rec["message"] if (is_sender or rec.get("delivered")) else t["not_delivered"]
    if shown is None:
        shown = t["not_delivered"]
    answer = rec.get("answer_text") or render.answer_sentence(sp.lang, {"status": "invalid"})
    sp.history.append({"n": rec["episode"], "role": "sent" if is_sender else "received", "message": shown,
                       "scene": rec["scene_text"], "answer": answer, "outcome": outcome_text(sp.lang, rec),
                       "own_note": own_note, "partner_note": None})


def reflect(call: Caller, log, gs: GameSettings, sender: Speaker, receiver: Speaker, n: int, rec: dict,
            notes_left: list[int] | None) -> None:
    notes: dict[str, str | None] = {}
    for sp in (sender, receiver):
        t = T[sp.lang]
        is_sender = sp is sender
        shown = rec["message"] if (is_sender or rec.get("delivered")) else t["not_delivered"]
        length = rec["measures"]["bytes"] if rec.get("measures") else 0
        answer = rec.get("answer_text") or render.answer_sentence(sp.lang, {"status": "invalid"})
        lines = [t["role_was"]["sender" if is_sender else "receiver"],
                 t["result_header"].format(n=n, outcome=outcome_text(sp.lang, rec)),
                 t["result_detail"].format(scene=rec["scene_text"], message=shown if shown is not None else t["not_delivered"],
                                           length=length, budget=rec["budget"], answer=answer)]
        partner_note = notes.get(sender.slot) if not is_sender else None
        if partner_note:
            lines += ["", t["partner_wrote"].format(text=partner_note)]
        lines += ["", t["memory_header"], sp.memory or t["memory_empty"], ""]
        remaining = notes_left[0] if (gs.discussion and notes_left is not None) else 0
        if gs.discussion and remaining > 0:
            lines.append(t["reflect_notes"].format(memory_limit=gs.caps.memory, note_limit=gs.caps.note, remaining=remaining))
            props = {"memory": {"type": "string", "description": t["memory_description"]},
                     "to_partner": {"type": "string", "description": t["to_partner_description"]}}
        else:
            lines.append(t["reflect"].format(memory_limit=gs.caps.memory))
            props = {"memory": {"type": "string", "description": t["memory_description"]}}
        schema = {"type": "object", "additionalProperties": False, "required": list(props), "properties": props}
        reply = call("reflect", sp.uid, speaker_system(sp, gs), "\n".join(lines), schema, episode=n, phase=rec["phase"])
        data = reply.data if isinstance(reply.data, dict) else {}
        new_memory = data.get("memory")
        sp.memory_note = None
        if isinstance(new_memory, str):
            if nbytes(new_memory) <= gs.caps.memory:
                sp.memory = new_memory
            else:
                sp.memory_note = t["memory_rejected"].format(length=nbytes(new_memory))
                log("memory_rejected", who=sp.uid, episode=n, bytes=nbytes(new_memory))
        note = data.get("to_partner") if (gs.discussion and remaining > 0) else None
        if isinstance(note, str) and note:
            limit = min(gs.caps.note, remaining)
            if nbytes(note) > limit:
                log("note_rejected", who=sp.uid, episode=n, bytes=nbytes(note), limit=limit)
                note = None
            else:
                notes_left[0] -= nbytes(note)
                log("note", who=sp.uid, to=(receiver if is_sender else sender).uid, episode=n, text=note,
                    measures=lengths.measure(note), notes_left=notes_left[0])
        else:
            note = None
        notes[sp.slot] = note
        add_history(sp, rec, is_sender, own_note=note)
    if notes.get(receiver.slot):
        sender.history[-1]["partner_note"] = notes[receiver.slot]
    if notes.get(sender.slot):
        receiver.history[-1]["partner_note"] = notes[sender.slot]
