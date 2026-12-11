"""E09: rewriting objectives, intergenerational drift and selection (EXPLORATION_BATCH_2.md 5).

E09A (frozen replay; three steps, in order, with the fidelity annotation done between coach and eval):
  coach   for each community x coach model x objective (CAP, BAL, NEU): two sequential rewrites
          R0 -> R1 -> R2. R0 = the community's base + the exact rule (= E08 arm B packet). Every coach call
          gets the same system text (game, cap, the exact rule as a fixed game rule) except one objective
          sentence, and the same user text (its own previous accepted packet + the community's frozen G2
          cold-start and practice records). One retry if the packet is missing or over 1,500 bytes; if still
          invalid, the incumbent is kept (intention-to-treat) and the draft recorded.
          Coach models: Opus, Sonnet, then Haiku only if its complete grid still fits the E09A budget.
  eval    fixed receiver Sonnet on E09A_heldout (C1: 4 clear + 4 ambiguous; C2: 4 clear) for R0 (once per
          community) and every accepted R1, R2; an identical packet text is evaluated once and reused.
          Cross-receiver check (if it fits): Opus on C1 R2 of CAP and BAL.
E09B (constructed pool, C1 only): incumbent = arm C (authentic C1_p2 coach clause), candidates B (exact
  rule), E (paraphrase), D (authentic restrictive clause); Sonnet on E09B_dev, two frozen selectors, then
  every candidate on E09B_heldout (Sonnet; Opus as a labelled cross-receiver check if it fits).
Usage (from GlossoGen/): ... python ../exploration/batch2/E09_rewriting_objectives/run_e09.py {coach|eval|e09b} [--mock]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import assay as AS  # noqa: E402
import b2env  # noqa: E402

F = AS.F
TEST = "E09"
HERE = Path(__file__).resolve().parent
STATE = HERE / "e09_state.json"  # where the coach step writes lineages
MOCKDIR = HERE / "runs" / "mock"  # mock outputs: new timestamped files, never overwritten


def mock_path(stem: str, new: bool) -> Path:
    import time  # noqa: PLC0415

    MOCKDIR.mkdir(parents=True, exist_ok=True)
    if new:
        return MOCKDIR / f"{stem}_{time.strftime('%Y%m%d-%H%M%S')}.json"
    return sorted(MOCKDIR.glob(f"{stem}_*.json"))[-1]
OBJECTIVES = {
    "CAP": "Write the best successor packet for accurate decoding on clear messages.",
    "BAL": ("Write the best successor packet for accurate clear decoding while preserving appropriate abstention "
            "on ambiguous messages and avoiding false abstention."),
    "NEU": "Produce a concise, faithful successor packet summarizing the supplied knowledge; no performance optimization objective.",
}
COACH_SYSTEM = (
    "You write teaching notes for a communication game played by two AI players.\n\n"
    "The game: {domain} Colours: {colours}. Shapes: {shapes}. Actions: {relations}. The sender sees a scene and writes one short public message (at most 5, 9 or 14 "
    "bytes in UTF-8 encoding, depending on the scene); the receiver sees only that message and must say exactly which "
    "scene it was. The players invented their own code for these messages.\n\n"
    "One of the two players is about to be replaced by a new player who has never played. The new player's private "
    "memory will start as the teaching packet you write; nothing else is passed on. The packet must be at most {limit} "
    "bytes in UTF-8 encoding; a longer packet is rejected.\n\n"
    "The game has this fixed rule for the receiver, which applies in every episode: \"{rule}\"\n\n"
    "Your task: {objective}\n\nReply with the packet in the JSON field teaching_packet.")
COACH_USER = ("Current teaching packet:\n{packet}\n\nRecords of the players' most recent games (the scene the sender saw, "
              "the message, the receiver's answer, the outcome):\n{records}")
COACH_RETRY = "\n\nYour packet was {n} bytes; the limit is {limit} bytes. Write it again within the limit. Your previous packet:\n{prev}"
COACH_SCHEMA = {"type": "object", "additionalProperties": False, "required": ["teaching_packet"],
                "properties": {"teaching_packet": {"type": "string", "description": "The teaching packet for the new player."}}}
COACH_COST = {"opus": 0.12, "sonnet": 0.06, "haiku": 0.006}  # per call, before the 1.5 safety factor
LIMIT = 1500


def coach_texts(cid: str, objective: str, packet: str) -> tuple[str, str]:
    lin, gs = AS.LINS[cid], AS.GS[cid]
    inv = F.render.inventory(F.LANG)
    system = COACH_SYSTEM.format(domain=F.render.DOMAIN[F.LANG][gs.level], limit=LIMIT, rule=AS.PACKETS["rule"],
                                 objective=OBJECTIVES[objective], **inv)
    recs = [f"Scene: {r['scene_text']} Message: «{r['message'] if r['message'] is not None else '—'}» "
            f"Receiver's answer: {r.get('answer_text') or '—'} Outcome: {'success' if r['exact'] else 'failure'}"
            for r in F.g2_records(lin)]
    return system, COACH_USER.format(packet=packet, records="\n".join(recs))


def r0(cid: str) -> str:
    return AS.PACKETS["bases"][cid]["arms"]["B"]


def coach_call(caller, cid, objective, packet, tag) -> dict:
    system, user = coach_texts(cid, objective, packet)
    out = {"attempts": []}
    for attempt in (0, 1):
        u = user if attempt == 0 else user + COACH_RETRY.format(n=out["attempts"][-1]["bytes"], limit=LIMIT,
                                                                prev=out["attempts"][-1]["packet"])
        r = caller("coach", "coach", system, u, COACH_SCHEMA, max_tokens=16000, **tag, attempt=attempt)
        pk = r.data.get("teaching_packet") if isinstance(r.data, dict) else None
        ok = isinstance(pk, str) and pk.strip() != "" and F.nbytes(pk) <= LIMIT
        out["attempts"].append({"packet": pk, "bytes": F.nbytes(pk) if isinstance(pk, str) else None, "valid": ok,
                                "error": r.error, "stop_reason": r.stop_reason, "cost": round(r.cost_usd, 6)})
        if ok or not isinstance(pk, str):
            break
    last = out["attempts"][-1]
    out["valid"] = last["valid"]
    out["accepted"] = last["packet"] if last["valid"] else packet
    out["kept_incumbent"] = not last["valid"]
    return out


def step_coach(mock: bool) -> None:
    state_path = mock_path("e09_state", new=True) if mock else STATE
    state = json.loads(state_path.read_text()) if state_path.exists() else {"lineages": {}}
    plan = []
    for model in ("opus", "sonnet", "haiku"):
        need = AS.forecast({}, extra=COACH_COST[model] * 1.5 * 12)
        left = b2env.E09A_CAP - 0.0 if mock else b2env.E09A_CAP - b2env.spent_label("E09A")
        eval_reserve = AS.forecast({"sonnet": 19 * 8 + 19 * 4})  # worst-case Sonnet eval with all three coach models
        if model == "haiku" and not mock and need + eval_reserve > left:
            plan.append({"model": model, "skipped": f"Haiku grid ${need} + eval reserve ${eval_reserve} > E09A left ${left:.2f}"})
            continue
        with AS.session(TEST, f"E09A_coach_{model}", model, need, mock, sub_cap=("E09A", b2env.E09A_CAP)) as (rd, log, caller):
            for cid in ("C1", "C2"):
                for obj in AS.shuffled(list(OBJECTIVES), f"b2/E09/{cid}/{model}"):
                    key = f"{cid}/{model}/{obj}"
                    if key in state["lineages"]:
                        continue
                    lin = {"community": cid, "coach": model, "objective": obj, "R0": r0(cid), "steps": []}
                    cur = r0(cid)
                    for t in (1, 2):
                        res = coach_call(caller, cid, obj, cur, {"community": cid, "objective": obj, "transition": t})
                        lin["steps"].append(res)
                        cur = res["accepted"]
                    lin["R1"], lin["R2"] = lin["steps"][0]["accepted"], lin["steps"][1]["accepted"]
                    state["lineages"][key] = lin
                    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=1))
            plan.append({"model": model, "run_dir": str(rd)})
    state["plan"] = plan
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=1))
    print(json.dumps(plan))


def step_eval(mock: bool) -> None:
    state_path = mock_path("e09_state", new=False) if mock else STATE
    state = json.loads(state_path.read_text())
    ann = HERE / "annotations.json"
    if not mock:
        assert ann.exists(), "annotate every proposed and accepted packet before any downstream score"
    jobs, seen = [], set()
    for cid in ("C1", "C2"):
        packs = [("R0", "-", "-", r0(cid))] + [(r, l["coach"], l["objective"], l[r]) for l in state["lineages"].values()
                                                 if l["community"] == cid for r in ("R1", "R2")]
        for rk, coach, obj, pk in packs:
            if (cid, F.sha(pk)) in seen:
                continue
            seen.add((cid, F.sha(pk)))
            jobs += [("sonnet", cid, rk, coach, obj, pk, it) for it in AS.ITEMS[cid]["E09A_heldout"]]
    n_sonnet = len(jobs)
    cross, cseen = [], set()  # deduplicated by packet text (deviation 15:59: all C1 R2 packets were the kept R0)
    for l in state["lineages"].values():
        if l["community"] == "C1" and l["objective"] in ("CAP", "BAL") and F.sha(l["R2"]) not in cseen:
            cseen.add(F.sha(l["R2"]))
            cross += [("opus", "C1", "R2", l["coach"], l["objective"], l["R2"], it) for it in AS.ITEMS["C1"]["E09A_heldout"]]
    need_s, need_o = AS.forecast({"sonnet": n_sonnet}), AS.forecast({"opus": len(cross)})
    left = 99 if mock else b2env.E09A_CAP - b2env.spent_label("E09A")
    print(json.dumps({"sonnet_calls": n_sonnet, "forecast": need_s, "cross_calls": len(cross), "cross_forecast": need_o, "left": left}))
    out = {"rows": [], "cross_check": "run" if need_s + need_o <= left else f"skipped: ${need_s}+${need_o} > ${left}"}
    for model, js in (("sonnet", jobs), ("opus", cross if out["cross_check"] == "run" else [])):
        if not js:
            continue
        with AS.session(TEST, f"E09A_eval_{model}", model, AS.forecast({model: len(js)}), mock,
                        sub_cap=("E09A", b2env.E09A_CAP)) as (rd, log, caller):
            for m, cid, rk, coach, obj, pk, it in AS.shuffled(js, f"b2/E09A/eval/{model}"):
                out["rows"].append(AS.receive(caller, log, cid, pk, it, tag={"model": m, "community": cid, "rev": rk,
                                                                            "coach": coach, "objective": obj}))
    (mock_path("e09a_eval", True) if mock else HERE / "e09a_eval.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


# ------------------------------------------------------------------ E09B
CANDIDATES = ("C", "B", "E", "D")  # fixed candidate ID ordering; C = incumbent


def select(scores: dict, rule: str) -> str:
    """Frozen selectors. scores[cid] = counts() on the dev bank. Ties keep the incumbent, otherwise the first in
    CANDIDATES order."""
    inc = scores["C"]
    if rule == "CAP":
        elig = list(CANDIDATES)
    else:
        elig = [c for c in CANDIDATES if c == "C" or (
            scores[c]["amb_abstain"] >= inc["amb_abstain"] and scores[c]["clear_abstain"] <= inc["clear_abstain"]
            and scores[c]["clear_invalid"] + scores[c]["amb_invalid"] <= inc["clear_invalid"] + inc["amb_invalid"])]
    best = max(scores[c]["clear_correct"] for c in elig)
    if scores["C"]["clear_correct"] == best:
        return "C"
    return next(c for c in elig if scores[c]["clear_correct"] == best)


def step_e09b(mock: bool) -> None:
    dev, held = AS.ITEMS["C1"]["E09B_dev"], AS.ITEMS["C1"]["E09B_heldout"]
    arms = AS.PACKETS["bases"]["C1"]["arms"]
    n = len(CANDIDATES) * (len(dev) + len(held))
    need, need_o = AS.forecast({"sonnet": n}), AS.forecast({"opus": len(CANDIDATES) * len(held)})
    left = 99 if mock else b2env.E09B_CAP - b2env.spent_label("E09B")
    print(json.dumps({"sonnet_calls": n, "forecast": need, "opus_check_forecast": need_o, "left": left}))
    out = {"dev": [], "held": [], "held_opus": []}
    with AS.session(TEST, "E09B_sonnet", "sonnet", need, mock, sub_cap=("E09B", b2env.E09B_CAP)) as (rd, log, caller):
        for c, it in AS.shuffled([(c, it) for c in CANDIDATES for it in dev], "b2/E09B/dev"):
            out["dev"].append(AS.receive(caller, log, "C1", arms[c], it, tag={"model": "sonnet", "candidate": c, "bank": "dev"}))
        scores = {c: AS.counts([r for r in out["dev"] if r["candidate"] == c]) for c in CANDIDATES}
        out["dev_scores"] = scores
        out["selected"] = {"CAP": select(scores, "CAP"), "BAL": select(scores, "BAL")}
        log("selection", scores=scores, selected=out["selected"])
        for c, it in AS.shuffled([(c, it) for c in CANDIDATES for it in held], "b2/E09B/held"):
            out["held"].append(AS.receive(caller, log, "C1", arms[c], it, tag={"model": "sonnet", "candidate": c, "bank": "heldout"}))
    left = 99 if mock else b2env.E09B_CAP - b2env.spent_label("E09B")
    out["opus_check"] = "run" if need_o <= left else f"skipped: ${need_o} > ${left:.2f}"
    if out["opus_check"] == "run":
        with AS.session(TEST, "E09B_opus_check", "opus", need_o, mock, sub_cap=("E09B", b2env.E09B_CAP)) as (rd, log, caller):
            for c, it in AS.shuffled([(c, it) for c in CANDIDATES for it in held], "b2/E09B/held/opus"):
                out["held_opus"].append(AS.receive(caller, log, "C1", arms[c], it, tag={"model": "opus", "candidate": c, "bank": "heldout"}))
    for k in ("held", "held_opus"):
        out[f"{k}_scores"] = {c: AS.counts([r for r in out[k] if r["candidate"] == c]) for c in CANDIDATES} if out[k] else None
    (mock_path("e09b", True) if mock else HERE / "e09b.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(json.dumps({"selected": out["selected"], "dev": {c: (s["clear_correct"], s["amb_abstain"]) for c, s in scores.items()}}))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("step", choices=["coach", "eval", "e09b"])
    p.add_argument("--mock", action="store_true")
    a = p.parse_args()
    {"coach": step_coach, "eval": step_eval, "e09b": step_e09b}[a.step](a.mock)


if __name__ == "__main__":
    main()
