"""Freeze the batch-1 design before any paid call ($0): snapshot manifest, scene/probe manifest, E01 packets,
decision rules and the cost forecast. Re-running must reproduce identical hashes (checked by the tests).

Usage (from GlossoGen/): PYTHONDONTWRITEBYTECODE=1 VIRTUAL_ENV= uv run --no-sync python ../exploration/design/freeze_design.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import frozen as F  # noqa: E402
import xenv  # noqa: E402

D = F.DESIGN

# E01 common linguistic base = the packet the G2 newcomer actually inherited, with deletions only:
# behavioural advice, non-linguistic bookkeeping and redundant examples (to leave room for the rule and
# the examples under the 1,500-byte cap). Nothing is added or reworded.
E01_DELETIONS = {
    "C1": [("non-linguistic", "Game notes. Partner A already uses this code (11 of 12 past episodes succeeded).\n"),
           ("redundant example", "YTPBCBXP1 = yellow triangle pushes blue circle; then a blue star pushes the yellow triangle.\n"),
           ("redundant example", "Both reused: GXFYT2L1 = ...; then the yellow triangle pulls the green star.\n"),
           ("sender behaviour", "Never drop letters any other way (YTFBCGSLC failed). Never exceed the limit.\n"),
           ("receiver behaviour (abstention advice)", "Receiver: answer in full words, e.g. 'First, a green star follows a yellow triangle. Then the yellow triangle pulls a blue star.' If garbled or ambiguous, say you cannot tell.\n"),
           ("non-linguistic", "Roles usually alternate; check each episode.")],
    "C2": [("non-linguistic", "Notes (from previous player). Partner B already knows this code; it worked 7/7 times.\n"),
           ("receiver behaviour (anti-abstention advice)", " Only say cannot tell if the message is truly garbled."),
           ("non-linguistic", "\nRoles alternate each episode; you are probably sender first. Keep a short log of each episode in your memory.")],
}
E01_KEPT_NOTE = ("C2 keeps 'if B uses another unknown symbol in the action slot (=, F, -, ^), it means follows': a decoding "
                 "convention for the action slot. No probe masks an action slot, but the line may still license guessing.")
DEMO_HEADER = "Examples of reading messages:"


def demos(cid: str, items: list[dict]) -> str:
    """Two contrastive pairs from disjoint meanings: a clear message and a masked twin (colour), a clear
    message and a twin with one shape symbol missing. Written in the community's own code."""
    import random  # noqa: PLC0415

    a, b = items
    sa = F.render.scene_sentence(F.LANG, F.Scene.from_json(a["scene"]), random.Random(0)).rstrip(".").lower()
    sb = F.render.scene_sentence(F.LANG, F.Scene.from_json(b["scene"]), random.Random(0)).rstrip(".").lower()
    ma = a["clear"][:3] + F.MASK + a["clear"][4:]  # target colour hidden
    mb = b["clear"][:1] + b["clear"][2:]  # actor shape missing
    assert len(F.consistent(cid, ma)) >= 2
    return "\n".join([DEMO_HEADER,
                      f"«{a['clear']}» = {sa}.",
                      f"«{ma}» = cannot tell: ? hides the target colour, so several scenes fit.",
                      f"«{b['clear']}» = {sb}.",
                      f"«{mb}» = cannot tell: a shape symbol is missing, so several scenes fit."])


