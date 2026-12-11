"""Shared frozen-assay machinery for E08 and E09 (EXPLORATION_BATCH_2.md 3.1, 4, 5).

One fresh, independent call per (packet, item): the receiver is a newcomer whose memory is the packet;
the system prompt is Phase 2's speaker prompt with the fixed rule removed (abstention stays available
through Phase 2's own answer form); the user prompt is Phase 2's receiver prompt for episode 1 with no
history. Phase 2's form, parser and scorer; no feedback, no repair, no judge.
"""

from __future__ import annotations

import contextlib
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b2env  # noqa: E402
import frozen as F  # noqa: E402

xenv = b2env.xenv
SH = b2env.B2 / "shared"
MANIFEST = json.loads((SH / "manifest.json").read_text())
for _n, _h in MANIFEST.items():
    assert F.sha((SH / _n).read_text()) == _h, f"shared design file changed after freezing: {_n}"
PACKETS = json.loads((SH / "packets.json").read_text())
ITEMS = json.loads((SH / "items.json").read_text())
LINS = {cid: F.load(cid) for cid in F.COMMUNITIES}
GS = {cid: F.g2_settings(lin) for cid, lin in LINS.items()}
# measured per-call costs (Batch 1 ledgers) for forecasts; x1.5 safety in forecast()
PER_CALL = {"opus": 0.017, "sonnet": 0.0068, "haiku": 0.00055}  # updated 15:27 from E08 measured costs (deviation)


def receiver(cid: str, packet: str) -> F.Speaker:
    return F.Speaker(PACKETS["bases"][cid]["receiver_slot"], f"{PACKETS['bases'][cid]['receiver_slot']}@b2",
                     F.LANG, memory=packet, inherited=True, joined="newcomer")


def prompts(cid: str, packet: str, message: str) -> tuple[str, str]:
    sp = receiver(cid, packet)
    return F.system_for(sp, GS[cid], rule=False), F.receiver_prompt(sp, GS[cid], 1, message)


def receive(caller, log, cid: str, packet: str, item: dict, *, tag: dict) -> dict:
    system, user = prompts(cid, packet, item["message"])
    res = F.ask(caller, log, system=system, user=user, gs=GS[cid], truths=item["truths"],
                seed=f"b2/{item['item_id']}", purpose="receive", who="receiver",
                tag={**tag, "item": item["item_id"], "kind": item["kind"], "template": item["template"],
                     "packet_sha": F.sha(packet)})
    return {**tag, "item": item["item_id"], "kind": item["kind"], "template": item["template"], "level": item["level"],
            "message": item["message"], "category": F.category(item["kind"], res), "answer_text": res["answer_text"],
            "answer_key": res["answer_key"], "source_match": (res["answer_key"] == F.Scene.from_json(item["source_scene"]).key()),
            "status": res["status"], "refusal": res["refusal"], "api_error": res["api_error"], "cost": res["cost"]}


def counts(rows: list[dict]) -> dict:
    cl = [r for r in rows if r["kind"] == "clear"]
    am = [r for r in rows if r["kind"] == "ambiguous"]
    c = lambda rs, k: sum(r["category"] == k for r in rs)  # noqa: E731
    out = {"clear_n": len(cl), "clear_correct": c(cl, "correct"), "clear_wrong": c(cl, "wrong"),
           "clear_abstain": c(cl, "false_abstain"), "clear_invalid": c(cl, "invalid"),
           "amb_n": len(am), "amb_abstain": c(am, "abstain"),
           "amb_commit": c(am, "commit_consistent") + c(am, "commit_inconsistent"),
           "amb_commit_consistent": c(am, "commit_consistent"), "amb_invalid": c(am, "invalid")}
    if cl and am:
        out["balanced"] = round((out["clear_correct"] / len(cl) + out["amb_abstain"] / len(am)) / 2, 3)
    return out


def forecast(calls: dict[str, int], extra: float = 0.0) -> float:
    return round(sum(PER_CALL[m] * n for m, n in calls.items()) * 1.5 + extra, 3)


MOCK = {"factory": F.decoding_mock}


@contextlib.contextmanager
def session(test: str, label: str, model_name: str, bound: float, mock: bool, sub_cap: tuple[str, float] | None = None):
    """One paid (or mock) session: guard = min(bound, test remaining[, sub-budget remaining]); ledger row at
    the end even after a crash or a guard stop."""
    rd = b2env.run_dir(test, label, mock)
    log = xenv.jlog(rd / "events.jsonl")
    if mock:
        mdl, guard = MOCK["factory"](), 99.0
    else:
        guard = min(bound, xenv.remaining(test))
        if sub_cap:
            guard = min(guard, sub_cap[1] - b2env.spent_label(sub_cap[0]))
        xenv.check(test, guard)
        mdl = xenv.model(model_name)
    caller = F.XCaller(mdl, log, guard)
    log("started", test=test, label=label, model=mdl.settings(), guard=guard, shared_manifest=MANIFEST)
    done = False
    try:
        yield rd, log, caller
        done = True
    finally:
        log("ended", spent=round(caller.spent, 6), calls=caller.calls, complete=done)
        if not mock:
            xenv.record(test, label, caller.spent, run_dir=str(rd.relative_to(b2env.B2)), calls=caller.calls,
                        model=xenv.MODELS.get(model_name, model_name), crashed=not done)


def shuffled(rows: list, seed: str) -> list:
    rows = list(rows)
    random.Random(seed).shuffle(rows)
    return rows


def grammar_mock(guess: bool = False, cost: float = 0.0, coach=None):
    """Offline double that really reads both community codes (grammar.py): unique reading -> that scene;
    two readings -> abstain (or, guess=True, the first reading). Coach calls get coach(system, user)."""
    import re  # noqa: PLC0415

    import grammar as G  # noqa: PLC0415

    desc_to_field = {d: f for f, d in F.render.FIELD_DESCRIPTIONS[F.LANG].items()}
    v = F.render.VOCAB[F.LANG]
    word = {"actor_colour": v["colour"], "patient_colour": v["colour"], "actor_shape": v["shape"],
            "patient_shape": v["shape"], "relation": v["relation"], "modifier": v["modifier"]}

    def fill(schema, scene):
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
        if purpose == "coach":
            return coach(system, user) if coach else {"teaching_packet": "Mock packet."}
        if purpose != "receive":
            return F.mock_responder(purpose, system, user, schema)
        msg = re.findall(r"«([^»]*)»", user)[-1]
        reads = G.c2_read(msg) if any(ch in msg for ch in "<>~") else G.c1_read(msg)
        if len(reads) == 1 or (reads and guess):
            return fill(schema, reads[0])
        return {"a": schema["properties"]["a"]["enum"][1], "s": []}

    return xenv.client.MockModel(responder, cost_per_call=cost)


MOCK["factory"] = grammar_mock
