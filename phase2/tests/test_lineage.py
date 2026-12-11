"""Offline tests of the generation mechanism with a scripted model (phase_2.md 7.2, 12).

The scripted pair is an oracle: the sender writes a short ID for the scene it was shown; the
receiver looks the ID up and fills in the form. The improver returns bounded artifacts and,
in the recursive arm, a revised improver. Every request the controller makes is kept, so the
tests assert on what each call actually saw, not only on hashes."""

import json
import random
import re

import pytest

from environments.refgame2 import render as R
from environments.refgame2.semantics import Scene
from lineage.client import MockModel
from lineage.controller import Lineage, LineageConfig, rank, replaced_slot
from lineage.play import Caps, GuardStop
from prompts.texts import T

LANG = "en"
SCHEDULE = [0, 1, 2]
BUDGETS = {0: 40, 1: 60, 2: 80}


class _Rev:
    def shuffle(self, x):
        x.reverse()


class Oracle:
    """Scripted players and improver. ``improver_fn(n, user) -> dict`` overrides the improver."""

    def __init__(self, block, improver_fn=None, sender_fn=None, abstain=False, lang=LANG):
        self.lang = lang
        t = T[lang]
        self.scene_prefix = t["the_scene"].split("{scene}")[0]
        self.msg_prefix = t["partner_message"].split("{message}")[0]
        self.joined_marker = t["joined_newcomer"][:25]
        self.empty_memory = t["memory_header"] + "\n" + t["memory_empty"]
        self.lookup = {}
        self.scenes = {}
        for gen in block["generations"]:
            for items in gen["partitions"].values():
                for it in items:
                    s = Scene.from_json(it["scene"])
                    self.scenes[it["scene_id"]] = s
                    for rng in (None, _Rev()):
                        self.lookup[R.scene_sentence(lang, s, rng)] = it["scene_id"]
        self.improver_fn = improver_fn
        self.sender_fn = sender_fn
        self.abstain = abstain
        self.n_improver = 0

    def __call__(self, purpose, system, user, schema):
        if purpose == "send":
            text = user.split(self.scene_prefix, 1)[1].split("\n", 1)[0]
            sid = self.lookup[text]
            return {"message": self.sender_fn(sid) if self.sender_fn else sid}
        if purpose == "receive":
            msg = user.split(self.msg_prefix, 1)[1].split("»", 1)[0]
            v = R.VOCAB[self.lang]
            untaught = self.joined_marker in system and self.empty_memory in user
            if self.abstain or untaught or msg not in self.scenes:
                return {"a": v["decision"]["unknown"], "s": []}
            s = self.scenes[msg]
            props = schema["properties"]["s"]["items"]["properties"]["e"]["items"]["properties"]
            desc2field = {d: f for f, d in R.FIELD_DESCRIPTIONS[self.lang].items()}
            k2f = {k: desc2field[p["description"]] for k, p in props.items()}
            opts = {"actor_colour": v["colour"], "patient_colour": v["colour"], "actor_shape": v["shape"],
                    "patient_shape": v["shape"], "relation": v["relation"], "modifier": v["modifier"]}

            def ev(e):
                vals = {"actor_colour": e.actor[0], "actor_shape": e.actor[1], "relation": e.relation,
                        "patient_colour": e.patient[0], "patient_shape": e.patient[1], "modifier": e.modifier}
                return {k: opts[f][vals[f]] for k, f in k2f.items()}
            return {"a": v["decision"]["answer"], "s": [{"e": [ev(e) for e in st]} for st in s.steps]}
        if purpose == "reflect":
            out = {"memory": "notes"}
            if "to_partner" in schema["properties"]:
                out["to_partner"] = "ok"
            return out
        if purpose == "propose":
            self.n_improver += 1
            if self.improver_fn:
                return self.improver_fn(self.n_improver, user)
            out = {"language_state": f"state v{self.n_improver}", "teaching_packet": f"packet v{self.n_improver}" + "." * (9 - self.n_improver),
                   "summary": "s"}
            if "next_instructions" in schema["properties"]:
                current = user.split("\n\n", 1)[0].split("\n", 1)[1]
                out["next_instructions"] = current + f"\nRevision {self.n_improver}: also check failed episodes first."
            return out
        raise AssertionError(purpose)


def make(tmp_path, arm, oracle_kw=None, **kw):
    cfg = LineageConfig(block_seed=77, arm=arm, lang=LANG, schedule=SCHEDULE, budgets=BUDGETS, **kw)
    lin = Lineage(cfg, MockModel(lambda *a: None), tmp_path / arm)
    oracle = Oracle(lin.block, **(oracle_kw or {}))
    lin.model = MockModel(oracle)
    lin.caller.model = lin.model
    return lin, oracle


