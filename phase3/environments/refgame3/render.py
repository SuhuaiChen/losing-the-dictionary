"""Localized rendering of scenes, the public domain description, and the receiver's answer
interface (phase_3.md 4.2). Texts here are what models read: bump RENDER_VERSION on change.

Phase 3 changes to refgame2's render.py (G0-G2 sentences and forms are unchanged, checked by the
regression tests):
- level 3: negated events in sentences ("does not push"), a "happens" field in the receiver form,
  and the level-3 domain text;
- a second presentation, "facts": each event is a list of labelled facts whose order is shuffled
  per event, and each object is given as colour and shape in a shuffled order, so that no
  natural-language word or attribute order is shown (phase_3.md 4.2). Event order and
  simultaneity are kept, because they are meaning. "sentence" stays available as a separate
  linguistic condition.
The new strings (negation, "happens", the facts layout, the level-3 domain) were drafted by Claude
on 2026-12-09 and need the researcher's review in pt-BR and zh-Hans (review/localization/).

---- refgame2 docstring:

Review status: drafted by Claude on 2026-12-08, extending the Phase 0.5 texts
(phase05/environments/refgame/locales.py, whose vocabulary is reused word for word). The new
sentences (sequence, simultaneity, modifiers, re-mention) await the researcher's review.

The receiver answers through a structured form. Its keys are neutral (a, s, e, f1..f6), and the
order of the event fields is shuffled per episode, so neither English labels nor a fixed field
order is a cue. Options are the receiver's own-language words. The form is an evaluation
interface, not a prescribed message format: the sender never sees it.
"""

from __future__ import annotations

import random

from .semantics import (COLOURS, MAX_EVENTS, MAX_STEP_SIZE, MODIFIERS, RELATIONS, SHAPES, Event, InvalidScene,
                        Scene, make_scene, validate)

PRESENTATIONS = ("sentence", "facts")

RENDER_VERSION = "refgame3-render-v1"
LANGS = ("en", "pt-BR", "zh-Hans")
FIELDS = ("actor_colour", "actor_shape", "relation", "patient_colour", "patient_shape", "modifier", "polarity")

VOCAB = {
    "en": {
        "colour": {"red": "red", "blue": "blue", "green": "green", "yellow": "yellow"},
        "shape": {"circle": "circle", "square": "square", "triangle": "triangle", "star": "star"},
        "relation": {"push": "pushes", "pull": "pulls", "follow": "follows"},
        "modifier": {"none": "none", "twice": "twice", "long": "for a long time"},
        "decision": {"answer": "I can identify the scene", "unknown": "I cannot tell which scene it is"},
        "polarity": {"pos": "happens", "neg": "does not happen"},
    },
    "pt-BR": {
        "colour": {"red": "vermelho", "blue": "azul", "green": "verde", "yellow": "amarelo"},
        "shape": {"circle": "círculo", "square": "quadrado", "triangle": "triângulo", "star": "estrela"},
        "relation": {"push": "empurra", "pull": "puxa", "follow": "segue"},
        "modifier": {"none": "nenhum", "twice": "duas vezes", "long": "por muito tempo"},
        "decision": {"answer": "consigo identificar a cena", "unknown": "não consigo saber qual é a cena"},
        "polarity": {"pos": "acontece", "neg": "não acontece"},
    },
    "zh-Hans": {
        "colour": {"red": "红色", "blue": "蓝色", "green": "绿色", "yellow": "黄色"},
        "shape": {"circle": "圆形", "square": "正方形", "triangle": "三角形", "star": "星形"},
        "relation": {"push": "推", "pull": "拉", "follow": "跟随"},
        "modifier": {"none": "无", "twice": "两次", "long": "长时间"},
        "decision": {"answer": "我能确定是哪个场景", "unknown": "我无法确定是哪个场景"},
        "polarity": {"pos": "发生", "neg": "没有发生"},
    },
}

