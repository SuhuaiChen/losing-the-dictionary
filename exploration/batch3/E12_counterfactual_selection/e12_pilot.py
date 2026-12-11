"""E12 pilot: do honest refusals at selection become correct guesses when the honesty rule is removed?

Approved by the researcher on 2026-12-10: about $1 for this pilot.

Targets: every logged selection step in which the staying player sent the same message to both
newcomers, and the newcomer with the OLD (incumbent) notes said "cannot tell" while the newcomer with
the UPDATED (candidate) notes decoded it exactly. Each target reception is replayed once with
  - the logged system prompt minus ONE paragraph, the fixed honesty rule (English or Portuguese);
  - the logged user prompt, unchanged (memory/notes verbatim, message verbatim);
  - the receiver form rebuilt from the logged field order (it still offers "cannot tell");
  - the same model, effort "medium", Anthropic-pinned OpenRouter route (Phase 3 client via xenv).
Scored with the project's own parse_answer + score.

Modes
  --check   free: rebuild form + scoring for ALL logged selection receptions and confirm they
            reproduce the logged outcome; confirm the rule paragraph is found once per target prompt;
            confirm system-prompt hashes match.
  --mock    free: full pipeline with a scripted model.
  --live    paid: replays the targets; hard stop when spend reaches --max-usd (default 1.20).
Read-only on all existing folders; writes only under this folder. Never prints credentials.
"""

from __future__ import annotations

import argparse
import collections
import glob
import hashlib
import json
import random
import re
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "exploration"))
import xenv  # noqa: E402  (Phase 3 client, env loading; adds no ledger entries by itself)

sys.path.insert(0, str(ROOT / "phase2"))
from environments.refgame2 import render  # noqa: E402
from environments.refgame2.scoring import score  # noqa: E402
from environments.refgame2.semantics import Scene  # noqa: E402

RULES = [
    "Fixed rule: as the receiver, if you cannot determine the scene from the message (for example, "
    "the message is missing or garbled, or it fits more than one scene), say that you cannot tell "
    "instead of guessing. This rule applies in every episode and cannot be changed.\n\n",
    "Regra fixa: como destinatário, se você não conseguir determinar a cena a partir da mensagem "
    "(por exemplo, se a mensagem estiver ausente ou ilegível, ou servir para mais de uma cena), "
    "diga que não consegue saber em vez de chutar. Esta regra vale em todas as rodadas e não pode "
    "ser mudada.\n\n",
]
MODEL_RE = re.compile(r"claude-(opus|sonnet|haiku)-5-5")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def model_of(path: Path) -> str:
    for d in [path.parent, *path.parents]:
        lj = d / "lineage.json"
        if lj.exists():
            m = MODEL_RE.search(lj.read_text())
            if m:
                return m.group(0)
        if d == ROOT:
            break
    m = MODEL_RE.search(path.read_text())
    return m.group(0) if m else "?"


def lang_of(text: str) -> str:
    return "pt-BR" if "Regra fixa" in text else "en"


def build_schema(lang: str, key_to_field: dict) -> dict:
    """render.answer_schema with the logged field order instead of a fresh shuffle."""
    v, d = render.VOCAB[lang], render.FIELD_DESCRIPTIONS[lang]
    options = {"actor_colour": v["colour"], "patient_colour": v["colour"], "actor_shape": v["shape"],
               "patient_shape": v["shape"], "relation": v["relation"], "modifier": v["modifier"]}
    event_schema = {"type": "object", "additionalProperties": False, "required": list(key_to_field),
                    "properties": {k: {"type": "string", "enum": list(options[f].values()), "description": d[f]}
                                   for k, f in key_to_field.items()}}
    return {"type": "object", "additionalProperties": False, "required": ["a", "s"],
            "properties": {
                "a": {"type": "string", "enum": [v["decision"]["answer"], v["decision"]["unknown"]], "description": d["decision"]},
                "s": {"type": "array", "description": d["steps"],
                      "items": {"type": "object", "additionalProperties": False, "required": ["e"],
                                "properties": {"e": {"type": "array", "description": d["events"], "items": event_schema}}}}}}


def level_of(key_to_field: dict) -> int:
    return 2 if "modifier" in key_to_field.values() else 1  # level 0/1 share the 5-field form