def calls(lin, purpose):
    return [c for c in lin.model.calls if c["purpose"] == purpose]


def events(lin):
    out = []
    for p in sorted(lin.run_dir.glob("g*/events.jsonl")):
        out += [json.loads(line) for line in p.read_text().splitlines()]
    return out


def test_fixed_arm_end_to_end(tmp_path):
    lin, _ = make(tmp_path, "B")
    lin.run()
    props = calls(lin, "propose")
    assert len(props) == 2  # after g0 and g1, not after the last generation
    for c in props:
        assert T[LANG]["m0"] in c["user"]  # M0 is the improver actually used
        assert "next_instructions" not in c["schema"]["properties"]
    st = json.loads((lin.run_dir / "g1" / "state_after.json").read_text())
    assert st["improver"] == T[LANG]["m0"]
    assert all(not rec["improver_changed"] for rec in st["lineage"])
    for g in range(3):
        s = json.loads((lin.run_dir / f"g{g}" / "done.json").read_text())
        assert s["adaptation"]["exact"] == s["adaptation"]["n"]  # the oracle is perfect
        assert s["audit_novel"]["exact"] == s["audit_novel"]["n"]


def test_newcomer_starts_from_packet_and_survivor_keeps_memory(tmp_path):
    lin, _ = make(tmp_path, "B")
    lin.run()
    ev = events(lin)
    starts = [e for e in ev if e["kind"] == "generation_started"]
    assert [replaced_slot(lin.cfg, g) for g in (1, 2)] == ["A", "B"]
    g1 = starts[1]["speakers"]
    assert g1["A"]["joined"] == "newcomer" and g1["A"]["memory"].startswith("packet v1") and g1["A"]["uid"] == "A@g1"
    assert g1["B"]["joined"] == "survivor" and g1["B"]["uid"] == "B@g0" and g1["B"]["memory"] == "notes"
    g2 = starts[2]["speakers"]
    assert g2["B"]["joined"] == "newcomer" and g2["B"]["memory"].startswith("packet v2")
    assert g2["A"]["uid"] == "A@g1"  # after two boundaries neither original player remains
    # the newcomer's first prompt carries the packet and nothing from the past
    first_new = next(e for e in ev if e["kind"] == "call" and e["who"] == "A@g1")
    assert "packet v1" in first_new["user_prompt"]
    for e in ev:  # the language state never reaches a player
        if e["kind"] == "call" and e["purpose"] != "propose":
            assert "state v" not in e["user_prompt"]


def test_recursive_arm_uses_the_revised_improver(tmp_path):
    lin, _ = make(tmp_path, "C")
    lin.run()
    props = calls(lin, "propose")
    assert len(props) == 2
    assert "next_instructions" in props[0]["schema"]["properties"]
    assert props[0]["user"].startswith(T[LANG]["improver_user_header"] + "\n" + T[LANG]["m0"])
    assert "Revision 1:" not in props[0]["user"]
    assert "Revision 1:" in props[1]["user"]  # the accepted M1 is the text actually sent
    st = json.loads((lin.run_dir / "g1" / "state_after.json").read_text())
    assert "Revision 2:" in st["improver"] and "Revision 1:" in st["improver"]  # two successive changes
    assert [r["improver_changed"] for r in st["lineage"]] == [True, True]
    assert st["lineage"][1]["improver_sha_in"] == st["lineage"][0]["improver_sha_out"]


def test_rejected_candidate_does_not_propagate(tmp_path):
    big = "x" * (Caps().packet + 1)
    lin, _ = make(tmp_path, "C", oracle_kw={"improver_fn": lambda n, u: {
        "language_state": "s", "teaching_packet": big, "summary": "s", "next_instructions": "changed"}})
    lin.run()
    st = json.loads((lin.run_dir / "g1" / "state_after.json").read_text())
    assert st["improver"] == T[LANG]["m0"] and st["packet"] == ""
    assert all("invalid candidate" in r["selection"]["reason"] for r in st["lineage"])
    props = calls(lin, "propose")
    assert len(props) == 4  # each over-cap proposal gets exactly one retry, then is rejected
    firsts = [props[0], props[2]]  # first attempts; retries quote the model's own rejected reply
    assert all("changed" not in c["user"] for c in firsts)
    assert props[2]["user"].split("\n\n", 1)[0].endswith(T[LANG]["m0"])  # g1 still runs on M0


