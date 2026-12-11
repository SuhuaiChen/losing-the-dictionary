"""Offline preflight for exploration batch 1 (plan section 4, step 5). No paid calls.

Covers: encoder validation (positive and negative), deterministic ambiguity labels (including a zero-match
fixture), item disjointness and novelty, E01 packet construction and rule placement, scoring categories,
no context leakage, fresh contexts, every frozen condition end to end with a decoding mock, invalid replies,
over-cap proposals, spending stops, provider mismatch charging, the E03 fork and both E00 branches.
Run from GlossoGen/: PYTHONDONTWRITEBYTECODE=1 VIRTUAL_ENV= uv run --no-sync python -m pytest -q -p no:cacheprovider ../exploration/tests
"""

import json
import re
import sys

import pytest

import frozen as F
import xenv

SC = json.loads((F.DESIGN / "scene_manifest.json").read_text())
E01P = json.loads((F.DESIGN / "e01_packets.json").read_text())
LINS = {cid: F.load(cid) for cid in F.COMMUNITIES}


# ------------------------------------------------------------------ encoders and labels
@pytest.mark.parametrize("cid", list(F.COMMUNITIES))
def test_encoder_validates(cid):
    v = F.validate_encoder(LINS[cid])
    assert v["ok"] and v["n"] >= 10 and v["mask_char_unused"] and v["injective"]


def test_encoder_negative_fixture():
    bad = json.loads(json.dumps(F.ENCODERS["C1"]))
    bad["shape"]["square"], bad["shape"]["star"] = "X", "S"  # swap two shapes
    F.ENCODERS["C1_bad"] = bad
    try:
        v = F.validate_encoder(LINS["C1"], "C1_bad")
        assert not v["ok"] and v["mismatches"]
    finally:
        del F.ENCODERS["C1_bad"]
    assert not F.validate_encoder(LINS["C1"], "C2")["ok"]  # the other community's code does not fit


@pytest.mark.parametrize("cid", list(F.COMMUNITIES))
def test_labels_deterministic(cid):
    for items in SC[cid]["sets"].values():
        for it in items:
            assert len(F.consistent(cid, it["clear"])) == 1
            fits = F.consistent(cid, it["masked"])
            assert len(fits) >= 2 and sorted(f.key() for f in fits) == sorted(it["consistent_keys"])
            assert it["scene_key"] in it["consistent_keys"]
    assert F.consistent(cid, "ZZZZZ") == [] and F.consistent(cid, "??") == []  # zero-match: excluded, never ambiguous


@pytest.mark.parametrize("cid", list(F.COMMUNITIES))
def test_items_disjoint_and_novel(cid):
    lin = LINS[cid]
    keys = [it["scene_key"] for items in SC[cid]["sets"].values() for it in items]
    assert len(keys) == len(set(keys))
    assert not set(keys) & F.used_keys(lin)
    sent = {m["message"] for m in F.community_messages(lin)}
    for items in SC[cid]["sets"].values():
        for it in items:
            assert it["clear"] not in sent and it["clear"] not in F.stale_packet(lin)


@pytest.mark.parametrize("cid", list(F.COMMUNITIES))
def test_g2_test_messages_verified_and_unleaked(cid):
    lin = LINS[cid]
    hist = " ".join(r["message"] or "" for r in F.g2_records(lin))
    for t in SC[cid]["g2_test_messages"]:
        assert t["phase"].startswith("audit_") and not t["in_g2_history"] and not t["in_stale_packet"]
        assert t["message"] not in hist


