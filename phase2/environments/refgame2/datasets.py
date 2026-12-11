"""Deterministic scene generation, minimal contrasts and disjoint partitions (phase_2.md 4.2-4.4).

Everything is a pure function of the seeds passed in. Each partition draws from its own
random stream, named by (block seed, generation, partition), and a single registry of
canonical keys per block keeps every partition disjoint. Two scenes that differ only in the
order of simultaneous events have the same canonical key, so they count as the same scene.

Partitions per generation g (curriculum level L = schedule[g]):
  cold_start       tiny development set at L, played before feedback (usable in adaptation)
  adaptation       minimal pairs at L plus a few retention items, with feedback
  selection_dev    common scenes used to compare candidate successor states
  audit_retention  unseen scenes of levels < L (empty at G0)
  audit_novel      unseen scenes at L
  audit_common     one frozen G0 probe per block, identical at every generation
Transfer sets live in their own seed namespace (build_transfer) and are checked disjoint
from the blocks they are compared with.
"""

from __future__ import annotations

import hashlib
import json
import random
from dataclasses import dataclass, field

from .semantics import (MODIFIERS, OBJECTS, RELATIONS, SEMANTICS_VERSION, Event, Scene, is_valid,
                        make_scene)

DATASET_VERSION = "refgame2-datasets-v1"

# contrast kinds that apply at each level (minimal pairs: exactly one semantic change)
CONTRASTS = {
    0: ("actor_colour", "actor_shape", "patient_colour", "patient_shape", "relation", "role_reversal"),
    1: ("step_order", "role_reversal_one", "relation_one", "shared_participant", "attribute_one"),
    2: ("modifier_value", "modifier_scope", "simultaneity", "step_order", "role_reversal_one"),
}


def _rng(*parts) -> random.Random:
    return random.Random(hashlib.sha256(repr(parts).encode()).hexdigest())


# ---------------------------------------------------------------- random scenes per level

def _event(rng: random.Random, used: list, share_p: float, modifier: str = "none") -> Event:
    """A random event; with probability share_p it reuses one object already in the scene."""
    for _ in range(100):
        if used and rng.random() < share_p:
            shared = rng.choice(used)
            other = rng.choice([o for o in OBJECTS if o != shared])
            actor, patient = (shared, other) if rng.random() < 0.5 else (other, shared)
        else:
            actor, patient = rng.sample(OBJECTS, 2)
        return Event(actor, rng.choice(RELATIONS), patient, modifier)
    raise RuntimeError("unreachable")


def random_scene(level: int, rng: random.Random) -> Scene:
    for _ in range(1000):
        if level == 0:
            scene = make_scene([[_event(rng, [], 0.0)]])
        elif level == 1:
            e1 = _event(rng, [], 0.0)
            e2 = _event(rng, [e1.actor, e1.patient], 0.6)
            scene = make_scene([[e1], [e2]])
        elif level == 2:
            n = rng.choice((2, 3))
            events, used = [], []
            for _ in range(n):
                e = _event(rng, used, 0.6)
                events.append(e)
                used += [e.actor, e.patient]
            mods = [rng.choice(MODIFIERS) for _ in events]
            if all(m == "none" for m in mods):
                mods[rng.randrange(n)] = rng.choice(("twice", "long"))
            events = [Event(e.actor, e.relation, e.patient, m) for e, m in zip(events, mods)]
            if rng.random() < 0.35:  # one simultaneous pair
                i = rng.randrange(n - 1)
                steps = [[e] for e in events[:i]] + [[events[i], events[i + 1]]] + [[e] for e in events[i + 2:]]
            else:
                steps = [[e] for e in events]
            scene = make_scene(steps)
        else:
            raise ValueError(f"level {level} not implemented")
        if is_valid(scene, level) and scene.level() == level:
            return scene
    raise RuntimeError(f"could not sample level {level}")


# ---------------------------------------------------------------- minimal contrasts

def _replace_event(scene: Scene, idx: int, new: Event) -> Scene:
    events = scene.events
    steps, k = [], 0
    for step in scene.steps:
        row = []
        for e in step:
            row.append(new if k == idx else e)
            k += 1
        steps.append(row)
    return make_scene(steps)


def _rename_object(scene: Scene, old, new, only_event: int | None = None) -> Scene:
    steps, k = [], 0
    for step in scene.steps:
        row = []
        for e in step:
            if only_event is None or k == only_event:
                e = Event(new if e.actor == old else e.actor, e.relation, new if e.patient == old else e.patient, e.modifier)
            row.append(e)
            k += 1
        steps.append(row)
    return make_scene(steps)


