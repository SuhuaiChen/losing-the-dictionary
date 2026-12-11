"""Deterministic scene generation, minimal contrasts and disjoint partitions (phase_3.md 4.2).

build_block() is refgame2's builder, unchanged in behaviour: with a Phase 2 schedule and sizes it
reproduces Phase 2's datasets key for key (tests/test_refgame3_regression.py). random_scene() and
contrast() draw exactly the same random streams as refgame2 for levels 0-2.

Phase 3 additions (below the Phase 2 code): level-3 scenes (negation), level-3 contrasts
(negation_scope, polarity), structural filters, and build_block3(), whose curriculum reserves
structural templates and combinations for held-out strata.

---- refgame2 docstring, still true of build_block():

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

DATASET_VERSION = "refgame3-datasets-v1"  # build_block(): identical scenes to refgame2-datasets-v1

# contrast kinds that apply at each level (minimal pairs: exactly one semantic change)
CONTRASTS = {
    0: ("actor_colour", "actor_shape", "patient_colour", "patient_shape", "relation", "role_reversal"),
    1: ("step_order", "role_reversal_one", "relation_one", "shared_participant", "attribute_one"),
    2: ("modifier_value", "modifier_scope", "simultaneity", "step_order", "role_reversal_one"),
    3: ("negation_scope", "polarity", "modifier_scope", "step_order", "role_reversal_one", "simultaneity"),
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
        elif level == 3:
            scene = _level3(rng)
        else:
            raise ValueError(f"level {level} not implemented")
        if is_valid(scene, level) and scene.level() == level:
            return scene
    raise RuntimeError(f"could not sample level {level}")


def _level3(rng: random.Random) -> Scene:
    """Two or three events; one (or, with three events, sometimes two) negated; positive events may
    carry modifiers; one simultaneous pair with probability 0.35, as at level 2."""
    n = rng.choice((2, 3))
    events, used = [], []
    for _ in range(n):
        e = _event(rng, used, 0.6)
        events.append(e)
        used += [e.actor, e.patient]
    k = 2 if (n == 3 and rng.random() < 0.3) else 1
    neg = set(rng.sample(range(n), k))
    events = [e.with_(polarity="neg") if i in neg else e.with_(modifier=rng.choice(MODIFIERS))
              for i, e in enumerate(events)]
    if rng.random() < 0.35:
        i = rng.randrange(n - 1)
        steps = [[e] for e in events[:i]] + [[events[i], events[i + 1]]] + [[e] for e in events[i + 2:]]
    else:
        steps = [[e] for e in events]
    return make_scene(steps)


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
                e = e.with_(actor=new if e.actor == old else e.actor, patient=new if e.patient == old else e.patient)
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
                ne = e.with_(actor=alt) if role == "actor" else e.with_(patient=alt)
                candidates.append(_replace_event(scene, 0, ne))
    elif kind == "relation":
        e = events[0]
        candidates = [_replace_event(scene, 0, e.with_(relation=r)) for r in RELATIONS if r != e.relation]
    elif kind == "role_reversal":
        candidates = [_replace_event(scene, 0, events[0].reversed())]
    elif kind == "role_reversal_one":
        candidates = [_replace_event(scene, i, e.reversed()) for i, e in enumerate(events)]
    elif kind == "relation_one":
        candidates = [_replace_event(scene, i, e.with_(relation=r))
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
        candidates = [_replace_event(scene, i, e.with_(modifier=m))
                      for i, e in enumerate(events) if e.modifier != "none" for m in MODIFIERS if m != e.modifier]
    elif kind == "modifier_scope":
        # the same modifier on a different event (exactly one event carries it before and after)
        marked = [i for i, e in enumerate(events) if e.modifier != "none"]
        if len(marked) == 1:
            i = marked[0]
            m = events[i].modifier
            for j, e in enumerate(events):
                if j != i:
                    s = _replace_event(scene, i, events[i].with_(modifier="none"))
                    s = _replace_event(s, j, e.with_(modifier=m))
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
    elif kind == "modifier_move":
        # Phase 3: one modifier moves from a marked event to an unmarked positive event (any count)
        for i, e in enumerate(events):
            if e.modifier != "none":
                for j, f in enumerate(events):
                    if j != i and f.modifier == "none" and f.polarity == "pos":
                        s = _replace_event(scene, i, e.with_(modifier="none"))
                        candidates.append(_replace_event(s, j, f.with_(modifier=e.modifier)))
    elif kind == "negation_scope":
        # the negation moves from one event to another (the number of negated events is kept)
        for i, e in enumerate(events):
            if e.polarity == "neg":
                for j, f in enumerate(events):
                    if f.polarity == "pos" and f.modifier == "none":
                        s = _replace_event(scene, i, e.with_(polarity="pos"))
                        candidates.append(_replace_event(s, j, f.with_(polarity="neg")))
    elif kind == "polarity":
        # one event's polarity flips (a positive event must be unmodified to become negated)
        for i, e in enumerate(events):
            if e.polarity == "neg":
                candidates.append(_replace_event(scene, i, e.with_(polarity="pos")))
            elif e.modifier == "none":
                candidates.append(_replace_event(scene, i, e.with_(polarity="neg")))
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


# ================================================================ Phase 3 curriculum (phase_3.md 4.1-4.2)

def tail_sim(s: Scene) -> bool:
    """A simultaneous pair in the last of several steps, e.g. "X; then Y and Z at the same time"."""
    return len(s.steps) >= 2 and len(s.steps[-1]) == 2


FILTERS = {
    "any": lambda s: True,
    "mods1": lambda s: s.n_modified() == 1,  # exactly one modified event
    "mods2plus": lambda s: s.n_modified() >= 2,  # two or three modified events
    "no_tail_sim": lambda s: not tail_sim(s),
    "tail_sim": tail_sim,  # reserved structural template: never in any practice partition
    "neg_in_sim": lambda s: s.negation_in_simultaneous_step(),  # reserved combination
    "neg_not_in_sim": lambda s: not s.negation_in_simultaneous_step(),
}
# Applied to every partition that agents learn from or are selected on (cold start, adaptation,
# improver_dev, selection_dev) and to retention audits, at every generation: the reserved
# template and combination appear only in their own held-out audit strata.
RESERVED_EXCLUSION = ("no_tail_sim", "neg_not_in_sim")


def stratum_filters(filters) -> tuple[str, ...]:
    """A stratum excludes every reserved feature it does not ask for."""
    f = tuple(filters)
    if "tail_sim" not in f:
        f += ("no_tail_sim",)
    if "neg_in_sim" not in f:
        f += ("neg_not_in_sim",)
    return f


def passes(scene: Scene, filters) -> bool:
    return all(FILTERS[f](scene) for f in filters)


@dataclass
class GenSpec:
    """One generation of the Phase 3 curriculum. ``practice`` filters apply (with RESERVED_EXCLUSION)
    to cold start, adaptation, improver_dev and selection_dev; ``strata`` are the novel-audit strata
    as name -> (level, filters, n)."""
    level: int
    practice: tuple[str, ...]
    strata: dict


@dataclass
class Sizes3:
    cold_start: int = 4
    adaptation_pairs: int = 6
    adaptation_retention: int = 2
    improver_dev: int = 4  # the improver's test_packet scenes for the community (never selection or audit)
    selection_current: int = 4
    selection_retention: int = 2
    audit_retention: int = 4
    audit_common: int = 3


# Proposed curriculum (phase_3.md 4.1 table): G3 holds level 2 with novel configurations (two or
# three modified events); G4 adds negation. Held-out strata: unseen instances (familiar template
# group), an unseen combination (a negated event inside a simultaneous pair) and an unseen
# structural template (a simultaneous pair in the last step).
CURRICULUM_P3 = (
    GenSpec(0, (), {"novel_instance": (0, (), 8)}),
    GenSpec(1, (), {"novel_instance": (1, (), 8)}),
    GenSpec(2, ("mods1",), {"novel_instance": (2, ("mods1",), 8)}),
    GenSpec(2, ("mods2plus",), {"novel_instance": (2, ("mods2plus",), 6), "novel_template": (2, ("tail_sim",), 4)}),
    GenSpec(3, (), {"novel_instance": (3, (), 4), "novel_combination": (3, ("neg_in_sim", "no_tail_sim"), 4),
                    "novel_template": (3, ("tail_sim", "neg_not_in_sim"), 4)}),
)


def _draw_f(level: int, n: int, rng: random.Random, reg: Registry, filters) -> list[Scene]:
    out: list[Scene] = []
    for _ in range(n * 2000):
        if len(out) == n:
            break
        s = random_scene(level, rng)
        if passes(s, filters) and reg.take(s):
            out.append(s)
    if len(out) < n:
        raise RuntimeError(f"could not draw {n} unseen level-{level} scenes with {filters}")
    return out


# Phase 3 contrast kinds: level 2 uses modifier_move (any number of marked events) in place of
# refgame2's modifier_scope (exactly one marked event), so that it also applies under "mods2plus".
CONTRASTS3 = {0: CONTRASTS[0], 1: CONTRASTS[1],
              2: ("modifier_value", "modifier_move", "simultaneity", "step_order", "role_reversal_one"),
              3: ("negation_scope", "polarity", "modifier_move", "step_order", "role_reversal_one", "simultaneity")}


def _minimal_pairs_f(level: int, n_pairs: int, rng: random.Random, reg: Registry, filters) -> list[tuple[Scene, Scene, str]]:
    """Minimal pairs cycling through the level's contrast kinds; a kind that cannot be built under
    the filters (400 failed draws in a row) is dropped for this partition, never silently replaced."""
    kinds = list(CONTRASTS3[level])
    pairs, fails = [], 0
    while len(pairs) < n_pairs:
        if not kinds:
            raise RuntimeError("could not build minimal pairs")
        kind = kinds[len(pairs) % len(kinds)]
        if fails > 400:
            kinds.remove(kind)
            fails = 0
            continue
        base = random_scene(level, rng)
        if base.key() in reg.keys or not passes(base, filters):
            fails += 1
            continue
        partner = contrast(base, kind, rng)
        if partner is None or partner.key() in reg.keys or not passes(partner, filters):
            fails += 1
            continue
        fails = 0
        reg.take(base)
        reg.take(partner)
        pairs.append((base, partner, kind))
    return pairs


def build_block3(block_seed: int, curriculum=CURRICULUM_P3, sizes: Sizes3 | None = None) -> dict:
    """All partitions of one Phase 3 seed block; a pure function of (block_seed, curriculum, sizes)."""
    sizes = sizes or Sizes3()
    reg = Registry()
    common = [_item(s, "audit_common") for s in _draw(0, sizes.audit_common, _rng(block_seed, "p3", "audit_common"), reg)]
    gens = []
    for g, spec in enumerate(curriculum):
        level = spec.level
        pf = tuple(spec.practice) + RESERVED_EXCLUSION
        earlier = list(range(level)) if level > 0 else []
        r = lambda name: _rng(block_seed, "p3", g, name)  # noqa: E731
        part: dict[str, list[dict]] = {}
        part["cold_start"] = [_item(s, "cold_start") for s in _draw_f(level, sizes.cold_start, r("cold"), reg, pf)]
        rng = r("adaptation")
        items = []
        for k, (a, b, kind) in enumerate(_minimal_pairs_f(level, sizes.adaptation_pairs, rng, reg, pf)):
            items += [_item(a, "adaptation", pair=f"p{k}", contrast=kind), _item(b, "adaptation", pair=f"p{k}", contrast=kind)]
        if earlier:
            rr = r("adaptation_retention")
            for i in range(sizes.adaptation_retention):
                lv = earlier[-1 - (i % len(earlier))]  # most recent earlier levels first
                items += [_item(s, "adaptation", retention=True) for s in _draw_f(lv, 1, rr, reg, RESERVED_EXCLUSION)]
        part["adaptation"] = _spread(items, rng)
        part["improver_dev"] = [_item(s, "improver_dev") for s in _draw_f(level, sizes.improver_dev, r("improver_dev"), reg, pf)]
        rs = r("selection")
        sel = [_item(s, "selection_dev") for s in _draw_f(level, sizes.selection_current, rs, reg, pf)]
        for i in range(sizes.selection_retention if earlier else 0):
            lv = earlier[-1 - (i % len(earlier))]
            sel += [_item(s, "selection_dev", retention=True) for s in _draw_f(lv, 1, rs, reg, RESERVED_EXCLUSION)]
        part["selection_dev"] = sel
        ra = r("audit_retention")
        part["audit_retention"] = ([_item(s, "audit_retention") for i in range(sizes.audit_retention)
                                    for s in _draw_f(earlier[i % len(earlier)], 1, ra, reg, RESERVED_EXCLUSION)] if earlier else [])
        novel = []
        for name, (lv, filters, n) in spec.strata.items():
            novel += [_item(s, "audit_novel", stratum=name)
                      for s in _draw_f(lv, n, r(f"audit_novel/{name}"), reg, stratum_filters(filters))]
        part["audit_novel"] = novel
        part["audit_common"] = common
        gens.append({"generation": g, "level": level, "practice_filters": list(pf),
                     "strata": {k: [v[0], list(v[1]), v[2]] for k, v in spec.strata.items()}, "partitions": part})
    block = {"block_seed": block_seed, "schedule": [s.level for s in curriculum], "sizes": sizes.__dict__,
             "semantics_version": SEMANTICS_VERSION, "dataset_version": DATASET_VERSION, "generations": gens}
    block["hashes"] = partition_hashes(block)
    return block


def build_pool(namespace: str, seed: int, level: int, n: int, exclude: set[str], filters=()) -> list[dict]:
    """A scene pool in its own seed namespace (meta-challenge banks, calibration, probes), disjoint from ``exclude``."""
    reg = Registry(set(exclude))
    return [_item(s, namespace) for s in _draw_f(level, n, _rng(namespace, seed, level, tuple(filters)), reg, filters)]