FIELD_DESCRIPTIONS = {
    "en": {
        "actor_colour": "Colour of the object that does the action",
        "actor_shape": "Shape of the object that does the action",
        "relation": "What that object does to the other object",
        "patient_colour": "Colour of the object the action is done to",
        "patient_shape": "Shape of the object the action is done to",
        "modifier": "How the action happens: none, twice, or for a long time",
        "decision": "Whether you can identify the scene from the message",
        "steps": "What happens, in order: one entry per moment; leave empty if you cannot tell",
        "events": "The events at this moment: one, or two if they happen at the same time",
        "polarity": "Whether this event happens or does not happen at this moment (an event that does not happen has how = none)",
    },
    "pt-BR": {
        "actor_colour": "Cor do objeto que faz a ação",
        "actor_shape": "Forma do objeto que faz a ação",
        "relation": "O que esse objeto faz com o outro objeto",
        "patient_colour": "Cor do objeto que sofre a ação",
        "patient_shape": "Forma do objeto que sofre a ação",
        "modifier": "Como a ação acontece: nenhum, duas vezes ou por muito tempo",
        "decision": "Se você consegue identificar a cena a partir da mensagem",
        "steps": "O que acontece, em ordem: um item por momento; deixe vazio se não souber",
        "events": "Os eventos nesse momento: um, ou dois se acontecem ao mesmo tempo",
        "polarity": "Se este evento acontece ou não acontece nesse momento (um evento que não acontece tem como = nenhum)",
    },
    "zh-Hans": {
        "actor_colour": "做动作的那个物体的颜色",
        "actor_shape": "做动作的那个物体的形状",
        "relation": "做动作的物体对另一个物体做了什么",
        "patient_colour": "被作用的那个物体的颜色",
        "patient_shape": "被作用的那个物体的形状",
        "modifier": "动作是怎样发生的：无、两次或长时间",
        "decision": "你能否根据消息确定是哪个场景",
        "steps": "按顺序发生了什么：每个时刻一项；如果无法确定就留空",
        "events": "这个时刻发生的事件：一个；如果两个事件同时发生就写两个",
        "polarity": "这个事件在这个时刻是否发生（没有发生的事件，方式为“无”）",
    },
}

# Public description of the meaning space at each curriculum level (cumulative).
DOMAIN = {
    "en": {
        0: "A scene is one event: one object does something to another object.",
        1: ("A scene is either one event, or two events that happen one after the other, in that "
            "order. The same object may take part in both events."),
        2: ("A scene has one, two or three events. Events happen one after the other, except that "
            "two of them may happen at the same time. Each event happens once, twice, or for a long "
            "time. The same object may take part in several events. The same action between the "
            "same two objects never occurs twice in one scene: repetition is expressed by \"twice\"."),
        3: ("A scene has one, two or three events. Events happen one after the other, except that "
            "two of them may happen at the same time. Each event happens once, twice, or for a long "
            "time. The same object may take part in several events. The same action between the "
            "same two objects never occurs twice in one scene: repetition is expressed by \"twice\". "
            "A scene with two or three events may also state that an event does not happen: that action "
            "between those two objects does not take place at that moment. An event that does not happen "
            "has no \"twice\" or \"for a long time\". At least one event in every scene happens."),
    },
    "pt-BR": {
        0: "Uma cena é um evento: um objeto faz algo com outro objeto.",
        1: ("Uma cena é um evento, ou dois eventos que acontecem um depois do outro, nessa ordem. "
            "O mesmo objeto pode participar dos dois eventos."),
        2: ("Uma cena tem um, dois ou três eventos. Os eventos acontecem um depois do outro, exceto "
            "que dois deles podem acontecer ao mesmo tempo. Cada evento acontece uma vez, duas vezes "
            "ou por muito tempo. O mesmo objeto pode participar de vários eventos. A mesma ação entre "
            "os mesmos dois objetos nunca ocorre duas vezes numa cena: a repetição se expressa com "
            "\"duas vezes\"."),
        3: ("Uma cena tem um, dois ou três eventos. Os eventos acontecem um depois do outro, exceto "
            "que dois deles podem acontecer ao mesmo tempo. Cada evento acontece uma vez, duas vezes "
            "ou por muito tempo. O mesmo objeto pode participar de vários eventos. A mesma ação entre "
            "os mesmos dois objetos nunca ocorre duas vezes numa cena: a repetição se expressa com "
            "\"duas vezes\". Uma cena com dois ou três eventos também pode dizer que um evento não "
            "acontece: essa ação entre esses dois objetos não ocorre nesse momento. Um evento que não "
            "acontece não tem \"duas vezes\" nem \"por muito tempo\". Em toda cena, pelo menos um evento acontece."),
    },
    "zh-Hans": {
        0: "一个场景就是一个事件：一个物体对另一个物体做了某件事。",
        1: "一个场景要么是一个事件，要么是先后发生的两个事件（按这个顺序）。同一个物体可以参与两个事件。",
        2: ("一个场景有一个、两个或三个事件。事件一个接一个地发生，但其中两个事件可以同时发生。每个事件"
            "发生一次、两次或持续很长时间。同一个物体可以参与多个事件。同一个场景里，两个相同物体之间的"
            "同一个动作不会出现两次：重复用“两次”来表达。"),
        3: ("一个场景有一个、两个或三个事件。事件一个接一个地发生，但其中两个事件可以同时发生。每个事件"
            "发生一次、两次或持续很长时间。同一个物体可以参与多个事件。同一个场景里，两个相同物体之间的"
            "同一个动作不会出现两次：重复用“两次”来表达。有两个或三个事件的场景还可以说明某个事件没有发生："
            "这两个物体之间的这个动作在那个时刻没有发生。没有发生的事件不带“两次”或“长时间”。每个场景至少有一个事件发生。"),
    },
}


