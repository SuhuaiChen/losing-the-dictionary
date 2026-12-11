"""Gate 2A checks (phase_2.md 13, Gate 2A): competence at a generous budget, then pressure at
restricted budgets. Stage 2A, capped at $10 in the ledger.

competence  fresh players, one frozen episode per scene, a generous byte limit, no memory and
            no practice. Messages are natural language: the first-message rule requires the
            working language. Target: >= 90% exact at every level.
pressure    one-generation lineages (arm A, schedule [L]): practice with feedback and notes,
            then the frozen audit, at a restricted byte limit. Looks for room to improve
            (neither ceiling nor universal failure) at a richer level.

Calibration scenes come from block seeds 9001+ (competence) and 9101+ (pressure), never used
by the main study; the main study draws its seeds from 101 upward.

Usage (from GlossoGen/, which has the SDK and the .env with the API key):
  VIRTUAL_ENV= uv run --no-sync python ../phase2/scripts/calibrate_2a.py competence --lang en --n 6 --budget 600 --max-usd 1.5
  VIRTUAL_ENV= uv run --no-sync python ../phase2/scripts/calibrate_2a.py pressure --lang en --level 2 --budgets 0:12,1:24,2:36 --max-usd 1.5
  add --mock to check the plumbing offline (no API calls, nothing recorded in the ledger)
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE2 = HERE.parent
sys.path.insert(0, str(PHASE2))
sys.path.insert(0, str(HERE))

import ledger  # noqa: E402
from environments.refgame2 import datasets, render  # noqa: E402
from lineage.client import AnthropicModel, MockModel  # noqa: E402
from lineage.controller import Lineage, LineageConfig  # noqa: E402
from lineage.play import Caller, Caps, GameSettings, GuardStop, Speaker, play_episode  # noqa: E402
from prompts.texts import PROMPTS_VERSION  # noqa: E402

RUNS = PHASE2 / "runs" / "calibration"
CURRENT: dict = {}  # the live Caller, so the ledger records real spend even if a run crashes


def mock_responder(purpose, system, user, schema):
    if purpose == "send":
        return {"message": user.split("\n")[-3][:200]}
    if purpose == "receive":
        return {"a": schema["properties"]["a"]["enum"][1], "s": []}
    if purpose == "reflect":
        return {k: "" for k in schema["properties"]}
    return None


def competence(a, model, run_dir: Path) -> dict:
    run_dir.mkdir(parents=True, exist_ok=True)
    log_path = run_dir / "events.jsonl"

    def log(kind, **data):
        with log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "kind": kind, **data}, ensure_ascii=False, default=str) + "\n")

    call = Caller(model, log, a.max_usd)
    CURRENT["caller"] = call
    sizes = datasets.Sizes(cold_start=0, adaptation_pairs=0, adaptation_retention=0, selection_current=0,
                           selection_retention=0, audit_retention=0, audit_novel=a.n, audit_common=0)
    block = datasets.build_block(9001, [0, 1, 2], sizes)
    log("competence_started", lang=a.lang, budget=a.budget, n=a.n, model=model.settings(), prompts=PROMPTS_VERSION,
        render=render.RENDER_VERSION, dataset_hashes=block["hashes"])
    out = {}
    stopped = None
    try:
        for gen in block["generations"]:
            level = gen["level"]
            gs = GameSettings(a.lang, level, {0: a.budget, 1: a.budget, 2: a.budget}, Caps(), discussion=False)
            recs = []
            for i, item in enumerate(gen["partitions"]["audit_novel"]):
                snd = Speaker("A" if i % 2 == 0 else "B", f"fresh{level}-{i}s", a.lang)
                rcv = Speaker("B" if i % 2 == 0 else "A", f"fresh{level}-{i}r", a.lang)
                recs.append(play_episode(call, log, gs, snd, rcv, 1, item, f"competence_L{level}",
                                         f"9001/competence/{level}/{i}", practice=False))
            byts = [r["measures"]["bytes"] for r in recs if r.get("measures")]
            out[level] = {"n": len(recs), "exact": sum(r["exact"] for r in recs),
                          "errors": {e: sum(r["error"] == e for r in recs) for e in {r["error"] for r in recs if r["error"]}},
                          "median_bytes": statistics.median(byts) if byts else None, "bytes": byts}
    except GuardStop as exc:
        stopped = str(exc)
    summary = {"mode": "competence", "lang": a.lang, "budget": a.budget, "levels": out, "spent_usd": round(call.spent, 5),
               "calls": call.calls, "stopped": stopped}
    (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    return summary


def pressure(a, model, run_dir: Path) -> dict:
    budgets = {int(k): int(v) for k, v in (x.split(":") for x in a.budgets.split(","))}
    sizes = datasets.Sizes(cold_start=0, adaptation_pairs=a.pairs, adaptation_retention=2 if a.level > 0 else 0,
                           selection_current=0, selection_retention=0, audit_retention=2 if a.level > 0 else 0,
                           audit_novel=4, audit_common=2)
    cfg = LineageConfig(block_seed=a.seed, arm="A", lang=a.lang, schedule=[a.level], budgets=budgets, sizes=sizes,
                        probes=(), max_usd=a.max_usd, discussion=a.notes == "on",
                        caps=Caps(note=min(300, a.note_total), note_total=a.note_total))
    lin = Lineage(cfg, model, run_dir)
    CURRENT["caller"] = lin.caller
    out = lin.run()
    out["generation"] = json.loads((run_dir / "g0" / "done.json").read_text()) if (run_dir / "g0" / "done.json").exists() else None
    out.update(mode="pressure", lang=a.lang, level=a.level, budgets=budgets, notes=a.notes)
    (run_dir / "summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["competence", "pressure"])
    p.add_argument("--lang", required=True, choices=["en", "pt-BR"])
    p.add_argument("--n", type=int, default=6, help="competence: scenes per level")
    p.add_argument("--budget", type=int, default=600, help="competence: the generous byte limit")
    p.add_argument("--level", type=int, default=2, help="pressure: the level played")
    p.add_argument("--budgets", default="0:12,1:24,2:36", help="pressure: level:bytes,...")
    p.add_argument("--pairs", type=int, default=4, help="pressure: practice minimal pairs")
    p.add_argument("--seed", type=int, default=9101, help="pressure: calibration block seed")
    p.add_argument("--note-total", type=int, default=3000, help="pressure: note bytes per generation (both players)")
    p.add_argument("--notes", default="on", choices=["on", "off"], help="pressure: post-episode notes between players")
    p.add_argument("--label", default="")
    p.add_argument("--max-usd", type=float, required=True)
    p.add_argument("--effort", default="medium")
    p.add_argument("--provider", default="openrouter", choices=["openrouter", "anthropic"])
    p.add_argument("--mock", action="store_true")
    a = p.parse_args()

    if a.mock:
        model = MockModel(mock_responder)
    else:
        from dotenv import load_dotenv  # noqa: PLC0415

        load_dotenv(PHASE2.parent / "GlossoGen" / ".env")
        ledger.check("2A", a.max_usd)
        model = AnthropicModel("claude-opus-5-5", effort=a.effort, provider=a.provider)
    tag = a.label or (f"{a.mode}_{a.lang}" + (f"_L{a.level}_{a.budgets.replace(':', '-').replace(',', '_')}_notes{a.notes}{a.note_total if a.notes == 'on' and a.note_total != 3000 else ''}" if a.mode == "pressure" else f"_b{a.budget}"))
    run_dir = RUNS / ("mock" if a.mock else "") / f"{time.strftime('%Y%m%d-%H%M%S')}_{tag}"
    print(f"[2A] {a.mode} -> {run_dir}; stage 2A spent ${ledger.spent('2A'):.3f}", flush=True)
    summary = None
    try:
        summary = competence(a, model, run_dir) if a.mode == "competence" else pressure(a, model, run_dir)
    finally:
        caller = CURRENT.get("caller")
        if not a.mock and caller is not None:
            ledger.record("2A", tag, caller.spent, run_dir=str(run_dir.relative_to(PHASE2)), calls=caller.calls,
                          model="claude-opus-5-5", effort=a.effort, provider=a.provider, crashed=summary is None)
    print(json.dumps({k: v for k, v in summary.items() if k != "generation"}, ensure_ascii=False, indent=1))
    if summary.get("generation"):
        print(json.dumps(summary["generation"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
