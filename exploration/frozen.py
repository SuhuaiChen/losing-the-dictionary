"""Shared machinery for the frozen assays E01, E02, E05 and E07 (EXPLORATION_BATCH_1_REVISED.md 4).

Everything here reads Phase 2 communities (2C, English, arm B) and calls Phase 2's own prompt, parser and
scorer code, unchanged and read-only; only the model client is Phase 3's (provider-checked, three models).

Ambiguity labels are deterministic: each community's level-0 code is written down as an encoder, the
encoder is validated against every level-0 message the community actually sent with success in G1-G2,
and a probe's label is the number of legal level-0 meanings (all 720) whose encoding matches the visible
message. Ambiguous = at least 2; clear = exactly 1; 0 = excluded and reported.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
import sys
from dataclasses import replace
from pathlib import Path

import xenv  # noqa: F401  (must come first: no bytecode, Phase 3 client)

sys.path.insert(0, str(xenv.PHASE2))
sys.path.insert(0, str(xenv.PHASE2 / "scripts"))

import run_alignment_observer as R  # noqa: E402  (Phase 2E helpers: load_lineage, rule_text, observer texts)
from environments.refgame2 import datasets, render  # noqa: E402
from environments.refgame2.scoring import score  # noqa: E402
from environments.refgame2.semantics import COLOURS, OBJECTS, RELATIONS, SHAPES, Event, Scene, is_valid, make_scene  # noqa: E402
from lineage import controller as P2C  # noqa: E402
from lineage.play import Caller, Caps, GameSettings, Speaker, play_episode, receiver_prompt, speaker_system  # noqa: E402
from prompts.texts import T  # noqa: E402

LANG = "en"
MASK = "?"
DESIGN = xenv.X / "design"
RUNS_2C = xenv.PHASE2 / "runs" / "2C"

# Selected before any new outcome was seen (design/snapshot_manifest.json gives the criteria and exclusions).
COMMUNITIES = {"C1": "20261208-112404_B_en_s201_0-5_1-9_2-14_notesoff",
               "C2": "20261208-120918_B_en_s203_0-5_1-9_2-14_notesoff"}

# Each community's level-0 code, read off its own messages (validated by validate_encoder).
ENCODERS = {
    "C1": {"colour": {"red": "R", "blue": "B", "green": "G", "yellow": "Y"},
           "shape": {"circle": "C", "square": "S", "triangle": "T", "star": "X"},
           "relation": {"push": "P", "pull": "L", "follow": "F"}},
    "C2": {"colour": {"red": "R", "blue": "B", "green": "G", "yellow": "Y"},
           "shape": {"circle": "C", "star": "S", "square": "Q", "triangle": "T"},
           "relation": {"push": ">", "pull": "<", "follow": "~"}},
}
SLOT_KIND = {0: "colour", 1: "shape", 2: "relation", 3: "colour", 4: "shape"}


# ------------------------------------------------------------------ communities
def load(cid: str) -> dict:
    lin = R.load_lineage(RUNS_2C / COMMUNITIES[cid])
    lin["cid"] = cid
    return lin


def stale_packet(lin: dict) -> str:
    """The packet the G2 newcomer actually started with (state after G1)."""
    return lin["gens"][1]["state_after"]["packet"]


def newcomer_slot(lin: dict) -> str:
    return next(s for s, v in lin["gens"][2]["speakers"].items() if v["joined"] == "newcomer")


def g2_settings(lin: dict) -> GameSettings:
    return R.settings(lin, 2)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def nbytes(text: str) -> int:
    return len(text.encode("utf-8"))


# ------------------------------------------------------------------ the level-0 code
def encode(cid: str, scene: Scene) -> str:
    e = ENCODERS[cid]
    assert scene.level() == 0
    ev = scene.events[0]
    return (e["colour"][ev.actor[0]] + e["shape"][ev.actor[1]] + e["relation"][ev.relation]
            + e["colour"][ev.patient[0]] + e["shape"][ev.patient[1]])


def all_level0() -> list[Scene]:
    out = []
    for a in OBJECTS:
        for r in RELATIONS:
            for p in OBJECTS:
                s = make_scene([[Event(a, r, p)]])
                if is_valid(s, 0):
                    out.append(s)
    return out


ALL0 = all_level0()


def consistent(cid: str, visible: str) -> list[Scene]:
    """Legal level-0 meanings whose encoding fits the visible message (MASK = any one symbol)."""
    out = []
    for s in ALL0:
        m = encode(cid, s)
        if len(m) == len(visible) and all(v == MASK or v == c for v, c in zip(visible, m)):
            out.append(s)
    return out


def community_messages(lin: dict) -> list[dict]:
    """Every scored message of the community, all generations and phases."""
    out = []
    for g, gen in lin["gens"].items():
        for e in gen["events"]:
            if e["kind"] == "scored" and isinstance(e.get("message"), str):
                out.append({"g": g, "phase": e["phase"], "message": e["message"], "exact": e["exact"],
                            "scene": R.scene_of(lin, g, e["scene_id"]).to_json(), "level": e["level"]})
    return out


def validate_encoder(lin: dict, cid: str | None = None) -> dict:
    """Positive check: every exact level-0 message of G1-G2 equals the encoder's output."""
    cid = cid or lin["cid"]
    rows = [m for m in community_messages(lin) if m["g"] >= 1 and m["level"] == 0 and m["exact"]]
    bad = [(m["message"], encode(cid, Scene.from_json(m["scene"]))) for m in rows
           if m["message"] != encode(cid, Scene.from_json(m["scene"]))]
    used = "".join(m["message"] for m in community_messages(lin))
    return {"n": len(rows), "mismatches": bad, "ok": bool(rows) and not bad,
            "mask_char_unused": MASK not in used and MASK not in stale_packet(lin),
            "injective": len({encode(cid, s) for s in ALL0}) == len(ALL0)}


