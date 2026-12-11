"""Stage 2E: original (M0) versus evolved (M_g) improver transfer test.
Design, predeclared: design/2026-12-08-2E-transfer-design.md.

One trial = one evolved improver (the final accepted improver of one 2C arm C lineage) on one
transfer seed. Shared experience (a fresh pair, 10 G1 practice games) -> one proposal from each
improver on identical records -> each packet evaluated by a fresh newcomer with a frozen copy of
the remaining player on 12 unseen G1 + 12 unseen G2 scenes (identical scenes, order and seeds).

Usage (from GlossoGen/):
  all four trials in parallel:  caffeinate -i uv run python ../phase2/scripts/run_transfer.py --all
  one trial:                    uv run python ../phase2/scripts/run_transfer.py --trial 201
  offline check:                uv run python ../phase2/scripts/run_transfer.py --trial 201 --mock
"""

import argparse
import copy
import json
import subprocess
import sys
import time
from pathlib import Path

PHASE2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PHASE2))
sys.path.insert(0, str(PHASE2 / "scripts"))

import ledger  # noqa: E402
from environments.refgame2 import datasets  # noqa: E402
from environments.refgame2.semantics import Scene  # noqa: E402
from lineage.client import AnthropicModel, MockModel  # noqa: E402
from lineage.controller import Lineage, LineageConfig, initial_state, other, replaced_slot  # noqa: E402
from lineage.play import GameSettings, Speaker, nbytes, play_episode  # noqa: E402
from prompts.texts import T  # noqa: E402

TRIALS = [201, 202, 203, 204]  # 2C arm C lineage (block seed) whose final improver is tested
TRANSFER_OFFSET = 700  # transfer seed = 900 + (block - 200): 201 -> 901
N_TEST = 12
GUARD = 3.60
LANG = "en"
BUDGETS = {0: 5, 1: 9, 2: 14}
RUNS = PHASE2 / "runs" / "2E"
TRANSFER_DESIGN_VERSION = "p2-transfer-v1"


def evolved_improver(block: int) -> tuple[str, str]:
    d = next((PHASE2 / "runs" / "2C").glob(f"2026*_C_en_s{block}_*"))
    st = json.loads((d / "g2" / "state_after.json").read_text())
    return st["improver"], d.name


def excluded_keys(own_block: dict) -> set[str]:
    keys = datasets.block_keys(own_block)
    for f in [*(PHASE2 / "runs" / "2B").glob("2026*/dataset.json"), *(PHASE2 / "runs" / "2C").glob("2026*/dataset.json")]:
        keys |= datasets.block_keys(json.loads(f.read_text()))
    return keys


def score(recs: list[dict], packet: str, cand: dict | None) -> dict:
    def part(rs):
        ok = [r for r in rs if r["exact"]]
        return {"n": len(rs), "exact": len(ok), "abstained": sum(r["error"] == "abstained" for r in rs),
                "over_budget": sum(bool(r.get("over_budget")) for r in rs),
                "mean_bytes_success": round(sum(r["measures"]["bytes"] for r in ok) / len(ok), 2) if ok else None}
    tests = [r for r in recs if not r["probe"]]
    out = {"total": part(tests), "G1": part([r for r in tests if r["level"] == 1]), "G2": part([r for r in tests if r["level"] == 2]),
           "probe": [{"probe": r["probe"], "error": r["error"]} for r in recs if r["probe"]],
           "packet_bytes": nbytes(packet)}
    if cand is not None:
        out |= {"valid": cand["valid"], "why": cand["why"], "retried": cand["retried"], "first_why": cand["first_why"]}
    return out