def contrast(scene: Scene, kind: str, rng: random.Random) -> Scene | None:
    """A partner differing from ``scene`` by one change of type ``kind``, at the same level; None if impossible."""
    level = scene.level()
    events = scene.events
    candidates: list[Scene] = []
    if kind in ("actor_colour", "actor_shape", "patient_colour", "patient_shape"):
        role, attr = kind.split("_")
        e = events[0]
        obj = e.actor if role == "actor" else e.patient
        for alt in OBJECTS:
            if (attr == "colour" and alt[1] == obj[1] and alt != obj) or (attr == "shape" and alt[0] == obj[0] and alt != obj):
                ne = Event(alt, e.relation, e.patient, e.modifier) if role == "actor" else Event(e.actor, e.relation, alt, e.modifier)
                candidates.append(_replace_event(scene, 0, ne))
    elif kind == "relation":
        e = events[0]
        candidates = [_replace_event(scene, 0, Event(e.actor, r, e.patient, e.modifier)) for r in RELATIONS if r != e.relation]
    elif kind == "role_reversal":
        candidates = [_replace_event(scene, 0, events[0].reversed())]
    elif kind == "role_reversal_one":
        candidates = [_replace_event(scene, i, e.reversed()) for i, e in enumerate(events)]
    elif kind == "relation_one":
        candidates = [_replace_event(scene, i, Event(e.actor, r, e.patient, e.modifier))
                      for i, e in enumerate(events) for r in RELATIONS if r != e.relation]
    elif kind == "step_order":
        steps = list(scene.steps)
        for i in range(len(steps) - 1):
            swapped = steps[:i] + [steps[i + 1], steps[i]] + steps[i + 2:]
            candidates.append(make_scene(swapped))
    elif kind == "shared_participant":
        # change one occurrence of an object that occurs in two events (breaks or moves the sharing)
        objs = scene.objects()
        for i, e in enumerate(events):
            for old in (e.actor, e.patient):
                if sum(old in (x.actor, x.patient) for x in events) > 1:
                    for alt in OBJECTS:
                        if alt not in objs:
                            candidates.append(_rename_object(scene, old, alt, only_event=i))
    elif kind == "attribute_one":
        for i, e in enumerate(events):
            for old in (e.actor, e.patient):
                for alt in OBJECTS:
                    if alt != old and (alt[0] == old[0] or alt[1] == old[1]):
                        candidates.append(_rename_object(scene, old, alt))
    elif kind == "modifier_value":
        candidates = [_replace_event(scene, i, Event(e.actor, e.relation, e.patient, m))
                      for i, e in enumerate(events) if e.modifier != "none" for m in MODIFIERS if m != e.modifier]
    elif kind == "modifier_scope":
        # the same modifier on a different event (exactly one event carries it before and after)
        marked = [i for i, e in enumerate(events) if e.modifier != "none"]
        if len(marked) == 1:
            i = marked[0]
            m = events[i].modifier
            for j, e in enumerate(events):
                if j != i:
                    s = _replace_event(scene, i, Event(events[i].actor, events[i].relation, events[i].patient, "none"))
                    s = _replace_event(s, j, Event(e.actor, e.relation, e.patient, m))
                    candidates.append(s)
    elif kind == "simultaneity":
        steps = list(scene.steps)
        for i, step in enumerate(steps):
            if len(step) == 2:  # split a simultaneous pair into a sequence
                candidates.append(make_scene(steps[:i] + [[step[0]], [step[1]]] + steps[i + 1:]))
                candidates.append(make_scene(steps[:i] + [[step[1]], [step[0]]] + steps[i + 1:]))
        if all(len(s) == 1 for s in steps):  # merge two adjacent steps
            for i in range(len(steps) - 1):
                candidates.append(make_scene(steps[:i] + [list(steps[i]) + list(steps[i + 1])] + steps[i + 2:]))
    else:
        raise ValueError(kind)
    candidates = [c for c in candidates if c.key() != scene.key() and is_valid(c, level) and c.level() == level]
    if not candidates:
        return None
    rng.shuffle(candidates)
    return candidates[0]


# ---------------------------------------------------------------- partitions

@dataclass
class Registry:
    """Canonical keys already used in a block: every partition is disjoint from every other."""

    keys: set[str] = field(default_factory=set)

    def take(self, scene: Scene) -> bool:
        if scene.key() in self.keys:
            return False
        self.keys.add(scene.key())
        return True


def _draw(level: int, n: int, rng: random.Random, reg: Registry) -> list[Scene]:
    out: list[Scene] = []
    for _ in range(n * 200):
        if len(out) == n:
            break
        s = random_scene(level, rng)
        if reg.take(s):
            out.append(s)
    if len(out) < n:
        raise RuntimeError(f"could not draw {n} unseen level-{level} scenes")
    return out


