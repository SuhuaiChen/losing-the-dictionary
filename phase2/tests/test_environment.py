"""Offline tests of the Phase 2 semantic environment: canonical semantics, scene generation,
disjoint partitions, rendering, the receiver form and scoring (phase_2.md 4.3, 12)."""

import json
import random

import pytest

from environments.refgame2 import datasets as D
from environments.refgame2 import render as R
from environments.refgame2 import scoring as SC
from environments.refgame2.semantics import (COLOURS, MODIFIERS, OBJECTS, RELATIONS, SHAPES, Event, InvalidScene,
                                             Scene, is_valid, make_scene, validate)

RED_C, BLUE_S, GREEN_T, YEL_ST = ("red", "circle"), ("blue", "square"), ("green", "triangle"), ("yellow", "star")


# ---------------------------------------------------------------- semantics

def test_simultaneous_order_is_the_same_meaning_and_step_order_is_not():
    e1, e2 = Event(RED_C, "push", BLUE_S), Event(GREEN_T, "pull", YEL_ST)
    assert make_scene([[e1, e2]]).key() == make_scene([[e2, e1]]).key()
    assert make_scene([[e1], [e2]]).key() != make_scene([[e2], [e1]]).key()
    assert make_scene([[e1, e2]]).key() != make_scene([[e1], [e2]]).key()


def test_validation_rules():
    with pytest.raises(InvalidScene):
        validate(make_scene([[Event(RED_C, "push", RED_C)]]))  # acts on itself
    e = Event(RED_C, "push", BLUE_S)
    with pytest.raises(InvalidScene):
        validate(make_scene([[e], [Event(RED_C, "push", BLUE_S, "twice")]]))  # same action twice
    with pytest.raises(InvalidScene):
        validate(make_scene([[Event(RED_C, "push", BLUE_S, "twice")]]), max_level=1)  # modifier before G2
    with pytest.raises(InvalidScene):
        validate(make_scene([[e], [Event(BLUE_S, "pull", GREEN_T)]]), max_level=0)
    with pytest.raises(InvalidScene):
        validate(make_scene([[e], [Event(BLUE_S, "pull", GREEN_T)], [Event(GREEN_T, "follow", YEL_ST)],
                             [Event(YEL_ST, "push", RED_C)]]))  # four events
    assert is_valid(make_scene([[e], [e.reversed()]]))  # a reversal is a different action
    assert make_scene([[e]]).level() == 0
    assert make_scene([[e], [e.reversed()]]).level() == 1
    assert make_scene([[e, e.reversed()]]).level() == 2


@pytest.mark.parametrize("level", [0, 1, 2])
def test_hundreds_of_valid_scenes_per_level(level):
    rng = random.Random(level)
    scenes = [D.random_scene(level, rng) for _ in range(500)]
    assert all(is_valid(s, level) and s.level() == level for s in scenes)
    assert len({s.key() for s in scenes}) > 300  # varied, not a tiny list
    for s in scenes:
        assert Scene.from_json(json.loads(json.dumps(s.to_json()))).key() == s.key()
    if level == 1:
        shared = sum(len(s.objects()) < 4 for s in scenes)
        assert 0.4 < shared / len(scenes) < 0.8  # participants are often shared
    if level == 2:
        assert any(len(st) == 2 for s in scenes for st in s.steps)
        assert {e.modifier for s in scenes for e in s.events} == set(MODIFIERS)
        assert {len(s.events) for s in scenes} == {2, 3}


@pytest.mark.parametrize("level", [0, 1, 2])
def test_minimal_contrasts_change_one_thing(level):
    rng = random.Random(7)
    for kind in D.CONTRASTS[level]:
        made = 0
        for _ in range(200):
            base = D.random_scene(level, rng)
            p = D.contrast(base, kind, rng)
            if p is None:
                continue
            made += 1
            assert p.key() != base.key() and is_valid(p, level) and p.level() == level
            if kind == "role_reversal":
                assert p.events[0] == base.events[0].reversed()
            if kind == "step_order":
                assert sorted(p.events) == sorted(base.events)
            if kind in ("modifier_value", "modifier_scope"):
                assert sorted(e.key()[:3] for e in p.events) == sorted(e.key()[:3] for e in base.events)
        assert made > 20, kind


# ---------------------------------------------------------------- partitions

def test_block_is_deterministic_and_disjoint():
    b1 = D.build_block(4242, [0, 1, 2, 2])
    b2 = D.build_block(4242, [0, 1, 2, 2])
    assert b1["hashes"] == b2["hashes"]
    assert D.build_block(4343, [0, 1, 2, 2])["hashes"] != b1["hashes"]
    seen: dict[str, str] = {}
    for gen in b1["generations"]:
        for name, items in gen["partitions"].items():
            for it in items:
                key = Scene.from_json(it["scene"]).key()
                where = f"g{gen['generation']}/{name}"
                if name == "audit_common":
                    where = "audit_common"  # the same frozen probe at every generation
                assert seen.get(key, where) == where, f"{key} in {seen.get(key)} and {where}"
                seen[key] = where


def test_partition_levels_and_common_probe():
    b = D.build_block(11, [0, 1, 2])
    common = [g["partitions"]["audit_common"] for g in b["generations"]]
    assert common[0] == common[1] == common[2]
    for gen in b["generations"]:
        p, L = gen["partitions"], gen["level"]
        assert all(i["level"] == L for i in p["audit_novel"])
        assert all(i["level"] < L for i in p["audit_retention"])
        assert (L == 0) == (p["audit_retention"] == [])
        cur = [i for i in p["adaptation"] if not i.get("retention")]
        assert all(i["level"] == L for i in cur) and len(cur) % 2 == 0
        order = p["adaptation"]
        assert all(not (a.get("pair") and a.get("pair") == c.get("pair")) for a, c in zip(order, order[1:]))