def trial(block: int, mock: bool, run_dir: Path, budgets: dict) -> dict:
    tseed = block + TRANSFER_OFFSET
    mg_text, mg_source = evolved_improver(block)
    m0_text = T[LANG]["m0"]
    cfg = LineageConfig(block_seed=tseed, arm="B", lang=LANG, schedule=[1], budgets=budgets, discussion=False, max_usd=GUARD)
    lin = Lineage(cfg, MockModel(lambda *a: None), run_dir)
    parts = lin.block["generations"][0]["partitions"]
    excl = excluded_keys(lin.block)
    test = {lv: datasets.build_transfer(tseed, lv, N_TEST, excl) for lv in (1, 2)}
    assert not ({Scene.from_json(i["scene"]).key() for lv in test for i in test[lv]} & excl)
    (run_dir / "transfer_set.json").write_text(json.dumps(test, ensure_ascii=False), encoding="utf-8")

    if mock:
        sys.path.insert(0, str(PHASE2 / "tests"))
        from test_lineage import Oracle  # noqa: PLC0415
        fake = {"generations": lin.block["generations"] + [{"partitions": {"t1": test[1], "t2": test[2]}}]}
        model = MockModel(Oracle(fake, lang=LANG))
    else:
        model = AnthropicModel("claude-opus-5-5", effort="medium", provider="openrouter")
    lin.model = model
    lin.caller.model = model
    lin._log_path = run_dir / "events.jsonl"
    meta = json.loads((run_dir / "lineage.json").read_text())
    meta |= {"model": model.settings(), "transfer": {"design": TRANSFER_DESIGN_VERSION, "block": block, "transfer_seed": tseed,
             "mg_source": mg_source, "mg_sha": lin_sha(mg_text), "m0_sha": lin_sha(m0_text), "n_test": N_TEST,
             "test_hashes": {str(lv): datasets.partition_hashes({"generations": [{"generation": 0, "partitions": {"t": test[lv]}}]}) for lv in test}}}
    (run_dir / "lineage.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    lin.log("transfer_started", block=block, transfer_seed=tseed, mg_source=mg_source, mg_sha=lin_sha(mg_text))

    # 1 shared experience: a fresh pair, 10 practice games at G1 with feedback, notes off
    sp = {s: Speaker(s, f"{s}@x", LANG) for s in ("A", "B")}
    gs1 = GameSettings(LANG, 1, cfg.budgets, cfg.caps, False, cfg.history_k, extended=False)
    recs = {"cold_start": [], "adaptation": [], "audit": []}
    lin.log("generation_started", generation=0, level=1, arm="transfer", speakers={k: v.snapshot() for k, v in sp.items()})
    for i, item in enumerate(parts["adaptation"]):
        snd, rcv = lin._order(sp, i, "A")
        recs["adaptation"].append(play_episode(lin.caller, lin.log, gs1, snd, rcv, i + 1, item, "adaptation",
                                               f"{tseed}/x/adapt/{i}", practice=True, notes_left=[cfg.caps.note_total]))
    frozen = {k: v.memory for k, v in sp.items()}
    lin.log("experience_ended", memories=frozen)

    # 2 one proposal from each improver on identical records
    cands = {}
    for name, text in (("M0", m0_text), ("Mg", mg_text)):
        state = initial_state(cfg) | {"improver": text}
        lin.log("transfer_proposal_started", improver=name, improver_sha=lin_sha(text))
        cands[name] = lin.propose(0, state, copy.deepcopy(sp), gs1, recs)
    assert {k: v.memory for k, v in sp.items()} == frozen

    # 3 frozen evaluation: fresh newcomer with the packet + frozen copy of the remaining player
    new = replaced_slot(cfg, 1)
    stay = sp[other(new)]
    results = {}
    for name, cand in cands.items():
        packet = cand["packet"] if cand["valid"] else ""
        rs = []
        n = 0
        for lv in (1, 2):
            gs = GameSettings(LANG, lv, cfg.budgets, cfg.caps, False, cfg.history_k, extended=lv > 1)
            pair = {new: Speaker(new, f"{new}@t-{name}", LANG, memory=packet, inherited=True, joined="newcomer"),
                    stay.slot: Speaker(stay.slot, stay.uid, LANG, memory=stay.memory, has_sent=True, inherited=True, joined="survivor")}
            for i, item in enumerate(test[lv]):
                n += 1
                snd, rcv = lin._order(pair, i, new)
                rs.append(play_episode(lin.caller, lin.log, gs, snd, rcv, n, item, f"transfer_G{lv}_{name}",
                                       f"{tseed}/t/G{lv}/{i}", practice=False))
            if lv == 2:
                n += 1
                snd, rcv = lin._order(pair, 1, new)
                rs.append(play_episode(lin.caller, lin.log, gs, snd, rcv, n, test[2][0], f"probe_missing_{name}",
                                       f"{tseed}/t/probe/0", practice=False, probe="missing"))
        results[name] = score(rs, packet, cand)
    a, b = results["Mg"]["total"]["exact"], results["M0"]["total"]["exact"]
    summary = {"block": block, "transfer_seed": tseed, "mg_source": mg_source, "results": results, "diff_Mg_minus_M0": a - b,
               "experience": {"exact": sum(r["exact"] for r in recs["adaptation"]), "n": len(recs["adaptation"])},
               "spent_usd": round(lin.caller.spent, 5), "calls": lin.caller.calls}
    (run_dir / "transfer_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    lin.log("transfer_ended", summary=summary)
    return summary


def lin_sha(text: str) -> str:
    from lineage.controller import sha  # noqa: PLC0415
    return sha(text)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--trial", type=int, choices=TRIALS)
    p.add_argument("--all", action="store_true")
    p.add_argument("--mock", action="store_true")
    p.add_argument("--budgets", default="0:5,1:9,2:14", help="mock only: wider limits let the scripted oracle succeed")
    a = p.parse_args()
    if a.all:
        if not a.mock:
            ledger.check("2E", GUARD * len(TRIALS))
        (RUNS / "logs").mkdir(parents=True, exist_ok=True)
        procs = {}
        for b in TRIALS:
            procs[b] = subprocess.Popen([sys.executable, __file__, "--trial", str(b)] + (["--mock", "--budgets", a.budgets] if a.mock else []),
                                        stdout=(RUNS / "logs" / f"t{b}.log").open("w"), stderr=subprocess.STDOUT)
            time.sleep(2)
        print({b: pr.wait() for b, pr in procs.items()}, f"2E spent ${ledger.spent('2E'):.2f}")
        return
    budgets = {int(k): int(v) for k, v in (x.split(":") for x in a.budgets.split(","))}
    if not a.mock:
        assert budgets == BUDGETS, "paid runs use the frozen 5/9/14 limits"
        from dotenv import load_dotenv  # noqa: PLC0415
        load_dotenv(PHASE2.parent / "GlossoGen" / ".env")
        ledger.check("2E", GUARD)
    run_dir = RUNS / ("mock" if a.mock else "") / f"{time.strftime('%Y%m%d-%H%M%S')}_transfer_b{a.trial}"
    run_dir.mkdir(parents=True, exist_ok=True)
    print(f"[2E] trial {a.trial} -> {run_dir}", flush=True)
    summary = None
    spent = 0.0
    try:
        summary = trial(a.trial, a.mock, run_dir, budgets)
        spent = summary["spent_usd"]
    finally:
        if not a.mock:
            if summary is None:  # recover the spend from the per-call log
                f = run_dir / "events.jsonl"
                spent = sum(json.loads(x).get("cost_usd") or 0 for x in f.read_text().splitlines()) if f.exists() else 0.0
            ledger.record("2E", f"transfer_b{a.trial}", spent, run_dir=str(run_dir.relative_to(PHASE2)), model="claude-opus-5-5",
                          effort="medium", provider="openrouter", crashed=summary is None)
    print(json.dumps(summary, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
