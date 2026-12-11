"""Versioned semantic representation for the Phase 3 referential game (phase_3.md 4.1, 4.2).

Extends Phase 2's refgame2 semantics (phase2/environments/refgame2/semantics.py, unchanged) by one
new level. Everything a G0-G2 scene means is identical: an event with positive polarity has the
same canonical key as in refgame2, so every refgame2 scene, dataset and score is reproduced
exactly (tests/test_refgame3_regression.py checks this against the Phase 2 code itself).

A scene is an ordered tuple of steps; a step is a set of one or two events that happen at the
same time; an event is (actor, relation, patient, modifier, polarity). Objects are (colour, shape).

- Inside one scene every mention of the same (colour, shape) is the same object.
- An object never acts on itself, and the same (actor, relation, patient) occurs at most once in
  a scene, whatever its polarity or modifier. Repetition is the modifier "twice".
- Events in the same step are unordered (canonicalisation sorts them); steps are ordered.

Level 3 (new, phase_3.md 4.1 "negated events"): polarity.
- An event with polarity "neg" is stated as *not happening* at that moment: that action between
  those two objects did not take place then. It is a proposition, not an observed motion.
- Scope rule (frozen): negation scopes over the whole event and never over its modifier. A negated
  event has modifier "none"; "does not push twice" (ambiguous between not-at-all and not-twice) is
  not a meaning of this space.
- A level-3 scene has 2 or 3 events, at least one negated and at least one positive event; any of
  the level-2 features (modifiers on positive events, one simultaneous pair) may also occur.
- Equivalence is canonical and structural: two scenes are the same meaning iff their canonical
  keys are equal. No truth-table reasoning: "X does not push Y" is never equivalent to anything
  else. Moving the negation to another event, or flipping one event's polarity, changes the meaning.

Levels:
  0  one event, no modifier (the Phase 0.5/1 game)
  1  two sequential events, no modifiers, often sharing a participant
  2  two or three events, modifiers ("twice", "long"), at most one simultaneous pair
  3  level 2 plus scoped negation (this file's addition)

Canonical IDs (red, push, twice, neg, ...) never reach a model; render.py maps them to words.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Iterable

SEMANTICS_VERSION = "refgame3-semantics-v1"

COLOURS = ("red", "blue", "green", "yellow")
SHAPES = ("circle", "square", "triangle", "star")
RELATIONS = ("push", "pull", "follow")
MODIFIERS = ("none", "twice", "long")  # "none" is the unmarked value
POLARITIES = ("pos", "neg")  # "pos" is the unmarked value
OBJECTS = tuple((c, s) for c in COLOURS for s in SHAPES)
LEVELS = (0, 1, 2, 3)
MAX_EVENTS = 3
MAX_STEP_SIZE = 2

Obj = tuple[str, str]


@dataclass(frozen=True, order=True)
class Event:
    actor: Obj
    relation: str
    patient: Obj
    modifier: str = "none"
    polarity: str = "pos"

    def key(self) -> tuple:
        """refgame2's 4-tuple for a positive event (backward compatible); a negated event adds "neg"."""
        base = (self.actor, self.relation, self.patient, self.modifier)
        return base if self.polarity == "pos" else base + ("neg",)

    def core(self) -> tuple:
        return (self.actor, self.relation, self.patient)

    def reversed(self) -> "Event":
        return Event(self.patient, self.relation, self.actor, self.modifier, self.polarity)

    def with_(self, **kw) -> "Event":
        d = {"actor": self.actor, "relation": self.relation, "patient": self.patient,
             "modifier": self.modifier, "polarity": self.polarity} | kw
        return Event(**d)

    def to_json(self) -> dict:
        d = {"actor": list(self.actor), "relation": self.relation, "patient": list(self.patient),
             "modifier": self.modifier}
        if self.polarity != "pos":
            d["polarity"] = self.polarity
        return d

    @staticmethod
    def from_json(d: dict) -> "Event":
        return Event(tuple(d["actor"]), d["relation"], tuple(d["patient"]), d.get("modifier", "none"),
                     d.get("polarity", "pos"))


Step = tuple[Event, ...]


