"""Versioned semantic representation for the Phase 2 referential game (phase_2.md section 4.1).

A scene is an ordered tuple of steps; a step is a set of one or two events that happen at the
same time; an event is (actor, relation, patient, modifier). Objects are (colour, shape) pairs.

- Inside one scene every mention of the same (colour, shape) is the same object, so a
  participant shared between events is simply the same pair occurring twice.
- An object never acts on itself, and the same event never occurs twice in a scene.
  Repetition is expressed by the modifier "twice", not by duplicating the event.
- Events in the same step are unordered. Canonicalisation sorts them, so the two orders of a
  simultaneous pair are the same meaning.
- Steps are ordered: swapping two sequential steps changes the meaning.

Levels (only G0-G2 are implemented; G3 waits for the Gate 2A checks):
  G0  one event, no modifier (the Phase 0.5/1 game)
  G1  two sequential events, no modifiers, often sharing a participant
  G2  two or three events, with modifiers ("twice", "long") and at most one simultaneous pair

Canonical IDs (red, push, twice, ...) never reach a model. They are mapped to localized words
in render.py. SEMANTICS_VERSION is recorded in every dataset and run.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Iterable

SEMANTICS_VERSION = "refgame2-semantics-v1"

COLOURS = ("red", "blue", "green", "yellow")
SHAPES = ("circle", "square", "triangle", "star")
RELATIONS = ("push", "pull", "follow")
MODIFIERS = ("none", "twice", "long")  # "none" is the unmarked value
OBJECTS = tuple((c, s) for c in COLOURS for s in SHAPES)
LEVELS = (0, 1, 2)
MAX_EVENTS = 3
MAX_STEP_SIZE = 2

Obj = tuple[str, str]


@dataclass(frozen=True, order=True)
class Event:
    actor: Obj
    relation: str
    patient: Obj
    modifier: str = "none"

    def key(self) -> tuple:
        return (self.actor, self.relation, self.patient, self.modifier)

    def reversed(self) -> "Event":
        return Event(self.patient, self.relation, self.actor, self.modifier)

    def to_json(self) -> dict:
        return {"actor": list(self.actor), "relation": self.relation, "patient": list(self.patient),
                "modifier": self.modifier}

    @staticmethod
    def from_json(d: dict) -> "Event":
        return Event(tuple(d["actor"]), d["relation"], tuple(d["patient"]), d.get("modifier", "none"))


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
        """Canonical string: equal keys <=> equal meanings."""
        return json.dumps([[list(e.key()) for e in step] for step in self.steps], separators=(",", ":"))

    def id(self) -> str:
        import hashlib  # noqa: PLC0415

        return "S" + hashlib.sha256(self.key().encode()).hexdigest()[:10]

    def to_json(self) -> dict:
        return {"steps": [[e.to_json() for e in step] for step in self.steps]}

    @staticmethod
    def from_json(d: dict) -> "Scene":
        return make_scene([[Event.from_json(e) for e in step] for step in d["steps"]])

    def level(self) -> int:
        """The lowest level whose form this scene has."""
        n = len(self.events)
        has_mod = any(e.modifier != "none" for e in self.events)
        has_sim = any(len(s) > 1 for s in self.steps)
        if n == 1 and not has_mod:
            return 0
        if n == 2 and not has_mod and not has_sim:
            return 1
        return 2


def make_scene(steps: Iterable[Iterable[Event]]) -> Scene:
    """Canonicalise: events inside a step are sorted; step order is kept."""
    return Scene(tuple(tuple(sorted(step)) for step in steps))


class InvalidScene(ValueError):
    pass


def validate(scene: Scene, max_level: int = 2) -> None:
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
        if e.relation not in RELATIONS or e.modifier not in MODIFIERS:
            raise InvalidScene("unknown relation or modifier")
        if e.actor == e.patient:
            raise InvalidScene("object acts on itself")
    # the same action between the same two objects never occurs twice (repetition = modifier)
    cores = [(e.actor, e.relation, e.patient) for e in events]
    if len(set(cores)) != len(cores):
        raise InvalidScene("duplicate event")
    if scene.level() > max_level:
        raise InvalidScene(f"level {scene.level()} > {max_level}")
    if max_level < 2 and (any(e.modifier != "none" for e in events) or any(len(s) > 1 for s in scene.steps)):
        raise InvalidScene("modifier or simultaneity before G2")
    if max_level == 0 and len(events) > 1:
        raise InvalidScene("more than one event at G0")


def is_valid(scene: Scene, max_level: int = 2) -> bool:
    try:
        validate(scene, max_level)
    except InvalidScene:
        return False
    return True