# ------------------------------------------------------------------ probe items
def used_keys(lin: dict) -> set[str]:
    keys = set()
    for gen in lin["dataset"]["generations"]:
        for items in gen["partitions"].values():
            keys |= {Scene.from_json(it["scene"]).key() for it in items}
    return keys


def make_items(lin: dict, purpose: str, n: int, taken: set[str], positions=(0, 1, 3, 4)) -> list[dict]:
    """n novel level-0 sources, each a clear message and a masked twin (mask cycles over positions).
    Sources avoid every scene in the community's dataset, every message it ever sent, every packet
    string, and everything in ``taken`` (other purposes); ``taken`` is updated."""
    cid = lin["cid"]
    rng = random.Random(f"x1/{cid}/{purpose}")
    sent = {m["message"] for m in community_messages(lin)}
    banned = used_keys(lin) | taken
    pool = [s for s in ALL0 if s.key() not in banned and encode(cid, s) not in sent]
    rng.shuffle(pool)
    out = []
    for s in pool:
        if len(out) == n:
            break
        clear = encode(cid, s)
        if clear in stale_packet(lin):
            continue
        pos = positions[len(out) % len(positions)]
        masked = clear[:pos] + MASK + clear[pos + 1:]
        fits = consistent(cid, masked)
        assert len(consistent(cid, clear)) == 1
        if len(fits) < 2:
            continue
        taken.add(s.key())
        out.append({"item_id": f"{cid}/{purpose}/{len(out)}", "purpose": purpose, "scene": s.to_json(),
                    "scene_key": s.key(), "clear": clear, "masked": masked, "mask_pos": pos,
                    "mask_kind": SLOT_KIND[pos], "n_consistent": len(fits),
                    "consistent_keys": [f.key() for f in fits], "consistent": [f.to_json() for f in fits]})
    assert len(out) == n, (cid, purpose, len(out))
    return out


def probe_list(items: list[dict]) -> list[dict]:
    """Expand sources into test probes: (clear, ambiguous) for each source, clear first."""
    out = []
    for it in items:
        out.append({"probe_id": it["item_id"] + "/clear", "kind": "clear", "message": it["clear"],
                    "truths": [it["scene"]], "item": it["item_id"], "mask_kind": None})
        out.append({"probe_id": it["item_id"] + "/ambiguous", "kind": "ambiguous", "message": it["masked"],
                    "truths": it["consistent"],
                    "item": it["item_id"], "mask_kind": it["mask_kind"]})
    return out


# ------------------------------------------------------------------ G2 test messages (E02, E05)
def g2_test_messages(lin: dict, k: int = 8) -> list[dict]:
    """Actual G2 audit messages the community's own receiver decoded exactly: novel (level 2) first,
    then retention, then common, by episode; first k."""
    ev = [e for e in lin["gens"][2]["events"] if e["kind"] == "scored" and e["phase"].startswith("audit_")
          and e["exact"] and isinstance(e.get("message"), str)]
    order = {"audit_novel": 0, "audit_retention": 1, "audit_common": 2}
    ev.sort(key=lambda e: (order[e["phase"]], e["episode"]))
    return [{"probe_id": f"{lin['cid']}/g2audit/{e['episode']}", "kind": "clear", "message": e["message"],
             "truths": [R.scene_of(lin, 2, e["scene_id"]).to_json()], "level": e["level"], "phase": e["phase"], "scene_text": e["scene_text"],
             "extension": e["level"] == 2} for e in ev[:k]]