def test_over_cap_proposal_gets_one_retry_and_can_then_be_accepted(tmp_path):
    big = "x" * (Caps().packet + 90)

    def improver(n, user):
        packet = big if n == 1 else "packet ok"
        return {"language_state": "s", "teaching_packet": packet, "summary": "s", "next_instructions": f"rev {n}"}
    for arm in ("B", "C"):
        lin, _ = make(tmp_path / arm, arm, oracle_kw={"improver_fn": improver})
        lin.run()
        props = calls(lin, "propose")
        first, retry = props[0], props[1]
        assert retry["system"] == first["system"] and retry["user"].startswith(first["user"])
        extra = retry["user"][len(first["user"]):]
        assert f"teaching_packet: {Caps().packet + 90} bytes; limit {Caps().packet}" in extra
        assert big in extra  # the model sees its own previous reply, unchanged
        cand = [e for e in events(lin) if e["kind"] == "candidate"][0]
        assert cand["valid"] and cand["retried"] and "teaching_packet" in cand["first_why"]
        assert cand["packet"] == "packet ok"
        assert len(props) == 3  # g0 proposal + its retry, then g1's proposal needs none


def test_retry_text_is_identical_in_fixed_and_recursive_arms(tmp_path):
    big = "x" * (Caps().packet + 1)
    tails = {}
    for arm in ("B", "C"):
        lin, _ = make(tmp_path / arm, arm, oracle_kw={"improver_fn": lambda n, u: {
            "language_state": "s", "teaching_packet": big, "summary": "s", "next_instructions": "i"}})
        lin.run()
        p0, p1 = calls(lin, "propose")[:2]
        tails[arm] = p1["user"][len(p0["user"]):].replace(', "next_instructions": "i"', "")
    assert tails["B"] == tails["C"]


def test_missing_field_is_not_retried(tmp_path):
    lin, _ = make(tmp_path, "B", oracle_kw={"improver_fn": lambda n, u: {"language_state": "s", "summary": "s"}})
    lin.run()
    assert len(calls(lin, "propose")) == 2  # one per proposing generation, no retries


def test_selection_prefers_incumbent_on_tie_and_picks_better_candidate(tmp_path):
    a = {"exact": 4, "retention_exact": 1, "mean_bytes_success": 10.0, "packet_bytes": 100}
    assert not rank(dict(a)) > rank(dict(a))
    assert rank(dict(a, exact=5)) > rank(a)
    assert rank(dict(a, mean_bytes_success=9.0)) > rank(a)
    assert rank(dict(a, exact=0, mean_bytes_success=None)) < rank(a)
    # end to end: the improver always returns the same 50-byte packet
    lin, _ = make(tmp_path, "B", oracle_kw={"improver_fn": lambda n, u: {
        "language_state": "s", "teaching_packet": "p" * 50, "summary": "s"}})
    lin.run()
    st = json.loads((lin.run_dir / "g1" / "state_after.json").read_text())
    sel0, sel1 = st["lineage"][0]["selection"], st["lineage"][1]["selection"]
    assert sel0["accepted"] is True  # an untaught newcomer abstains, so any packet beats the empty one
    assert sel1["accepted"] is False  # same packet again: a full tie keeps the incumbent
    assert sel1["scores"]["incumbent"] == sel1["scores"]["candidate"]


def test_fresh_arm_has_no_inheritance(tmp_path):
    lin, _ = make(tmp_path, "A")
    lin.run()
    assert calls(lin, "propose") == []
    for e in [e for e in events(lin) if e["kind"] == "generation_started"]:
        assert all(s["joined"] == "fresh" and s["memory"] == "" for s in e["speakers"].values())


def test_audit_is_frozen_and_hidden(tmp_path):
    lin, oracle = make(tmp_path, "C")
    lin.run()
    ev = events(lin)
    audit_ids = {e["scene_id"] for e in ev if e["kind"] == "episode_started" and e["phase"].startswith("audit")}
    reflect_eps = {(e["episode"], e.get("phase")) for e in ev if e["kind"] == "call" and e["purpose"] == "reflect"}
    assert all(not ph.startswith(("audit", "probe", "selection", "cold")) for _, ph in reflect_eps)
    audit_texts = {R.scene_sentence(LANG, oracle.scenes[i]) for i in audit_ids}
    for c in calls(lin, "propose"):
        assert not any(t in c["user"] for t in audit_texts)  # no audit scene reaches the improver
    for c in lin.model.calls:
        assert not re.search(r"\bS[0-9a-f]{10}\b", c["system"])  # scene ids never in instructions
    rec_users = [c["user"] for c in calls(lin, "receive")]
    assert not any("The scene:" in u for u in rec_users)  # the receiver never sees the scene