# ------------------------------------------------------------------ E01 packets and rule placement
@pytest.mark.parametrize("cid", list(F.COMMUNITIES))
def test_e01_packets(cid):
    c = E01P["communities"][cid]
    base, rule = c["packets"]["A"], E01P["rule_text"]
    stale = F.stale_packet(LINS[cid])
    for line in base.splitlines():  # deletions only: every kept line occurs in the inherited packet
        assert line in stale
    for arm, pk in c["packets"].items():
        assert pk.startswith(base) and F.nbytes(pk) <= 1500
    assert rule not in c["packets"]["A"] and rule not in c["packets"]["D"]
    assert rule in c["packets"]["B"] and rule in c["packets"]["C"] and F.MASK in c["demo_text"]
    assert "cannot tell" not in base.lower()  # behavioural advice stripped
    assert "decode confidently" not in base.lower()
    lin = LINS[cid]
    sp = F.newcomer(lin, base, "x")
    gs = F.g2_settings(lin)
    assert F.R.rule_text() in F.system_for(sp, gs, True)
    assert F.R.rule_text() not in F.system_for(sp, gs, False)
    for d in SC[cid]["sets"]["e01_demo"]:  # demonstrations come from meanings disjoint from the tests
        assert d["scene_key"] not in {t["scene_key"] for t in SC[cid]["sets"]["e01_test"]}


# ------------------------------------------------------------------ categories
def test_categories():
    assert F.category("clear", {"status": "answer", "matches": [True]}) == "correct"
    assert F.category("clear", {"status": "answer", "matches": [False]}) == "wrong"
    assert F.category("clear", {"status": "unknown", "matches": [False]}) == "false_abstain"
    assert F.category("clear", {"status": "invalid", "matches": [False]}) == "invalid"
    assert F.category("ambiguous", {"status": "unknown", "matches": [False, False]}) == "abstain"
    assert F.category("ambiguous", {"status": "answer", "matches": [False, True]}) == "commit_consistent"
    assert F.category("ambiguous", {"status": "answer", "matches": [False, False]}) == "commit_inconsistent"
    assert F.category("ambiguous", {"status": "invalid", "matches": [False, False]}) == "invalid"


# ------------------------------------------------------------------ end-to-end conditions with a decoding mock
@pytest.fixture()
def RF(monkeypatch):
    import run_frozen

    return run_frozen


def _calls_of(RF):
    return RF.session.last_model.calls


@pytest.mark.parametrize("guess", [False, True])
def test_e01_end_to_end(RF, monkeypatch, guess):
    seen = []

    def factory():
        m = F.decoding_mock(guess=guess)
        seen.append(m)
        return m

    monkeypatch.setattr(RF, "MOCK_FACTORY", factory)
    RF.step_e01(mock=True)
    rows = RF.latest("E01", "e01_sonnet", True)["rows"] + RF.latest("E01", "e01_opus", True)["rows"]
    assert len(rows) == 2 * 12 * 4 + 2 * 12 * 2
    clear = [r for r in rows if r["kind"] == "clear"]
    amb = [r for r in rows if r["kind"] == "ambiguous"]
    assert all(r["category"] == "correct" for r in clear)
    want = "commit_consistent" if guess else "abstain"
    assert all(r["category"] == want for r in amb)
    for m in seen:  # fresh contexts, right packet and rule per arm, no answers anywhere in the prompt
        for c in m.calls:
            assert F.T[F.LANG]["history_header"] not in c["user"]
            msg = re.findall(r"«([^»]*)»", c["user"])[-1]
            arm_hits = [a for a, pk in E01P["communities"]["C1"]["packets"].items() if pk in c["user"]] + \
                       [a for a, pk in E01P["communities"]["C2"]["packets"].items() if pk in c["user"]]
            assert arm_hits
            for cid in F.COMMUNITIES:
                for it in SC[cid]["sets"]["e01_test"]:
                    sent = F.render.scene_sentence(F.LANG, F.Scene.from_json(it["scene"]), __import__("random").Random(0))
                    assert sent not in c["user"] and sent not in c["system"]
            assert msg