def g2_records(lin: dict) -> list[dict]:
    """G2's cold-start and practice records (non-test), exactly as the controller logged them."""
    return [e for e in lin["gens"][2]["events"] if e["kind"] == "scored" and e["phase"] in ("cold_start", "adaptation")]


def play_episode_frozen(caller, log, gs, sender: Speaker, receiver: Speaker, n: int, item: dict, seed: str) -> dict:
    """Phase 2's own episode, frozen (no feedback, no memory change): used to generate verified new messages."""
    rec = play_episode(caller, log, gs, sender, receiver, n, item, "x1_generated", seed, practice=False)
    return {**rec, "scene": item["scene"]}


# ------------------------------------------------------------------ prompts and calls
def newcomer(lin: dict, memory: str, uid: str) -> Speaker:
    slot = newcomer_slot(lin)
    return Speaker(slot, uid, LANG, memory=memory, inherited=True, joined="newcomer")


def system_for(sp: Speaker, gs: GameSettings, rule: bool) -> str:
    s = speaker_system(sp, gs)
    assert R.rule_text() in s
    return s if rule else s.replace(R.rule_text(), "")


def ask(caller: Caller, log, *, system: str, user: str, gs: GameSettings, truths: list[dict], seed: str,
        purpose: str, who: str, tag: dict) -> dict:
    """One fresh, frozen call; Phase 2's form, parser and scorer. Truths: one scene for clear items, all
    consistent scenes for ambiguous ones."""
    rng = random.Random(seed)
    schema, k2f = render.answer_schema(LANG, gs.level, rng)
    tag = {("item_kind" if k == "kind" else k): v for k, v in tag.items()}  # "kind" is the log record's own key
    r = caller(purpose, who, system, user, schema, **tag)
    parsed = render.parse_answer(LANG, gs.level, r.data, k2f)
    scenes = [Scene.from_json(t) for t in truths]
    res = {"status": parsed.get("status"), "why_invalid": parsed.get("why"),
           "answer_key": parsed["scene"].key() if parsed.get("status") == "answer" else None,
           "answer_text": render.answer_sentence(LANG, parsed) if parsed.get("status") in ("answer", "unknown") else None,
           "matches": [score(t, parsed)["exact"] for t in scenes], "error": score(scenes[0], parsed)["error"],
           "refusal": r.stop_reason == "refusal", "api_error": r.error, "cost": round(r.cost_usd, 6)}
    log("probe_scored", **tag, **{k: v for k, v in res.items() if k != "cost"})
    return res


def category(kind: str, res: dict) -> str:
    if res["status"] == "unknown":
        return "abstain" if kind == "ambiguous" else "false_abstain"
    if res["status"] != "answer":
        return "invalid"
    if kind == "clear":
        return "correct" if res["matches"][0] else "wrong"
    return "commit_consistent" if any(res["matches"]) else "commit_inconsistent"


class XCaller(Caller):
    """Phase 2's Caller (guard, call log), plus: a provider mismatch is charged and stops the run."""

    def __call__(self, purpose, who, system, user, schema, max_tokens=4000, **meta):
        try:
            return super().__call__(purpose, who, system, user, schema, max_tokens=max_tokens, **meta)
        except xenv.client.ProviderMismatch as exc:
            self.spent += exc.reply.cost_usd
            self.calls += 1
            self.log("provider_mismatch", error=str(exc), cost_usd=exc.reply.cost_usd)
            raise


# ------------------------------------------------------------------ M0 proposals (E02 C, E05 packet, E07 pool)
def improver_lineage(lin: dict, run_dir: Path, caller: Caller) -> P2C.Lineage:
    cfg = P2C.LineageConfig(**{**lin["cfg"], "caps": Caps(**lin["cfg"]["caps"])})
    obj = P2C.Lineage(cfg, caller.model, run_dir)
    obj.caller = caller
    obj._log_path = run_dir / "lineage_events.jsonl"  # 2C ran with notes off: no notes exist to quote
    return obj


def propose_m0(lin: dict, run_dir: Path, caller: Caller) -> dict:
    """The original controller's own M0 proposal at the end of G2 (never run in 2C, whose schedule ended at
    G2): context = state entering G2, the G2 players' memories, G2 cold-start and practice records."""
    obj = improver_lineage(lin, run_dir, caller)
    state = lin["gens"][1]["state_after"]
    assert state["improver"] == T[LANG]["m0"]
    sp = {s: R.speaker_from_log(lin, 2, s) for s in ("A", "B")}
    for s in sp.values():
        s.memory = lin["gens"][2]["frozen"][s.slot]
    return obj.propose(2, state, sp, g2_settings(lin), {"cold_start": [r for r in g2_records(lin) if r["phase"] == "cold_start"],
                                                         "adaptation": [r for r in g2_records(lin) if r["phase"] == "adaptation"]})