@dataclass(frozen=True)
class Scene:
    """A canonical scene: build it with make_scene() so that steps are canonicalised."""

    steps: tuple[Step, ...]

    @property
    def events(self) -> list[Event]:
        return [e for step in self.steps for e in step]

    def objects(self) -> list[Obj]:
        seen: list[Obj] = []
        for e in self.events:
            for o in (e.actor, e.patient):
                if o not in seen:
                    seen.append(o)
        return seen

    def key(self) -> str:
        """Canonical string: equal keys <=> equal meanings. Identical to refgame2 for levels 0-2."""
        return json.dumps([[list(e.key()) for e in step] for step in self.steps], separators=(",", ":"))

    def id(self) -> str:
        return "S" + hashlib.sha256(self.key().encode()).hexdigest()[:10]

    def to_json(self) -> dict:
        return {"steps": [[e.to_json() for e in step] for step in self.steps]}

    @staticmethod
    def from_json(d: dict) -> "Scene":
        return make_scene([[Event.from_json(e) for e in step] for step in d["steps"]])

    def level(self) -> int:
        """The lowest level whose form this scene has."""
        if any(e.polarity == "neg" for e in self.events):
            return 3
        n = len(self.events)
        has_mod = any(e.modifier != "none" for e in self.events)
        has_sim = any(len(s) > 1 for s in self.steps)
        if n == 1 and not has_mod:
            return 0
        if n == 2 and not has_mod and not has_sim:
            return 1
        return 2

    # ------------------------------------------------------------ structure (for template splits)
    def step_sizes(self) -> tuple[int, ...]:
        return tuple(len(s) for s in self.steps)

    def n_modified(self) -> int:
        return sum(e.modifier != "none" for e in self.events)

    def n_negated(self) -> int:
        return sum(e.polarity == "neg" for e in self.events)

    def negation_in_simultaneous_step(self) -> bool:
        return any(len(s) > 1 and any(e.polarity == "neg" for e in s) for s in self.steps)

    def template(self) -> str:
        """Structural template: everything except which colours, shapes and relations fill the slots.
        Objects are numbered by first appearance; events keep canonical order."""
        ids: dict = {}
        for o in self.objects():
            ids[o] = len(ids)
        steps = []
        for step in self.steps:
            steps.append([[ids[e.actor], ids[e.patient], e.modifier, e.polarity] for e in step])
        return json.dumps(steps, separators=(",", ":"))


def make_scene(steps: Iterable[Iterable[Event]]) -> Scene:
    """Canonicalise: events inside a step are sorted; step order is kept."""
    return Scene(tuple(tuple(sorted(step)) for step in steps))


class InvalidScene(ValueError):
    pass


def validate(scene: Scene, max_level: int = 3) -> None:
    """Raise InvalidScene if the scene breaks a rule of the meaning space up to ``max_level``."""
    if not scene.steps:
        raise InvalidScene("no steps")
    events = scene.events
    if len(events) > MAX_EVENTS:
        raise InvalidScene("too many events")
    for step in scene.steps:
        if not 1 <= len(step) <= MAX_STEP_SIZE:
            raise InvalidScene("step size")
    for e in events:
        if e.actor not in OBJECTS or e.patient not in OBJECTS:
            raise InvalidScene("unknown object")
        if e.relation not in RELATIONS or e.modifier not in MODIFIERS or e.polarity not in POLARITIES:
            raise InvalidScene("unknown relation, modifier or polarity")
        if e.actor == e.patient:
            raise InvalidScene("object acts on itself")
        if e.polarity == "neg" and e.modifier != "none":
            raise InvalidScene("negated event with a modifier")
    cores = [e.core() for e in events]
    if len(set(cores)) != len(cores):
        raise InvalidScene("duplicate event")
    negs = sum(e.polarity == "neg" for e in events)
    if negs:
        if max_level < 3:
            raise InvalidScene("negation before level 3")
        if negs == len(events):
            raise InvalidScene("no positive event")
        if len(events) < 2:
            raise InvalidScene("negation needs at least two events")
    if scene.level() > max_level:
        raise InvalidScene(f"level {scene.level()} > {max_level}")
    if max_level < 2 and (any(e.modifier != "none" for e in events) or any(len(s) > 1 for s in scene.steps)):
        raise InvalidScene("modifier or simultaneity before G2")
    if max_level == 0 and len(events) > 1:
        raise InvalidScene("more than one event at G0")


def is_valid(scene: Scene, max_level: int = 3) -> bool:
    try:
        validate(scene, max_level)
    except InvalidScene:
        return False
    return True
