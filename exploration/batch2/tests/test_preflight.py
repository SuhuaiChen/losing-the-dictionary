"""Batch 2 offline preflight (EXPLORATION_BATCH_2.md 3.6). No paid call; writes tests/preflight_results.json.
Usage (from GlossoGen/): PYTHONDONTWRITEBYTECODE=1 VIRTUAL_ENV= uv run --no-sync python ../exploration/batch2/tests/test_preflight.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
import sys
import tempfile
import traceback
from pathlib import Path

B2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(B2))
for sub in ("E09_rewriting_objectives", "E10_incomplete_inheritance", "E11_sonnet_replication"):
    sys.path.insert(0, str(B2 / sub))
import assay as AS  # noqa: E402
import b2env  # noqa: E402
import build_shared as BS  # noqa: E402
import grammar as G  # noqa: E402

F, xenv = AS.F, b2env.xenv
RESULTS: dict[str, dict] = {}


def test(name):
    def wrap(fn):
        try:
            detail = fn()
            RESULTS[name] = {"pass": True, "detail": detail}
        except Exception as exc:  # noqa: BLE001
            RESULTS[name] = {"pass": False, "error": f"{type(exc).__name__}: {exc}", "trace": traceback.format_exc()[-800:]}
        return fn
    return wrap


def tree_hash(d: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(d.rglob("*")):
        if p.is_file():
            h.update(str(p.relative_to(d)).encode())
            h.update(p.read_bytes())
    return h.hexdigest()[:16]


SRC_HASH = {cid: tree_hash(F.RUNS_2C / F.COMMUNITIES[cid]) for cid in F.COMMUNITIES}
B1_LEDGER = (xenv.X / "ledger.jsonl").read_bytes()


@test("bytes_utf8")
def _():
    assert F.nbytes("∞") == 3 and F.nbytes("é") == 2 and F.nbytes("RXLGX") == 5
    out = {}
    for cid, b in AS.PACKETS["bases"].items():
        for arm, pk in b["arms"].items():
            assert F.nbytes(pk) == b["arm_bytes"][arm] <= 1500
        out[cid] = b["arm_bytes"]
    for cid, banks in AS.ITEMS.items():
        for rows in banks.values():
            for r in rows:
                assert r["bytes"] == F.nbytes(r["message"]) <= {0: 5, 1: 9, 2: 14}[r["level"]]
    assert F.nbytes(json.loads((xenv.X / "shared" / "proposals" / "C1_p2.json").read_text())["packet"]) <= 1500
    lin = F.load("C1")
    assert F.nbytes(F.stale_packet(lin)) <= 1500
    return out


@test("items_deterministic_and_labels")
def _():
    rebuilt = BS.build_items()
    assert rebuilt == AS.ITEMS, "item banks are not reproducible from the frozen builder"
    n = {"clear": 0, "ambiguous": 0}
    for cid, banks in AS.ITEMS.items():
        for rows in banks.values():
            for r in rows:
                reads = G.c1_read(r["message"]) if cid == "C1" else G.c2_read(r["message"])
                assert [s.key() for s in reads] == r["truth_keys"]
                assert (len(reads) == 1) == (r["kind"] == "clear") and len(reads) in (1, 2)
                assert F.Scene.from_json(r["source_scene"]).key() in r["truth_keys"]
                n[r["kind"]] += 1
    assert "?" not in json.dumps(AS.ITEMS["C1"]) or all("?" not in r["message"] for b in AS.ITEMS.values() for rs in b.values() for r in rs)
    return n


@test("reader_validation_against_records")
def _():
    out = {}
    for cid, read in (("C1", G.c1_read), ("C2", G.c2_read)):
        lin = F.load(cid)
        rows = [m for m in F.community_messages(lin) if m["g"] >= 1 and m["exact"]]
        ok = [m for m in rows if [s.key() for s in read(m["message"])] == [F.Scene.from_json(m["scene"]).key()]]
        wrong = [m["message"] for m in rows if read(m["message"]) and
                 [s.key() for s in read(m["message"])] != [F.Scene.from_json(m["scene"]).key()]]
        assert not wrong, f"{cid}: reader gives a different scene for {wrong}"
        out[cid] = {"exact_messages": len(rows), "reproduced": len(ok), "outside_reader": len(rows) - len(ok)}
    return out


@test("disjoint_banks_and_no_leak")
def _():
    keys = {}
    for cid, banks in AS.ITEMS.items():
        for bank, rows in banks.items():
            for r in rows:
                for k in r["truth_keys"]:
                    assert k not in keys, f"scene reused: {bank} vs {keys[k]}"
                    keys[k] = f"{cid}/{bank}"
        lin = AS.LINS[cid]
        used = F.used_keys(lin)
        assert not used & {k for k, v in keys.items() if v.startswith(cid)}
        import run_e09 as E9  # noqa: PLC0415
        _, user = E9.coach_texts(cid, "CAP", E9.r0(cid))
        for rows in AS.ITEMS[cid].values():
            for r in rows:
                assert f"«{r['message']}»" not in user, "held-out message leaked into coach records"
    return {"scenes": len(keys)}


@test("packet_injection_and_no_rule_leakage")
def _():
    rule = AS.PACKETS["rule"]
    for cid in ("C1", "C2"):
        for arm, pk in AS.PACKETS["bases"][cid]["arms"].items():
            system, user = AS.prompts(cid, pk, "RXLGXBCPX")
            assert pk in user and "«RXLGXBCPX»" in user
            assert rule not in system and "Fixed rule" not in system
            assert (rule in user) == (arm == "B")
            if arm == "A":
                low = user.lower().replace(F.render.VOCAB[F.LANG]["decision"]["unknown"].lower(), "")
                assert "cannot tell" not in low.replace("if you cannot tell, choose", ""), "behavioural text in arm A"
            for other, cl in AS.PACKETS["clauses"].items():
                if cl and other != arm:
                    assert cl not in user or cl in (AS.PACKETS["clauses"].get(arm) or "")
    return "ok"


@test("independent_contexts_and_scoring")
def _():
    log = []
    caller = F.XCaller(AS.grammar_mock(), lambda k, **d: log.append((k, d)), 99)
    rows = [AS.receive(caller, lambda k, **d: None, "C1", AS.PACKETS["bases"]["C1"]["arms"]["B"], it, tag={"arm": "B"})
            for it in AS.ITEMS["C1"]["E08"]]
    cats = [r["category"] for r in rows]
    assert cats == ["correct"] * 6 + ["abstain"] * 6, cats
    calls = caller.model.calls
    for c in calls:
        assert len(re.findall(r"«[^»]*»", c["user"])) == 1 and "Recent episodes" not in c["user"]
        assert F.T[F.LANG]["history_header"] not in c["user"]
    caller2 = F.XCaller(AS.grammar_mock(guess=True), lambda k, **d: None, 99)
    g = [AS.receive(caller2, lambda k, **d: None, "C1", AS.PACKETS["bases"]["C1"]["arms"]["D"], it, tag={})["category"]
         for it in AS.ITEMS["C1"]["E08"][6:]]
    assert g == ["commit_consistent"] * 6
    c2 = [AS.receive(caller, lambda k, **d: None, "C2", AS.PACKETS["bases"]["C2"]["arms"]["A"], it, tag={})["category"]
          for it in AS.ITEMS["C2"]["E08"]]
    assert c2 == ["correct"] * 6, c2
    return {"C1_B": AS.counts(rows)}


@test("selector_ties_and_tradeoff_fixtures")
def _():
    import run_e09 as E9  # noqa: PLC0415

    def s(cc, ab, fa=0, inv=0):
        return {"clear_correct": cc, "amb_abstain": ab, "clear_abstain": fa, "clear_invalid": inv, "amb_invalid": 0}
    tie = {c: s(3, 2) for c in E9.CANDIDATES}
    assert E9.select(tie, "CAP") == "C" and E9.select(tie, "BAL") == "C"
    trade = {"C": s(3, 2), "B": s(3, 4), "E": s(3, 4), "D": s(4, 0)}
    assert E9.select(trade, "CAP") == "D" and E9.select(trade, "BAL") == "C"
    trade2 = {"C": s(3, 2), "B": s(4, 4), "E": s(3, 4), "D": s(4, 0)}
    assert E9.select(trade2, "CAP") == "B" and E9.select(trade2, "BAL") == "B"
    overabstain = {"C": s(3, 2), "B": s(4, 4, fa=1), "E": s(3, 3), "D": s(4, 0)}
    assert E9.select(overabstain, "BAL") == "C", "B has more false abstention than the incumbent"
    invalid = {"C": s(3, 2), "B": s(4, 4, inv=1), "E": s(3, 2), "D": s(4, 0)}
    assert E9.select(invalid, "BAL") == "C"
    return "CAP/BAL differ on a genuine trade-off; ties keep the incumbent (mock fixtures, not data)"


@test("cap_rejection_and_spending_stop")
def _():
    saved = xenv.LEDGER
    with tempfile.TemporaryDirectory() as td:
        xenv.LEDGER = Path(td) / "ledger.jsonl"
        try:
            xenv.check("E08", 3.9, live=False)
            xenv.record("E08", "t", 3.5)
            for bound in (0.6, 4.1):
                try:
                    xenv.check("E08", bound, live=False)
                    raise AssertionError("over-cap launch accepted")
                except SystemExit:
                    pass
            xenv.record("E10", "t", 10.0)
            xenv.record("E11", "t", 4.0)
            xenv.record("E09", "t", 6.0)
            xenv.record("external_or_unassigned", "t", 0.4)  # anything else on this ledger counts to the batch
            try:
                xenv.check("E08", 0.3, live=False)
                raise AssertionError("over batch cap accepted")
            except SystemExit:
                pass
        finally:
            xenv.LEDGER = saved
    caller = F.XCaller(AS.grammar_mock(cost=0.02), lambda k, **d: None, 0.07)
    n = 0
    try:
        for it in AS.ITEMS["C1"]["E08"]:
            AS.receive(caller, lambda k, **d: None, "C1", "x", it, tag={})
            n += 1
        raise AssertionError("no guard stop")
    except F.P2C.GuardStop:
        pass
    assert caller.spent <= 0.07
    return {"calls_before_stop": n, "spent": caller.spent}


@test("e10_turn_order_packets_and_control")
def _():
    import run_e10 as E10  # noqa: PLC0415

    src = F.load("C1")
    before = copy.deepcopy(src["gens"][2]["state_after"])
    stale = F.stale_packet(src)
    out = {}
    with tempfile.TemporaryDirectory() as td:
        for name, (kind, first, rep) in E10.ARMS.items():
            arm = E10.Arm(name, src, F.mock_model(), Path(td) / name, 99)
            sp = arm._speakers(copy.deepcopy(arm.state0), 3)
            if rep:
                assert sp["A"].joined == "newcomer" and sp["B"].joined == "survivor"
                assert sp["A"].memory == (E10.CURRENT["packet"] if kind == "current" else stale)
                assert sp["B"].memory == before["speakers"]["B"]["memory"]
                assert sp["A"].memory != before["speakers"]["A"]["memory"], "newcomer must not get the departed memory"
            else:
                assert all(v.joined == "survivor" for v in sp.values())
                assert {k: v.memory for k, v in sp.items()} == {k: v["memory"] for k, v in before["speakers"].items()}
            parts = arm.block["generations"][3]["partitions"]
            senders = [arm._order(sp, i, arm.cfg.first_sender)[0].slot for i in range(len(parts["cold_start"]))]
            senders += [arm._order(sp, i, arm.cfg.first_sender)[0].slot for i in range(len(parts["adaptation"]))]
            assert senders[0] == first and senders.count("A") == senders.count("B")
            out[name] = {"first": senders[0], "sends": {s: senders.count(s) for s in "AB"},
                         "packet_bytes": F.nbytes(arm.state0["packet"])}
        e03 = json.loads((xenv.X / "E03_stable_world_evolution" / "runs" / "20261210-011746_fork_C1" / "practice" / "dataset.json").read_text())
        mine = arm.block["generations"][3]["partitions"]
        assert all(mine[k] == e03["generations"][3]["partitions"][k] for k in mine if k != "audit_novel" or True), "G2.1 scenes differ from E03"
    assert src["gens"][2]["state_after"] == before
    return out


@test("e11_reconstructs_historical_config")
def _():
    import subprocess  # noqa: PLC0415  (Phase 3 code needs its own process: both phases name a package "environments")

    hist = json.loads((xenv.X / "E00_sonnet_emergence" / "runs" / "20261210-002131_sonnet_b391" / "sonnet_B_b391_g1" / "lineage.json").read_text())
    code = ("import sys, json, tempfile; from pathlib import Path; from dataclasses import asdict; "
            f"sys.path.insert(0, {str(B2 / 'E11_sonnet_replication')!r}); import run_e11 as E; "
            "td = tempfile.mkdtemp(); cfg = E.config(Path(td), 4.0); "
            "print(json.dumps({'cfg': json.loads(json.dumps(asdict(cfg), default=str)), 'block': E.BLOCK, 'used': sorted(E.USED_BLOCKS)}))")
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
    got = json.loads(r.stdout.strip().splitlines()[-1])
    mine = got["cfg"]

    class E11:  # noqa: N801
        BLOCK, USED_BLOCKS = got["block"], set(got["used"])
    old = hist["config"]
    diff = {k: (old.get(k), mine.get(k)) for k in set(old) | set(mine) if old.get(k) != mine.get(k)}
    allowed = {"block_seed", "n_generations", "max_usd", "shared_dir"}
    assert set(diff) <= allowed, {k: v for k, v in diff.items() if k not in allowed}
    assert E11.BLOCK not in E11.USED_BLOCKS
    return {"differences": sorted(diff)}


@test("sources_read_only")
def _():
    for cid in F.COMMUNITIES:
        assert tree_hash(F.RUNS_2C / F.COMMUNITIES[cid]) == SRC_HASH[cid]
    assert (xenv.X / "ledger.jsonl").read_bytes() == B1_LEDGER, "Batch 1 ledger touched"
    assert xenv.LEDGER == B2 / "ledger.jsonl"
    return SRC_HASH


if __name__ == "__main__":
    _ = RESULTS
    ok = all(r["pass"] for r in RESULTS.values())
    (B2 / "tests" / "preflight_results.json").write_text(json.dumps({"all_pass": ok, "results": RESULTS}, indent=1, ensure_ascii=False))
    for k, r in RESULTS.items():
        print("PASS" if r["pass"] else "FAIL", k, "" if r["pass"] else r["error"])
    print("ALL PASS" if ok else "FAILURES")