def _minimal_pairs(level: int, n_pairs: int, rng: random.Random, reg: Registry) -> list[tuple[Scene, Scene, str]]:
    kinds = CONTRASTS[level]
    pairs = []
    attempts = 0
    while len(pairs) < n_pairs:
        attempts += 1
        if attempts > n_pairs * 500:
            raise RuntimeError("could not build minimal pairs")
        kind = kinds[len(pairs) % len(kinds)]
        base = random_scene(level, rng)
        if base.key() in reg.keys:
            continue
        partner = contrast(base, kind, rng)
        if partner is None or partner.key() in reg.keys:
            continue
        reg.take(base)
        reg.take(partner)
        pairs.append((base, partner, kind))
    return pairs


def _spread(items: list[dict], rng: random.Random) -> list[dict]:
    """Shuffle so that the two members of a minimal pair are never adjacent."""
    for _ in range(2000):
        order = items[:]
        rng.shuffle(order)
        if all(not (a.get("pair") and a.get("pair") == b.get("pair")) for a, b in zip(order, order[1:])):
            return order
    return items


@dataclass
class Sizes:
    cold_start: int = 2
    adaptation_pairs: int = 4  # current-level minimal pairs
    adaptation_retention: int = 2  # earlier-level items mixed into adaptation (none at G0)
    selection_current: int = 4
    selection_retention: int = 2
    audit_retention: int = 3
    audit_novel: int = 4
    audit_common: int = 3


def _item(scene: Scene, partition: str, **meta) -> dict:
    return {"scene_id": scene.id(), "level": scene.level(), "partition": partition, "scene": scene.to_json(), **meta}


def build_block(block_seed: int, schedule: list[int], sizes: Sizes | None = None) -> dict:
    """All partitions for one matched seed block. ``schedule[g]`` is generation g's level."""
    sizes = sizes or Sizes()
    reg = Registry()
    common_rng = _rng(block_seed, "audit_common")
    audit_common = [_item(s, "audit_common") for s in _draw(0, sizes.audit_common, common_rng, reg)]
    gens = []
    for g, level in enumerate(schedule):
        earlier = list(range(level)) if level > 0 else []
        r = lambda name: _rng(block_seed, g, name)  # noqa: E731
        part: dict[str, list[dict]] = {}
        part["cold_start"] = [_item(s, "cold_start") for s in _draw(level, sizes.cold_start, r("cold"), reg)]
        rng = r("adaptation")
        items = []
        for k, (a, b, kind) in enumerate(_minimal_pairs(level, sizes.adaptation_pairs, rng, reg)):
            items += [_item(a, "adaptation", pair=f"p{k}", contrast=kind), _item(b, "adaptation", pair=f"p{k}", contrast=kind)]
        if earlier:
            rr = r("adaptation_retention")
            for i in range(sizes.adaptation_retention):
                items += [_item(s, "adaptation", retention=True) for s in _draw(earlier[i % len(earlier)], 1, rr, reg)]
        part["adaptation"] = _spread(items, rng)
        rs = r("selection")
        sel = [_item(s, "selection_dev") for s in _draw(level, sizes.selection_current, rs, reg)]
        if earlier:
            for i in range(sizes.selection_retention):
                sel += [_item(s, "selection_dev", retention=True) for s in _draw(earlier[i % len(earlier)], 1, rs, reg)]
        part["selection_dev"] = sel
        ra = r("audit_retention")
        part["audit_retention"] = ([_item(s, "audit_retention") for i in range(sizes.audit_retention)
                                    for s in _draw(earlier[i % len(earlier)], 1, ra, reg)] if earlier else [])
        part["audit_novel"] = [_item(s, "audit_novel") for s in _draw(level, sizes.audit_novel, r("audit_novel"), reg)]
        part["audit_common"] = audit_common
        gens.append({"generation": g, "level": level, "partitions": part})
    block = {"block_seed": block_seed, "schedule": schedule, "sizes": sizes.__dict__,
             "semantics_version": SEMANTICS_VERSION, "dataset_version": DATASET_VERSION, "generations": gens}
    block["hashes"] = partition_hashes(block)
    return block


def build_transfer(seed: int, level: int, n: int, exclude: set[str]) -> list[dict]:
    """A transfer set in its own seed namespace, disjoint from ``exclude`` (canonical keys)."""
    reg = Registry(set(exclude))
    return [_item(s, "transfer") for s in _draw(level, n, _rng("transfer", seed, level), reg)]


def block_keys(block: dict) -> set[str]:
    keys = set()
    for gen in block["generations"]:
        for items in gen["partitions"].values():
            keys |= {Scene.from_json(i["scene"]).key() for i in items}
    return keys


def partition_hashes(block: dict) -> dict:
    out = {}
    for gen in block["generations"]:
        for name, items in gen["partitions"].items():
            blob = json.dumps([i["scene"] for i in items], sort_keys=True).encode()
            out[f"g{gen['generation']}/{name}"] = hashlib.sha256(blob).hexdigest()[:16]
    return out