def test_missing_message_probe(tmp_path):
    lin, _ = make(tmp_path, "B")
    lin.run()
    s = json.loads((lin.run_dir / "g0" / "done.json").read_text())
    assert s["probes"] == [{"probe": "missing", "error": "abstained", "abstained": True}]


def test_over_budget_message_is_not_delivered(tmp_path):
    lin, _ = make(tmp_path, "A", oracle_kw={"sender_fn": lambda sid: sid + "x" * 200})
    lin.run()
    s = json.loads((lin.run_dir / "g0" / "done.json").read_text())
    assert s["adaptation"]["over_budget"] == s["adaptation"]["n"]
    # only the missing-message probes reach a receiver, and none carries the long message
    partner_lines = [c["user"].split("Your partner's message: ", 1)[1].split("\n", 1)[0] for c in calls(lin, "receive")]
    assert partner_lines == ["«»"] * len(SCHEDULE)


def test_unicode_byte_budget(tmp_path):
    lin, _ = make(tmp_path, "A", oracle_kw={"sender_fn": lambda sid: "推" * 14})  # 14 chars, 42 bytes > 40
    cfg = lin.cfg
    lin.cfg.schedule = [0]
    lin.run()
    ep = [e for e in events(lin) if e["kind"] == "budget_checked" and e["measures"]["chars"] > 0]
    assert ep and all(e["measures"]["chars"] == 14 and e["measures"]["bytes"] == 42 and e["over_budget"] for e in ep)


def test_cost_guard_and_resume(tmp_path):
    cfg = LineageConfig(block_seed=77, arm="C", lang=LANG, schedule=SCHEDULE, budgets=BUDGETS, max_usd=1.0)
    lin = Lineage(cfg, MockModel(lambda *a: None), tmp_path / "C")
    oracle = Oracle(lin.block)
    lin.model = MockModel(oracle, cost_per_call=0.01)
    lin.caller.model = lin.model
    out = lin.run()
    assert out["stopped"] and lin.caller.spent <= 1.0
    done = sorted(p.parent.name for p in (tmp_path / "C").glob("g*/done.json"))
    assert done and "g2" not in done
    # rerun with a larger cap: resumes after the last completed generation, keeps the partial dir
    cfg2 = LineageConfig(block_seed=77, arm="C", lang=LANG, schedule=SCHEDULE, budgets=BUDGETS, max_usd=10.0)
    lin2 = Lineage(cfg2, MockModel(oracle, cost_per_call=0.01), tmp_path / "C")
    out2 = lin2.run()
    assert out2["stopped"] is None and out2["completed_generations"] == 3
    assert list((tmp_path / "C").glob("g*.partial-*"))
    st = json.loads((tmp_path / "C" / "g2" / "state_after.json").read_text())
    assert len(st["lineage"]) == 3
    # the resumed proposal used the improver accepted before the interruption
    resumed_props = [c for c in lin2.model.calls if c["purpose"] == "propose"]
    prev = json.loads((tmp_path / "C" / f"{done[-1]}" / "state_after.json").read_text())
    if resumed_props:
        assert prev["improver"] in resumed_props[0]["user"]


def test_same_scenes_and_order_in_every_arm(tmp_path):
    seen = {}
    for arm in ("A", "B", "C"):
        lin, _ = make(tmp_path, arm)
        lin.run()
        seen[arm] = [(e["phase"], e["scene_id"], e["sender"][0]) for e in events(lin)
                     if e["kind"] == "episode_started" and not e["phase"].startswith("selection")]
    assert seen["B"] == seen["C"]
    assert [x for x in seen["A"] if x[0] != "cold_start"] == [x for x in seen["B"] if x[0] != "cold_start"]


@pytest.mark.parametrize("arm", ["B", "C"])
def test_portuguese_lineage_end_to_end(tmp_path, arm):
    cfg = LineageConfig(block_seed=77, arm=arm, lang="pt-BR", schedule=SCHEDULE, budgets=BUDGETS)
    lin = Lineage(cfg, MockModel(lambda *a: None), tmp_path / arm)
    lin.model = MockModel(Oracle(lin.block, lang="pt-BR"))
    lin.caller.model = lin.model
    summary = lin.run()
    assert summary["completed_generations"] == len(SCHEDULE)
    sends = calls(lin, "send")
    assert sends and all("A cena: " in c["user"] and "The scene: " not in c["user"] for c in sends)
    assert all("The scene" not in c["user"] for c in calls(lin, "receive"))