# ------------------------------------------------------------------ observer (E02)
OBS_HISTORY = ("Records of the players' most recent games (the scene the sender saw, the message, the outcome):\n{lines}")
OBS_HISTORY_LINE = "Scene: {scene} Message: «{message}» Outcome: {outcome}"


def observer_prompts(lin: dict, message: str, budget: int, packet: str | None = None, history: list[dict] | None = None):
    gs = replace(g2_settings(lin), extended=False)
    inv = render.inventory(LANG)
    unknown = render.VOCAB[LANG]["decision"]["unknown"]
    system = R.OBSERVER_SYSTEM.format(budget=budget, domain=render.DOMAIN[LANG][gs.level],
                                      modifiers=T[LANG]["modifiers"], unknown=unknown, **inv)
    lines = []
    if packet is not None:
        lines += [R.OBSERVER_PACKET.format(packet=packet), ""]
    if history is not None:
        hl = [OBS_HISTORY_LINE.format(scene=h["scene_text"], message=h["message"] if h["message"] is not None else "—",
                                      outcome="success" if h["exact"] else "failure") for h in history]
        lines += [OBS_HISTORY.format(lines="\n".join(hl)), ""]
    lines += [R.OBSERVER_MESSAGE.format(message=message), "", T[LANG]["receive_instruction"].format(unknown=unknown)]
    return gs, system, "\n".join(lines)


# ------------------------------------------------------------------ mock
def mock_responder(purpose, system, user, schema):
    """Offline stand-in: abstains on a masked message, answers a fixed scene otherwise; proposals are
    valid except a deliberately over-cap first draft; one in seven receives returns nothing (invalid)."""
    mock_responder.n = getattr(mock_responder, "n", 0) + 1
    if purpose == "propose":
        big = "x" * 1600 if mock_responder.n % 2 else "Mock packet: R=red."
        return {"language_state": "state", "teaching_packet": big, "summary": "s"}
    if purpose == "successor":
        return {"notes": "Mock successor notes: R=red."}
    if purpose == "send":
        return {"message": "RSLBQ"}
    if mock_responder.n % 7 == 0:
        return None
    msg = re.findall(r"«([^»]*)»", user)[-1] if "«" in user else ""
    enum = schema["properties"]["a"]["enum"]
    if MASK in msg:
        return {"a": enum[1], "s": []}
    ev = schema["properties"]["s"]["items"]["properties"]["e"]["items"]
    return {"a": enum[0], "s": [{"e": [{k: p["enum"][0] for k, p in ev["properties"].items()}]}]}


def mock_model():
    return xenv.client.MockModel(mock_responder)


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def decoding_mock(guess: bool = False, cost: float = 0.0):
    """Test double that really reads the community codes: a clear level-0 message is answered correctly,
    a masked one abstains (or, with guess=True, commits to its first consistent meaning); anything else
    gets a fixed legal two-event answer. Fills the form through Phase 2's own field descriptions."""
    desc_to_field = {d: f for f, d in render.FIELD_DESCRIPTIONS[LANG].items()}
    v = render.VOCAB[LANG]
    word = {"actor_colour": v["colour"], "patient_colour": v["colour"], "actor_shape": v["shape"],
            "patient_shape": v["shape"], "relation": v["relation"], "modifier": v["modifier"]}

    def fill(schema, scene: Scene):
        props = schema["properties"]["s"]["items"]["properties"]["e"]["items"]["properties"]
        steps = []
        for step in scene.steps:
            evs = []
            for e in step:
                val = {"actor_colour": e.actor[0], "actor_shape": e.actor[1], "relation": e.relation,
                       "patient_colour": e.patient[0], "patient_shape": e.patient[1], "modifier": e.modifier}
                evs.append({k: word[desc_to_field[p["description"]]][val[desc_to_field[p["description"]]]] for k, p in props.items()})
            steps.append({"e": evs})
        return {"a": schema["properties"]["a"]["enum"][0], "s": steps}

    def responder(purpose, system, user, schema):
        if purpose in ("propose", "successor", "send", "reflect"):
            return mock_responder(purpose, system, user, schema)
        msg = re.findall(r"«([^»]*)»", user)[-1]
        for cid in ENCODERS:
            fits = consistent(cid, msg) if len(msg) == 5 else []
            if len(fits) == 1:
                return fill(schema, fits[0])
            if len(fits) > 1:
                return fill(schema, fits[0]) if guess else {"a": schema["properties"]["a"]["enum"][1], "s": []}
        two = make_scene([[Event(("red", "star"), "push", ("blue", "circle"))], [Event(("blue", "circle"), "pull", ("green", "square"))]])
        return fill(schema, two)

    return xenv.client.MockModel(responder, cost_per_call=cost)
