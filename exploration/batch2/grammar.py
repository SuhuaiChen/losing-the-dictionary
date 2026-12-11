"""Deterministic readers of the two frozen community codes (EXPLORATION_BATCH_2.md 3.1).

C1 (2C B s201), as documented in its current packet C1_p2 and its coach's language state:
  event block = actor, action, target; object = colour letter + shape letter (R B G Y; C S T X);
  action letter P/L/F written once (once), twice (twice) or three times (for a long time);
  later blocks may reuse an event-1 object by digit (1 = event-1 actor, 2 = event-1 target);
  blocks in time order with no separator; '&' between two blocks = at the same time;
  legacy: a shape letter without its colour = the event-1 object of that shape if unique.
The reader returns every legal scene consistent with a message. A shape-only reference with two
event-1 objects of that shape has two readings (reference ambiguity); with none it has no reading.

C2 (2C B s203), full-form subset only (no compression rules): object = colour + shape letter
(R B G Y; C S Q T); action > < ~; manner suffix none / 2 / L; blocks concatenated = then; '+' = same
time. Colour, shape, action and manner symbols are disjoint, so a full-form message has one parse.
"""

from __future__ import annotations

import itertools

import b2env  # noqa: F401  (xenv first)
import frozen as F

Scene, Event, make_scene, is_valid = F.Scene, F.Event, F.make_scene, F.is_valid
MOD_BY_COUNT = {1: "none", 2: "twice", 3: "long"}
COUNT_BY_MOD = {v: k for k, v in MOD_BY_COUNT.items()}

C1 = {"colour": {"R": "red", "B": "blue", "G": "green", "Y": "yellow"},
      "shape": {"C": "circle", "S": "square", "T": "triangle", "X": "star"},
      "action": {"P": "push", "L": "pull", "F": "follow"}}
C2 = {"colour": {"R": "red", "B": "blue", "G": "green", "Y": "yellow"},
      "shape": {"C": "circle", "S": "star", "Q": "square", "T": "triangle"},
      "action": {">": "push", "<": "pull", "~": "follow"}, "manner": {"2": "twice", "L": "long"}}


def inv(d: dict) -> dict:
    return {v: k for k, v in d.items()}


# ------------------------------------------------------------------ C1
def c1_tokens(msg: str):
    toks, i = [], 0
    col, shp, act = C1["colour"], C1["shape"], C1["action"]
    while i < len(msg):
        c = msg[i]
        if c in col and i + 1 < len(msg) and msg[i + 1] in shp:
            toks.append(("obj", (col[c], shp[msg[i + 1]])))
            i += 2
        elif c in shp:
            toks.append(("shape", shp[c]))
            i += 1
        elif c in "12":
            toks.append(("ref", int(c)))
            i += 1
        elif c in act:
            j = i
            while j < len(msg) and msg[j] == c:
                j += 1
            if j - i > 3:
                return None
            toks.append(("act", (act[c], MOD_BY_COUNT[j - i])))
            i = j
        elif c == "&":
            toks.append(("sim", None))
            i += 1
        else:
            return None
    return toks


def c1_read(msg: str) -> list[Scene]:
    """Every legal scene (levels 0-2) consistent with msg under C1's documented code."""
    toks = c1_tokens(msg)
    if not toks:
        return []
    blocks, sims, cur = [], [], []
    for t in toks:
        if t[0] == "sim":
            if cur or not blocks:
                return []
            sims.append(len(blocks))  # block index (0-based) that is simultaneous with the previous one
        else:
            cur.append(t)
            if len(cur) == 3:
                blocks.append(cur)
                cur = []
    if cur or not blocks or len(blocks) > 3 or len(sims) > 1:
        return []
    if any(b[1][0] != "act" or b[0][0] == "act" or b[2][0] == "act" for b in blocks):
        return []
    b0 = blocks[0]
    if b0[0][0] != "obj" or b0[2][0] != "obj":
        return []
    ev1 = (b0[0][1], b0[2][1])

    def options(tok):
        kind, v = tok
        if kind == "obj":
            return [v]
        if kind == "ref":
            return [ev1[v - 1]]
        return [o for o in dict.fromkeys(ev1) if o[1] == v]  # shape-only: event-1 objects of that shape

    slot_opts = []
    for k, b in enumerate(blocks):
        a = options(b[0]) if k else [b[0][1]]
        p = options(b[2]) if k else [b[2][1]]
        slot_opts.append((a, p, b[1][1]))
    out = {}
    for combo in itertools.product(*[list(itertools.product(a, p)) for a, p, _ in slot_opts]):
        events = [Event(ap[0], so[2][0], ap[1], so[2][1]) for ap, so in zip(combo, slot_opts)]
        steps = []
        for k, e in enumerate(events):
            if k in sims:
                steps[-1].append(e)
            else:
                steps.append([e])
        s = make_scene(steps)
        if is_valid(s, 2):
            out[s.key()] = s
    return list(out.values())


def c1_obj(o) -> str:
    return inv(C1["colour"])[o[0]] + inv(C1["shape"])[o[1]]


def c1_act(rel: str, mod: str) -> str:
    return inv(C1["action"])[rel] * COUNT_BY_MOD[mod]


# ------------------------------------------------------------------ C2 (full form)
def c2_encode(scene: Scene) -> str:
    ic, is_, ia, im = inv(C2["colour"]), inv(C2["shape"]), inv(C2["action"]), inv(C2["manner"])
    parts = []
    for step in scene.steps:
        blocks = [ic[e.actor[0]] + is_[e.actor[1]] + ia[e.relation] + ic[e.patient[0]] + is_[e.patient[1]]
                  + (im[e.modifier] if e.modifier != "none" else "") for e in step]
        parts.append("+".join(blocks))
    return "".join(parts)


def c2_read(msg: str) -> list[Scene]:
    col, shp, act, man = C2["colour"], C2["shape"], C2["action"], C2["manner"]
    i, steps, cur_step, pending_sim = 0, [], None, False
    while i < len(msg):
        if msg[i] == "+":
            if cur_step is None or pending_sim:
                return []
            pending_sim, i = True, i + 1
            continue
        if i + 5 > len(msg):
            return []
        a, r, p = msg[i:i + 2], msg[i + 2], msg[i + 3:i + 5]
        if a[0] not in col or a[1] not in shp or r not in act or p[0] not in col or p[1] not in shp:
            return []
        i += 5
        mod = "none"
        if i < len(msg) and msg[i] in man:
            mod, i = man[msg[i]], i + 1
        e = Event((col[a[0]], shp[a[1]]), act[r], (col[p[0]], shp[p[1]]), mod)
        if pending_sim:
            cur_step.append(e)
            pending_sim = False
        else:
            cur_step = [e]
            steps.append(cur_step)
    if pending_sim or not steps:
        return []
    s = make_scene(steps)
    return [s] if is_valid(s, 2) else []