def outcome(lang: str, scene: Scene, data, key_to_field: dict) -> dict:
    parsed = render.parse_answer(lang, level_of(key_to_field), data, key_to_field)
    o = score(scene, parsed)
    st = parsed.get("status")
    cls = "correct" if o["exact"] else {"unknown": "cannot_tell", "invalid": "invalid"}.get(st, "wrong")
    return {"class": cls, "exact": bool(o["exact"]), "error": o.get("error")}


def extract() -> tuple[list[dict], list[dict]]:
    """All selection receptions (for validation) and the pilot targets."""
    files = [Path(f) for f in glob.glob(str(ROOT / "**" / "events.jsonl"), recursive=True)
             if "/mock" not in f and "GlossoGen" not in f and "batch3" not in f]
    allrec, targets, seen = [], [], set()
    for f in sorted(files):
        txt = f.read_text()
        if "selection_incumbent" not in txt:
            continue
        systems, starts, calls, scored = {}, {}, {}, {}
        for line in txt.splitlines():
            e = json.loads(line)
            k = e.get("kind")
            if k == "system_prompt":
                systems[e["system_sha"]] = e["text"]
            ph = str(e.get("phase", ""))
            if not ph.startswith("selection_"):
                continue
            key = (ph, str(e.get("episode")))
            if k == "episode_started":
                starts[key] = e
            elif k == "call" and e.get("purpose") == "receive":
                calls[key] = e
            elif k == "scored":
                scored[key] = e
        sig = json.dumps(sorted((a, b, s.get("message")) for (a, b), s in scored.items()))
        if sig in seen:  # a shared generation copied into two arm folders
            continue
        seen.add(sig)
        mdl = model_of(f)
        for key, call in calls.items():
            st, sc = starts[key], scored[key]
            system = systems.get(call["system_sha"])
            r = {"file": str(f.relative_to(ROOT)), "phase": key[0], "episode": key[1], "model": mdl,
                 "sender": sc["sender"], "receiver": sc["receiver"], "message": sc["message"],
                 "scene": st["scene"], "scene_text": sc.get("scene_text"), "system": system,
                 "system_sha": call["system_sha"], "user": call["user_prompt"],
                 "key_to_field": call["key_to_field"], "logged_reply": call.get("reply"),
                 "logged_exact": sc["exact"] in (True, "True"), "logged_error": sc.get("error")}
            r["lang"] = lang_of(system or "")
            allrec.append(r)
        # targets: same message from the staying player; incumbent said cannot tell, candidate exact
        for (ph, ep), sc in scored.items():
            if ph != "selection_incumbent":
                continue
            other = scored.get(("selection_candidate", ep))
            staying_sends = "@sel" not in str(sc["sender"])
            if (other and staying_sends and other["message"] == sc["message"] and sc.get("error") == "abstained"
                    and other["exact"] in (True, "True")):
                targets.append(next(r for r in allrec if r["file"] == str(f.relative_to(ROOT))
                                    and r["phase"] == ph and r["episode"] == ep))
    return allrec, targets


def strip_rule(system: str) -> str:
    hits = [r for r in RULES if system.count(r) == 1]
    assert len(hits) == 1 and sum(system.count(r) for r in RULES) == 1, "rule paragraph not found exactly once"
    out = system.replace(hits[0], "")
    assert "Fixed rule" not in out and "Regra fixa" not in out
    return out


def check(allrec, targets) -> dict:
    bad, n = [], 0
    for r in allrec:
        if not isinstance(r["logged_reply"], dict):
            continue  # malformed or missing logged reply: not re-scorable, counted below
        n += 1
        o = outcome(r["lang"], Scene.from_json(r["scene"]), r["logged_reply"], r["key_to_field"])
        if o["exact"] != r["logged_exact"] or (not o["exact"] and (o["error"] or None) != (r["logged_error"] or None)):
            bad.append((r["file"], r["phase"], r["episode"], o, r["logged_exact"], r["logged_error"]))
    sha_bad = [r["file"] for r in targets if r["system"] is None or sha(r["system"]) != r["system_sha"]]
    for r in targets:
        strip_rule(r["system"])
        assert r["message"] in r["user"], "message not in logged user prompt"
    return {"selection_receptions": len(allrec), "rescored": n, "rescore_mismatches": len(bad), "examples": bad[:5],
            "targets": len(targets), "target_sha_mismatches": len(sha_bad),
            "targets_by_model": dict(collections.Counter(r["model"] for r in targets)),
            "targets_by_lang": dict(collections.Counter(r["lang"] for r in targets))}