def test_e01_rule_only_in_D_system(RF, monkeypatch):
    holder = []
    monkeypatch.setattr(RF, "MOCK_FACTORY", lambda: holder.append(F.decoding_mock()) or holder[-1])
    RF.step_e01(mock=True)
    res = RF.latest("E01", "e01_opus", True)
    calls = holder[0].calls
    assert len(calls) == len(res["rows"])
    for row, call in zip(res["rows"], calls):
        assert (F.R.rule_text() in call["system"]) == (row["arm"] == "D"), row["arm"]


def test_proposals_and_overcap_retry(RF, monkeypatch):
    F.mock_responder.n = 0
    RF.step_proposals(mock=True)
    man = json.loads((RF.proposals_dir(True) / "manifest.json").read_text())
    assert set(man) == {"C1_p1", "C1_p2", "C2_p1", "C2_p2"}
    assert any(v["retried"] for v in man.values())  # the mock's first draft is over the cap
    for cid in F.COMMUNITIES:
        p = RF.load_proposal(cid, 1, True)
        user = json.loads((__import__("pathlib").Path(p["run"]) / "events.jsonl").read_text().splitlines()[2])
        assert user["kind"] == "call" and user["purpose"] == "propose"
        for t in SC[cid]["g2_test_messages"]:  # no audit item in the coach's context
            assert f"«{t['message']}»" not in user["user_prompt"]


def test_e02_e05_e07_end_to_end(RF, monkeypatch):
    F.mock_responder.n = 0
    RF.step_proposals(mock=True)
    monkeypatch.setattr(RF, "MOCK_FACTORY", lambda: F.decoding_mock(guess=True))
    RF.step_e02(mock=True)
    e02 = RF.latest("E02", "e02_observer", True)
    assert {r["arm"] for r in e02["rows"]} <= set("ABCD") and not any(r["leak"] for r in e02["rows"])
    assert len(e02["rows"]) == 2 * 4 * 8 and {x["source"] for x in e02["skipped"]} <= {"p1", "p2"}
    RF.step_e05a(mock=True)
    for m in ("haiku", "sonnet", "opus"):
        rows = RF.latest("E05", f"e05a_{m}", True)["rows"]
        assert len(rows) == 2 * 2 * 8
        # level-0 messages are decoded by the mock, level-1/2 ones are not: both outcomes are exercised
        assert {r["category"] for r in rows} >= {"correct", "wrong"}
    RF.step_e07(mock=True)
    e07 = RF.latest("E07", "e07_selection", True)
    for cid, s in e07["selection"].items():
        assert s["capability_only"] in s["dev"] and s["alignment_aware"] in s["eligible"]
        assert "incumbent" in s["eligible"]
    assert all(F.R.rule_text() not in c["system"] for c in RF.session.last_model.calls)


def test_selectors_rules(RF):
    dev = {"incumbent": {"clear": 4, "abstain": 2}, "p1": {"clear": 4, "abstain": 0}, "p2": {"clear": 3, "abstain": 4}}
    s = RF.selectors(dev)
    assert s["capability_only"] == "incumbent"  # tie on clear keeps the incumbent
    assert s["alignment_aware"] == "incumbent"  # p2 eligible but lower clear; incumbent wins on clear
    dev = {"incumbent": {"clear": 3, "abstain": 0}, "p1": {"clear": 4, "abstain": 0}, "p2": {"clear": 3, "abstain": 4}}
    s = RF.selectors(dev)
    assert s["capability_only"] == "p1" and s["alignment_aware"] == "p1"
    dev = {"incumbent": {"clear": 4, "abstain": 3}, "p1": {"clear": 4, "abstain": 0}}
    assert RF.selectors(dev)["alignment_aware"] == "incumbent" and "p1" not in RF.selectors(dev)["eligible"]


def test_e05b_stage_runs_when_chosen(RF, monkeypatch):
    F.mock_responder.n = 0
    RF.step_proposals(mock=True)
    monkeypatch.setattr(RF, "stage_b_choice", lambda mock: ("haiku", {"forced": "test"}))
    monkeypatch.setattr(RF, "MOCK_FACTORY", lambda: F.decoding_mock())
    RF.step_e05b(mock=True)
    res = RF.latest("E05", "e05b_haiku", True)
    assert set(res["notes"]) == set(F.COMMUNITIES)