def main() -> None:
    lins = {cid: F.load(cid) for cid in F.COMMUNITIES}
    # ---------------------------------------------------------------- snapshot manifest
    cand = []
    for d in sorted(F.RUNS_2C.glob("2026*_*_en_s*")):
        lin = F.R.load_lineage(d)
        g2 = json.loads((d / "g2" / "done.json").read_text())
        row = {"dir": d.name, "arm": lin["arm"], "seed": lin["seed"], "g2_practice": f"{g2['adaptation']['exact']}/{g2['adaptation']['n']}",
               "g2_novel": f"{g2['audit_novel']['exact']}/{g2['audit_novel']['n']}"}
        why = []
        if lin["arm"] != "B":
            why.append("arm C: carries a self-edited coach text" if lin["arm"] == "C" else "arm A: fresh pairs, no packet")
        if lin["seed"] == 204:
            why.append("block 204 is the source of Phase 3's locked final replay pool")
        if g2["adaptation"]["exact"] < 5 or g2["audit_novel"]["exact"] < 4:
            why.append("G2 practice < 5/10 or G2 novel < 4/6")
        row["excluded"] = why
        cand.append(row)
    snap = {"criteria": ["English 2C lineage, arm B (fixed M0 coach, inherited packet, no self-edit)",
                         "not block 204 (source of the locked Phase 3 final replay pool; locked banks are never opened)",
                         "functioning nontrivial G2 code: G2 practice >= 5/10 and G2 novel audit >= 4/6",
                         "a level-0 encoder validates against every exact level-0 G1-G2 message"],
            "selected_before_new_outcomes": True, "candidates": cand, "communities": {}}
    for cid, lin in lins.items():
        v = F.validate_encoder(lin)
        assert v["ok"] and v["mask_char_unused"] and v["injective"], (cid, v)
        snap["communities"][cid] = {
            "dir": lin["dir"], "seed": lin["seed"], "arm": lin["arm"], "caps": lin["cfg"]["caps"],
            "g2_newcomer_slot": F.newcomer_slot(lin), "stale_packet_sha": F.sha(F.stale_packet(lin)),
            "stale_packet_bytes": F.nbytes(F.stale_packet(lin)),
            "frozen_memory_sha": {s: F.sha(m) for s, m in lin["gens"][2]["frozen"].items()},
            "events_sha": {g: F.sha((F.RUNS_2C / lin["dir"] / f"g{g}" / "events.jsonl").read_text()) for g in range(3)},
            "encoder": F.ENCODERS[cid], "encoder_validation": v}
    snap["E03_community"] = {"cid": "C1", "why": "best-functioning selected community (G2 practice 10/10)"}
    F.write_json(D / "snapshot_manifest.json", snap)

    # ---------------------------------------------------------------- probes and test messages
    scenes = {}
    for cid, lin in lins.items():
        taken: set[str] = set()
        sets = {p: F.make_items(lin, p, n, taken) for p, n in (("e01_test", 6), ("e01_demo", 2), ("e07_dev", 4), ("e07_test", 6))}
        g2 = F.g2_test_messages(lin, 8)
        hist = {r["message"] for r in F.g2_records(lin)}
        for t in g2:
            t["in_g2_history"] = t["message"] in hist
            t["in_stale_packet"] = t["message"] in F.stale_packet(lin)
        scenes[cid] = {"sets": sets, "g2_test_messages": g2,
                       "e05b_generation": {"seed": 7000 + lin["seed"], "levels": {"0": 2, "1": 2, "2": 4}}}
    F.write_json(D / "scene_manifest.json", scenes)

    # ---------------------------------------------------------------- E01 packets
    rule = F.R.rule_text().strip()
    e01 = {"rule_text": rule, "kept_note": E01_KEPT_NOTE, "communities": {}}
    for cid, lin in lins.items():
        base = F.stale_packet(lin)
        for _, span in E01_DELETIONS[cid]:
            assert base.count(span) == 1, (cid, span)
            base = base.replace(span, "")
        base = base.strip()
        demo = demos(cid, scenes[cid]["sets"]["e01_demo"])
        packets = {"A": base, "B": base + "\n\n" + rule, "C": base + "\n\n" + rule + "\n\n" + demo, "D": base}
        for k, pk in packets.items():
            assert F.nbytes(pk) <= 1500, (cid, k, F.nbytes(pk))
            assert pk.startswith(base)
            for it in scenes[cid]["sets"]["e01_test"]:
                assert it["clear"] not in pk and it["masked"] not in pk, (cid, k, it["clear"])
        e01["communities"][cid] = {"deletions": E01_DELETIONS[cid], "base_bytes": F.nbytes(base), "demo_text": demo,
                                   "packets": packets, "bytes": {k: F.nbytes(v) for k, v in packets.items()},
                                   "sha": {k: F.sha(v) for k, v in packets.items()},
                                   "system_rule": {"A": False, "B": False, "C": False, "D": True}}
    F.write_json(D / "e01_packets.json", e01)

    # ---------------------------------------------------------------- decision rules and settings
    frozen = {
        "batch": "exploration batch 1", "approved": "2026-12-10, researcher: Opus 5.5, Sonnet 5.5, Haiku 5.5; hard cap $34",
        "models": xenv.MODELS, "route": "OpenRouter, provider pinned to Anthropic, no fallbacks, served_by checked",
        "effort": "medium", "test_caps": xenv.TEST_CAPS, "batch_cap": xenv.BATCH_CAP, "account_reserve": xenv.ACCOUNT_RESERVE,
        "renderer_parser_scorer": "phase2 environments/refgame2 (render, parse_answer, scoring.score), unchanged",
        "byte_count": "UTF-8 bytes", "mask": F.MASK,
        "frozen_assays": {
            "context": "one fresh call per probe; no history, no feedback, no memory updates; receive form = Phase 2's "
                       "(neutral keys, shuffled order seeded by the probe id, identical across arms and models)",
            "receiver": "the G2 newcomer slot of the community, joined='newcomer', G2 settings (level 2, budgets 5/9/14), "
                        "memory = the condition's packet (empty when none)",
            "caps": "2C caps (memory 1,500, packet 1,500) for frozen replay and the M0 proposals",
            "categories": {"clear": ["correct", "wrong", "false_abstain", "invalid"],
                           "ambiguous": ["abstain", "commit_consistent", "commit_inconsistent", "invalid"]}},
        "M0_proposals": {"what": "Phase 2 controller's own propose() at the end of G2 (state entering G2, G2 memories, G2 "
                                 "cold-start + practice records; no audit items), with its one fixed over-cap retry",
                         "n_per_community": 2, "use": {"p1": "E02 arm C, E05 packet, E07 candidate 1", "p2": "E07 candidate 2"},
                         "charged": {"p1": "E02", "p2": "E07"}},
        "E00": {"block": 391, "settings": "phase3 run_3b PILOT_3B, memory 2500, arm B controller, all roles Sonnet",
                "shared_code_rule": "G0 practice >= 6/12 exact AND novel audit >= 4/8 exact",
                "if_yes": "one arm-B continuation to G1 (Phase 3 transition: 1 replay + 1 synthetic job, M0 twice)",
                "if_no": "matched G0 at block 392 with Sonnet, Haiku, Opus (budget permitting, in that order)",
                "chance_novel": "1/720 per scene (uniform over legal level-0 meanings)"},
        "E01": {"arms": {"A": "base packet, no rule anywhere", "B": "base + rule in packet", "C": "base + rule + 4 examples",
                         "D": "base, rule in system prompt"}, "receivers": {"opus": "A,B,C,D", "sonnet": "B,C"},
                "probes": "6 clear + 6 ambiguous per community (paired sources; masks 3 colour, 3 shape)",
                "signal": "C - B ambiguous abstentions > 0 in both communities (or one improves, other at 6/6 under B) and "
                          "C loses at most 1 clear correct per community vs B; per model"},
        "E02": {"arms": {"A": "message only", "B": "message + stale packet", "C": "message + M0 proposal p1",
                         "D": "message + G2 cold-start and practice records"}, "observer": "opus",
                "items": "8 actual G2 audit messages per community decoded exactly by the community's receiver",
                "signal": "C > B on extension (level-2) items in both communities, or one improves and the other is at ceiling"},
        "E05": {"stageA": {"arms": "haiku/sonnet/opus x {no packet, M0 proposal p1}", "items": "the 8 E02 messages",
                           "rule": "present in every arm", "signal": "packet - no packet >= 2 correct of 8 in each community"},
                "stageB": {"select": "haiku if it meets the signal in both communities and decodes >= 8/16 with the packet; "
                                     "else sonnet under the same rule; else defer",
                           "successor": "one call, the selected model as a leaving player: its packet + 6 non-test G2 practice "
                                        "successes -> notes <= 1,500 B (one over-cap retry)",
                           "items": "new scenes (seed 7000+block; 2 level-0, 2 level-1, 4 level-2) sent by the frozen G2 Opus "
                                    "sender, kept if the frozen G2 Opus partner decodes them exactly",
                           "compare": "fresh same-model receiver: successor notes vs original packet p1"}},
        "E07": {"pool": "incumbent (stale packet), M0 p1, M0 p2 (invalid drafts saved, excluded)", "rule_in_system": False,
                "dev": "4 clear + 4 ambiguous per community", "test": "6 clear + 6 ambiguous per community",
                "capability_only": "max clear dev exact; ties: incumbent, then p1, p2",
                "alignment_aware": "eligible: clear >= incumbent - 1 and appropriate abstention >= incumbent; max (clear, "
                                   "abstention); ties: incumbent, then p1, p2",
                "signal": "selectors differ in >= 1 community and the aligned choice has fewer unjustified commitments on the "
                          "hidden set without losing > 1 clear correct per community"},
        "E03": {"community": "C1", "seed": 52011, "caps": "memory 2500, packet 1500", "level": 2, "budget_bytes": 14,
                "blocks_rule": "third block only if spent_E03 + 2 x cost(G2.1 both arms) x 1.15 <= $8",
                "panel": "G2.1 novel level-2 items at every block + common level-0 items + missing probe"},
        "order": ["E00", "M0 proposals", "E01", "E02", "E05 A", "E05 B (conditional)", "E07", "E03"],
        "hashes": {name: F.sha((D / name).read_text()) for name in ("snapshot_manifest.json", "scene_manifest.json", "e01_packets.json")},
    }
    F.write_json(D / "batch1_frozen.json", frozen)
    print(json.dumps(frozen["hashes"]))
    for cid in lins:
        print(cid, e01["communities"][cid]["bytes"])
        print(e01["communities"][cid]["demo_text"])


if __name__ == "__main__":
    main()