# ---------------------------------------------------------------- scene sentences

_PT_FEM = {"star"}
_PT_FEM_COLOUR = {"red": "vermelha", "blue": "azul", "green": "verde", "yellow": "amarela"}


def _np(lang: str, obj, known: bool) -> str:
    colour, shape = obj
    v = VOCAB[lang]
    if lang == "en":
        return f"{'the' if known else 'a'} {v['colour'][colour]} {v['shape'][shape]}"
    if lang == "pt-BR":
        fem = shape in _PT_FEM
        art = ("a" if fem else "o") if known else ("uma" if fem else "um")
        adj = _PT_FEM_COLOUR[colour] if fem else v["colour"][colour]
        return f"{art} {v['shape'][shape]} {adj}"
    return f"{'这个' if known else '一个'}{v['colour'][colour]}{v['shape'][shape]}"


_ZH_PROG = {"push": "推着", "pull": "拉着", "follow": "跟着"}
_ZH_BASE = {"push": "推", "pull": "拉", "follow": "跟"}
_EN_BASE = {"push": "push", "pull": "pull", "follow": "follow"}
_ZH_PERF = {"push": "推了", "pull": "拉了", "follow": "跟了"}


def _clause(lang: str, e: Event, known: set) -> str:
    a = _np(lang, e.actor, e.actor in known)
    known.add(e.actor)
    p = _np(lang, e.patient, e.patient in known)
    known.add(e.patient)
    if e.polarity == "neg":  # validated: a negated event has no modifier
        if lang == "en":
            return f"{a} does not {_EN_BASE[e.relation]} {p}"
        if lang == "pt-BR":
            return f"{a} não {VOCAB['pt-BR']['relation'][e.relation]} {p}"
        return f"{a}没有{_ZH_BASE[e.relation]}{p}"
    if lang == "en":
        verb = VOCAB["en"]["relation"][e.relation]
        tail = {"none": "", "twice": " twice", "long": " for a long time"}[e.modifier]
        return f"{a} {verb} {p}{tail}"
    if lang == "pt-BR":
        verb = VOCAB["pt-BR"]["relation"][e.relation]
        tail = {"none": "", "twice": " duas vezes", "long": " por muito tempo"}[e.modifier]
        return f"{a} {verb} {p}{tail}"
    if e.modifier == "twice":
        return f"{a}{_ZH_PERF[e.relation]}{p}两次"
    if e.modifier == "long":
        return f"{a}长时间地{_ZH_PROG[e.relation]}{p}"
    return f"{a}{_ZH_PROG[e.relation]}{p}"


def _cap(s: str) -> str:
    return s[0].upper() + s[1:] if s else s


def scene_sentence(lang: str, scene: Scene, rng: random.Random | None = None) -> str:
    """The localized description of a scene. Events in a simultaneous step are shown in an order
    drawn from ``rng`` (any order is the same meaning); without rng, canonical order."""
    known: set = set()
    parts = []
    for step in scene.steps:
        events = list(step)
        if rng is not None and len(events) > 1:
            rng.shuffle(events)
        clauses = [_clause(lang, e, known) for e in events]
        if len(clauses) == 1:
            parts.append(clauses[0])
        elif lang == "en":
            parts.append(f"{clauses[0]} and, at the same time, {clauses[1]}")
        elif lang == "pt-BR":
            parts.append(f"{clauses[0]} e, ao mesmo tempo, {clauses[1]}")
        else:
            parts.append(f"{clauses[0]}，同时{clauses[1]}")
    if len(parts) == 1:
        return _cap(parts[0]) + ("。" if lang == "zh-Hans" else ".")
    if lang == "en":
        return " ".join([f"First, {parts[0]}."] + [f"Then {p}." for p in parts[1:]])
    if lang == "pt-BR":
        return " ".join([f"Primeiro, {parts[0]}."] + [f"Depois, {p}." for p in parts[1:]])
    return "".join([f"首先，{parts[0]}。"] + [f"然后，{p}。" for p in parts[1:]])