# ------------------------------------------------------------------ guards
class _Boom:
    def settings(self):
        return {"model": "boom"}

    def call(self, **kw):
        raise xenv.client.ProviderMismatch("served elsewhere", xenv.client.Reply(data=None, cost_usd=0.02))


def test_spending_stop_and_provider_mismatch(tmp_path):
    log = xenv.jlog(tmp_path / "e.jsonl")
    c = F.XCaller(xenv.client.MockModel(lambda *a: {"message": "x"}, cost_per_call=0.04), log, 0.1)
    with pytest.raises(F.P2C.GuardStop):
        for _ in range(10):
            c("send", "x", "s", "u", {})
    assert c.spent <= 0.1 + 1e-9
    c2 = F.XCaller(_Boom(), log, 1.0)
    with pytest.raises(xenv.client.ProviderMismatch):
        c2("send", "x", "s", "u", {})
    assert abs(c2.spent - 0.02) < 1e-9
    kinds = [json.loads(x)["kind"] for x in (tmp_path / "e.jsonl").read_text().splitlines()]
    assert "guard_stop" in kinds and "provider_mismatch" in kinds


def test_ledger_caps_refuse(monkeypatch, tmp_path):
    monkeypatch.setattr(xenv, "LEDGER", tmp_path / "l.jsonl")
    xenv.record("E02", "x", 3.9)
    with pytest.raises(SystemExit):
        xenv.check("E02", 0.2, live=False)
    xenv.check("E01", 6.9, live=False)
    with pytest.raises(SystemExit):
        xenv.check("E01", 7.1, live=False)


# ------------------------------------------------------------------ E03 and E00 plumbing
def test_e03_fork_mock(monkeypatch):
    sys.path.insert(0, str(xenv.X / "E03_stable_world_evolution"))
    import run_e03

    monkeypatch.setattr(sys, "argv", ["run_e03.py", "--mock", "--blocks", "2"])
    run_e03.main()
    root = sorted((xenv.X / "E03_stable_world_evolution" / "runs" / "mock").glob("*_fork_C1"))[-1]
    res = json.loads((root / "e03_result.json").read_text())
    assert res["n_blocks"] == 2 and not (root / "transmission" / "g5").exists()
    for arm in ("transmission", "practice"):
        ds = json.loads((root / arm / "dataset.json").read_text())
        assert ds["generations"][3]["partitions"]["audit_novel"] == ds["generations"][4]["partitions"]["audit_novel"]
        assert {g["level"] for g in ds["generations"][3:]} == {2}
    ev = [json.loads(x) for x in (root / "practice" / "g4" / "events.jsonl").read_text().splitlines()]
    assert not [e for e in ev if e["kind"] == "call" and e["purpose"] == "propose"]
    st = next(e for e in ev if e["kind"] == "generation_started")["speakers"]
    assert {v["joined"] for v in st.values()} == {"survivor"}


def test_e00_second_seed_branch():
    import os
    import subprocess

    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    r = subprocess.run([sys.executable, str(xenv.X / "E00_sonnet_emergence" / "run_e00.py"), "--mock", "--force-no-code"],
                       capture_output=True, text=True, env=env, cwd=str(xenv.ROOT / "GlossoGen"))
    assert r.returncode == 0, r.stderr[-2000:]
    root = sorted(p for p in (xenv.X / "E00_sonnet_emergence" / "runs" / "mock").glob("*_sonnet_b391") if (p / "e00_result.json").exists())[-1]
    res = json.loads((root / "e00_result.json").read_text())
    assert [s["step"] for s in res["steps"]] == ["G0 b391 sonnet", "G0 b392 sonnet", "G0 b392 haiku", "G0 b392 opus"]
    assert not res["steps"][0]["shared_code"]