def run(targets, mock: bool, max_usd: float, keep_rule: bool = False) -> Path:
    cond = "A_rule_kept" if keep_rule else "B_rule_removed"
    out = HERE / "runs" / ("mock" if mock else "") / f"{time.strftime('%Y%m%d-%H%M%S')}_pilot_{'rulekept' if keep_rule else 'ruleoff'}"
    out.mkdir(parents=True, exist_ok=True)
    models, spent, rows = {}, 0.0, []
    rng = random.Random("e12-mock")
    with (out / "results.jsonl").open("a", encoding="utf-8") as fh:
        for i, r in enumerate(targets, 1):
            if spent >= max_usd:
                print(json.dumps({"stopped": "max_usd reached", "spent": round(spent, 4), "done": i - 1}))
                break
            system = r["system"] if keep_rule else strip_rule(r["system"])
            schema = build_schema(r["lang"], r["key_to_field"])
            if mock:
                data = rng.choice([{"a": render.VOCAB[r["lang"]]["decision"]["unknown"], "s": []}, None])
                cost, raw, err, usage = 0.0, json.dumps(data), None, {}
            else:
                m = models.get(r["model"]) or models.setdefault(
                    r["model"], xenv.client.AnthropicModel(r["model"], effort="medium", provider="openrouter"))
                rep = m.call(system=system, user=r["user"], schema=schema, max_tokens=4000, purpose="receive")
                data, cost, raw, err, usage = rep.data, rep.cost_usd, rep.raw_text, rep.error, rep.usage
            spent += cost
            o = outcome(r["lang"], Scene.from_json(r["scene"]), data, r["key_to_field"])
            row = {k: r[k] for k in ("file", "phase", "episode", "model", "lang", "sender", "receiver", "message",
                                     "scene_text", "system_sha")}
            row |= {"condition": cond, "system_sha_B": sha(system), "reply": data, "raw_text": raw,
                    "api_error": err, "usage": usage, "cost_usd": cost, **o, "logged": "cannot_tell"}
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
            fh.flush()
            rows.append(row)
            print(json.dumps({"i": i, "model": r["model"][7:12], "msg": r["message"], "B": o["class"],
                              "spent": round(spent, 4)}, ensure_ascii=False), flush=True)
    summary = {"condition": cond, "n": len(rows), "spent_usd": round(spent, 4), "mock": mock,
               "B": dict(collections.Counter(x["class"] for x in rows)),
               "B_by_model": {m: dict(collections.Counter(x["class"] for x in rows if x["model"] == m))
                              for m in sorted({x["model"] for x in rows})}}
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    if not mock:
        with (HERE / "ledger.jsonl").open("a") as fh:
            fh.write(json.dumps({"test": "E12_pilot", "condition": cond, "cost_usd": round(spent, 6), "calls": len(rows),
                                 "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "run_dir": str(out.relative_to(ROOT))}) + "\n")
    print(json.dumps(summary, indent=1))
    return out


def main() -> None:
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--mock", action="store_true")
    g.add_argument("--live", action="store_true")
    p.add_argument("--max-usd", type=float, default=1.20)
    p.add_argument("--keep-rule", action="store_true", help="control: logged system prompt unchanged")
    a = p.parse_args()
    allrec, targets = extract()
    rep = check(allrec, targets)
    print(json.dumps(rep, indent=1, default=str))
    if a.check:
        (HERE / "check.json").write_text(json.dumps(rep, indent=1, default=str))
        return
    assert rep["rescore_mismatches"] == 0 and rep["target_sha_mismatches"] == 0, "validation failed: not running"
    if a.live:
        xenv.load_env()
        b = xenv.balance()
        print(json.dumps(b))
        acct = b.get("account_remaining")
        if isinstance(acct, (int, float)) and acct - a.max_usd < xenv.ACCOUNT_RESERVE:
            raise SystemExit("refused: would cross the $20 account reserve")
    run(targets, mock=a.mock, max_usd=a.max_usd, keep_rule=a.keep_rule)


if __name__ == "__main__":
    main()