# ---------------------------------------------------------------- facts presentation (Phase 3)

FACTS = {
    "en": {"actor": "who acts", "relation": "action", "patient": "acted on", "modifier": "how", "polarity": "happens",
           "no": "no", "colour": "colour", "shape": "shape", "and": "and",
           "verb": {"push": "push", "pull": "pull", "follow": "follow"},
           "moment_one": "Moment {i}: one event: {facts}.",
           "moment_two": "Moment {i}: two events at the same time: (1) {f1}; (2) {f2}."},
    "pt-BR": {"actor": "quem age", "relation": "ação", "patient": "sofre a ação", "modifier": "como", "polarity": "acontece",
              "no": "não", "colour": "cor", "shape": "forma", "and": "e",
              "verb": {"push": "empurrar", "pull": "puxar", "follow": "seguir"},
              "moment_one": "Momento {i}: um evento: {facts}.",
              "moment_two": "Momento {i}: dois eventos ao mesmo tempo: (1) {f1}; (2) {f2}."},
    "zh-Hans": {"actor": "动作者", "relation": "动作", "patient": "被作用者", "modifier": "方式", "polarity": "是否发生",
                "no": "没有发生", "colour": "颜色", "shape": "形状", "and": "，",
                "verb": {"push": "推", "pull": "拉", "follow": "跟随"},
                "moment_one": "时刻{i}：一个事件：{facts}。",
                "moment_two": "时刻{i}：两个事件同时发生：（1）{f1}；（2）{f2}。"},
}


def _obj_facts(lang: str, obj, rng: random.Random) -> str:
    f, v = FACTS[lang], VOCAB[lang]
    parts = [f"{f['colour']} {v['colour'][obj[0]]}", f"{f['shape']} {v['shape'][obj[1]]}"]
    if lang == "zh-Hans":
        parts = [f"{f['colour']}{v['colour'][obj[0]]}", f"{f['shape']}{v['shape'][obj[1]]}"]
    rng.shuffle(parts)
    return (f["and"] if lang == "zh-Hans" else f" {f['and']} ").join(parts)


def _event_facts(lang: str, e: Event, rng: random.Random) -> str:
    f, v = FACTS[lang], VOCAB[lang]
    sep = "：" if lang == "zh-Hans" else ": "
    facts = [f"{f['actor']}{sep}{_obj_facts(lang, e.actor, rng)}", f"{f['relation']}{sep}{f['verb'][e.relation]}",
             f"{f['patient']}{sep}{_obj_facts(lang, e.patient, rng)}"]
    if e.modifier != "none":
        facts.append(f"{f['modifier']}{sep}{v['modifier'][e.modifier]}")
    if e.polarity == "neg":
        facts.append(f"{f['polarity']}{sep}{f['no']}")
    rng.shuffle(facts)
    return ("；" if lang == "zh-Hans" else "; ").join(facts)


def scene_facts(lang: str, scene: Scene, rng: random.Random) -> str:
    """Counterbalanced presentation: the order of the facts in each event and of colour and shape in
    each object is drawn from ``rng``; the order of moments is meaning and is kept."""
    f = FACTS[lang]
    lines = []
    for i, step in enumerate(scene.steps, 1):
        events = list(step)
        rng.shuffle(events)
        if len(events) == 1:
            lines.append(f["moment_one"].format(i=i, facts=_event_facts(lang, events[0], rng)))
        else:
            lines.append(f["moment_two"].format(i=i, f1=_event_facts(lang, events[0], rng), f2=_event_facts(lang, events[1], rng)))
    return " ".join(lines) if lang != "zh-Hans" else "".join(lines)


def describe(lang: str, scene: Scene, rng: random.Random | None, presentation: str = "sentence") -> str:
    if presentation == "sentence":
        return scene_sentence(lang, scene, rng)
    if presentation == "facts":
        return scene_facts(lang, scene, rng or random.Random(0))
    raise ValueError(presentation)


def inventory(lang: str) -> dict[str, str]:
    v = VOCAB[lang]
    sep = "、" if lang == "zh-Hans" else ", "
    return {"colours": sep.join(v["colour"][c] for c in COLOURS),
            "shapes": sep.join(v["shape"][s] for s in SHAPES),
            "relations": sep.join(v["relation"][r] for r in RELATIONS)}


# ---------------------------------------------------------------- receiver interface

