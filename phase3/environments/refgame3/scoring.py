"""Deterministic scoring against the canonical scene (phase_3.md 4.2; refgame2 scoring extended).

Identical to refgame2 for scenes without negation (checked by the regression tests). Additions:
the components count polarity, and two error labels for level 3: "negation_scope" (the same
number of negated events, on different events) and "polarity" (the number of negated events differs).

exact      the canonical keys are equal (simultaneous events in any order count as equal)
components per-part accuracy after aligning events by canonical position; reported apart from exact
error     one label per failed episode, first match wins:
          budget_violation, invalid_message, invalid_answer, abstained, wrong_event_count,
          step_order, simultaneity, negation_scope, polarity, role_reversal, modifier, relation, attribute
"""

from __future__ import annotations

from .semantics import Event, Scene


def _flat(scene: Scene) -> list[Event]:
    return scene.events


def components(truth: Scene, answer: Scene) -> dict:
    t, a = _flat(truth), _flat(answer)
    out = {"events_total": len(t), "event_count_ok": len(t) == len(a),
           "structure_ok": [len(s) for s in truth.steps] == [len(s) for s in answer.steps]}
    pairs = list(zip(t, a))
    out["events_exact"] = sum(x == y for x, y in pairs)
    out["actors_ok"] = sum(x.actor == y.actor for x, y in pairs)
    out["patients_ok"] = sum(x.patient == y.patient for x, y in pairs)
    out["relations_ok"] = sum(x.relation == y.relation for x, y in pairs)
    out["modifiers_ok"] = sum(x.modifier == y.modifier for x, y in pairs)
    out["polarities_ok"] = sum(x.polarity == y.polarity for x, y in pairs)
    return out


def score(truth: Scene, parsed: dict | None, *, over_budget: bool = False, message_missing: bool = False) -> dict:
    if over_budget:
        return {"exact": False, "error": "budget_violation", "components": None}
    if message_missing:
        return {"exact": False, "error": "invalid_message", "components": None}
    if parsed is None or parsed.get("status") == "invalid":
        return {"exact": False, "error": "invalid_answer", "components": None}
    if parsed["status"] == "unknown":
        return {"exact": False, "error": "abstained", "components": None}
    ans: Scene = parsed["scene"]
    if ans.key() == truth.key():
        return {"exact": True, "error": None, "components": components(truth, ans)}
    comp = components(truth, ans)
    t, a = truth.events, ans.events
    if len(t) != len(a):
        err = "wrong_event_count"
    elif sorted(t) == sorted(a):
        err = "step_order" if [len(s) for s in truth.steps] == [len(s) for s in ans.steps] else "simultaneity"
    elif sorted(e.core() for e in t) == sorted(e.core() for e in a):
        pol_t = {e.core(): e.polarity for e in t}
        pol_a = {e.core(): e.polarity for e in a}
        if pol_t == pol_a:
            err = "modifier"
        elif sum(p == "neg" for p in pol_t.values()) == sum(p == "neg" for p in pol_a.values()):
            err = "negation_scope"
        else:
            err = "polarity"
    elif _reversal_match(t, a):
        err = "role_reversal"
    elif sorted((e.actor, e.patient, e.modifier, e.polarity) for e in t) == sorted((e.actor, e.patient, e.modifier, e.polarity) for e in a):
        err = "relation"
    else:
        err = "attribute"
    return {"exact": False, "error": err, "components": comp}


def _reversal_match(t: list[Event], a: list[Event]) -> bool:
    """Some events are role-reversed and the rest match exactly (in either order)."""
    rest = list(a)
    reversed_any = False
    for e in t:
        if e in rest:
            rest.remove(e)
        elif e.reversed() in rest:
            rest.remove(e.reversed())
            reversed_any = True
        else:
            return False
    return reversed_any