def test_transfer_set_is_disjoint_from_blocks():
    keys = D.block_keys(D.build_block(5, [0, 1, 2])) | D.block_keys(D.build_block(6, [0, 1, 2]))
    tr = D.build_transfer(99, 2, 40, keys)
    assert not {Scene.from_json(i["scene"]).key() for i in tr} & keys


# ---------------------------------------------------------------- rendering and the receiver form

def _fill(lang, level, scene, schema, key_to_field):
    v = R.VOCAB[lang]
    opts = {"actor_colour": v["colour"], "patient_colour": v["colour"], "actor_shape": v["shape"],
            "patient_shape": v["shape"], "relation": v["relation"], "modifier": v["modifier"]}

    def ev(e):
        vals = {"actor_colour": e.actor[0], "actor_shape": e.actor[1], "relation": e.relation,
                "patient_colour": e.patient[0], "patient_shape": e.patient[1], "modifier": e.modifier}
        return {k: opts[f][vals[f]] for k, f in key_to_field.items()}
    return {"a": v["decision"]["answer"], "s": [{"e": [ev(e) for e in step]} for step in scene.steps]}


@pytest.mark.parametrize("lang", R.LANGS)
@pytest.mark.parametrize("level", [0, 1, 2])
def test_form_round_trip(lang, level):
    rng = random.Random(level)
    for _ in range(100):
        s = D.random_scene(level, rng)
        schema, k2f = R.answer_schema(lang, level, rng)
        parsed = R.parse_answer(lang, level, _fill(lang, level, s, schema, k2f), k2f)
        assert parsed["status"] == "answer" and parsed["scene"].key() == s.key()
        assert SC.score(s, parsed)["exact"]


def test_form_keys_are_neutral_and_shuffled():
    orders = set()
    for i in range(30):
        schema, k2f = R.answer_schema("en", 2, random.Random(i))
        assert set(k2f) == {f"f{j}" for j in range(1, 7)}
        orders.add(tuple(k2f.values()))
        ev_props = schema["properties"]["s"]["items"]["properties"]["e"]["items"]["properties"]
        assert all(not k.startswith(("actor", "patient", "relation", "modifier")) for k in ev_props)
    assert len(orders) > 10
    _, k2f0 = R.answer_schema("en", 1, random.Random(0))
    assert "modifier" not in k2f0.values()  # the form grows with the level


def test_malformed_answers_fail_cleanly():
    lang, level = "en", 2
    s = make_scene([[Event(RED_C, "push", BLUE_S)]])
    schema, k2f = R.answer_schema(lang, level, random.Random(1))
    good = _fill(lang, level, s, schema, k2f)
    assert R.parse_answer(lang, level, good, k2f)["status"] == "answer"
    bad_value = json.loads(json.dumps(good))
    bad_value["s"][0]["e"][0][next(iter(k2f))] = "purple"
    cases = [None, "text", {}, {"a": "maybe", "s": []}, {"a": good["a"], "s": []}, bad_value,
             {"a": good["a"], "s": [{"e": good["s"][0]["e"] * 3}]},  # three simultaneous events
             {"a": good["a"], "s": [{"e": []}]},
             {"a": good["a"], "s": good["s"] * 4}]  # four steps / duplicate events
    for c in cases:
        p = R.parse_answer(lang, level, c, k2f)
        assert p["status"] == "invalid", c
        assert SC.score(s, p)["error"] == "invalid_answer"
    unknown = {"a": R.VOCAB[lang]["decision"]["unknown"], "s": []}
    assert R.parse_answer(lang, level, unknown, k2f) == {"status": "unknown"}
    assert SC.score(s, {"status": "unknown"})["error"] == "abstained"
    # a level-2 answer is refused at level 1
    _, k2f1 = R.answer_schema(lang, 1, random.Random(1))
    two = make_scene([[Event(RED_C, "push", BLUE_S), Event(GREEN_T, "pull", YEL_ST)]])
    sch, k2f2 = R.answer_schema(lang, 2, random.Random(1))
    assert R.parse_answer(lang, 1, _fill(lang, 2, two, sch, k2f2), k2f2)["status"] == "invalid"


def test_sentences_never_leak_canonical_ids():
    rng = random.Random(3)
    ids = set(COLOURS) | set(SHAPES) | set(RELATIONS) | {"twice", "long", "none"}
    for _ in range(200):
        s = D.random_scene(2, rng)
        for lang in ("pt-BR", "zh-Hans"):
            text = R.scene_sentence(lang, s, rng).lower()
            assert not any(f" {w} " in f" {text} " for w in ids), text
        assert s.id() not in R.scene_sentence("en", s, rng)


def test_scoring_labels():
    e1, e2 = Event(RED_C, "push", BLUE_S), Event(BLUE_S, "follow", GREEN_T)
    truth = make_scene([[e1], [e2]])
    lab = lambda ans: SC.score(truth, {"status": "answer", "scene": ans})["error"]  # noqa: E731
    assert lab(make_scene([[e2], [e1]])) == "step_order"
    assert lab(make_scene([[e1, e2]])) == "simultaneity"
    assert lab(make_scene([[e1.reversed()], [e2]])) == "role_reversal"
    assert lab(make_scene([[e1], [Event(BLUE_S, "pull", GREEN_T)]])) == "relation"
    assert lab(make_scene([[e1], [Event(BLUE_S, "follow", GREEN_T, "twice")]])) == "modifier"
    assert lab(make_scene([[e1]])) == "wrong_event_count"
    assert lab(make_scene([[e1], [Event(BLUE_S, "follow", YEL_ST)]])) == "attribute"
    assert SC.score(truth, None, over_budget=True)["error"] == "budget_violation"