def fields_for(level: int) -> tuple[str, ...]:
    return FIELDS if level >= 3 else FIELDS[:6] if level == 2 else FIELDS[:5]


def answer_schema(lang: str, level: int, rng: random.Random) -> tuple[dict, dict[str, str]]:
    """The receiver's form at ``level``. Returns (schema, key -> field); field order shuffled by rng."""
    v, d = VOCAB[lang], FIELD_DESCRIPTIONS[lang]
    options = {"actor_colour": v["colour"], "patient_colour": v["colour"], "actor_shape": v["shape"],
               "patient_shape": v["shape"], "relation": v["relation"], "modifier": v["modifier"],
               "polarity": v["polarity"]}
    order = list(fields_for(level))
    rng.shuffle(order)
    key_to_field = {f"f{i}": f for i, f in enumerate(order, 1)}
    event_schema = {"type": "object", "additionalProperties": False, "required": list(key_to_field),
                    "properties": {k: {"type": "string", "enum": list(options[f].values()), "description": d[f]}
                                   for k, f in key_to_field.items()}}
    schema = {
        "type": "object", "additionalProperties": False, "required": ["a", "s"],
        "properties": {
            "a": {"type": "string", "enum": [v["decision"]["answer"], v["decision"]["unknown"]], "description": d["decision"]},
            "s": {"type": "array", "description": d["steps"],
                  "items": {"type": "object", "additionalProperties": False, "required": ["e"],
                            "properties": {"e": {"type": "array", "description": d["events"], "items": event_schema}}}},
        },
    }
    return schema, key_to_field


def parse_answer(lang: str, level: int, data, key_to_field: dict[str, str]) -> dict:
    """Map a localized answer to a canonical scene. No fuzzy matching, no repair.

    Returns {"status": "answer", "scene": Scene} | {"status": "unknown"} | {"status": "invalid", "why": str}.
    """
    if not isinstance(data, dict):
        return {"status": "invalid", "why": "no structured reply"}
    v = VOCAB[lang]
    if data.get("a") == v["decision"]["unknown"]:
        return {"status": "unknown"}
    if data.get("a") != v["decision"]["answer"]:
        return {"status": "invalid", "why": "decision"}
    reverse = {"actor_colour": v["colour"], "patient_colour": v["colour"], "actor_shape": v["shape"],
               "patient_shape": v["shape"], "relation": v["relation"], "modifier": v["modifier"],
               "polarity": v["polarity"]}
    reverse = {f: {word: cid for cid, word in m.items()} for f, m in reverse.items()}
    steps_in = data.get("s")
    if not isinstance(steps_in, list) or not steps_in:
        return {"status": "invalid", "why": "no steps"}
    steps = []
    for st in steps_in:
        evs = st.get("e") if isinstance(st, dict) else None
        if not isinstance(evs, list) or not 1 <= len(evs) <= MAX_STEP_SIZE:
            return {"status": "invalid", "why": "step size"}
        row = []
        for ev in evs:
            if not isinstance(ev, dict) or set(ev) != set(key_to_field):
                return {"status": "invalid", "why": "event fields"}
            vals = {}
            for k, f in key_to_field.items():
                if ev[k] not in reverse[f]:
                    return {"status": "invalid", "why": f"value {f}"}
                vals[f] = reverse[f][ev[k]]
            row.append(Event((vals["actor_colour"], vals["actor_shape"]), vals["relation"],
                             (vals["patient_colour"], vals["patient_shape"]), vals.get("modifier", "none"),
                             vals.get("polarity", "pos")))
        steps.append(row)
    if sum(len(r) for r in steps) > MAX_EVENTS:
        return {"status": "invalid", "why": "too many events"}
    scene = make_scene(steps)
    try:
        validate(scene, max_level=level)
    except InvalidScene as exc:
        return {"status": "invalid", "why": str(exc)}
    return {"status": "answer", "scene": scene}


def answer_sentence(lang: str, parsed: dict, presentation: str = "sentence") -> str:
    if parsed.get("status") == "answer":
        return describe(lang, parsed["scene"], random.Random(parsed["scene"].key()), presentation)
    return {"en": "(no scene: the receiver said it cannot tell)", "pt-BR": "(nenhuma cena: o destinatário disse que não sabe)",
            "zh-Hans": "（没有场景：接收方表示无法确定）"}[lang] if parsed.get("status") == "unknown" else \
        {"en": "(no valid answer)", "pt-BR": "(nenhuma resposta válida)", "zh-Hans": "（没有有效回答）"}[lang]
