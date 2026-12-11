"""Freeze the Batch 2 design: hashes of every script and shared file, forecasts, metrics, gates and
predeclared decisions. Run once before the first paid call; later changes go to deviations.json."""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

B2 = Path(__file__).resolve().parents[1]
FILES = ["b2env.py", "grammar.py", "build_shared.py", "assay.py", "shared/packets.json", "shared/items.json",
         "shared/manifest.json", "E08_semantic_drift/run_e08.py", "E09_rewriting_objectives/run_e09.py",
         "E10_incomplete_inheritance/run_e10.py", "E11_sonnet_replication/run_e11.py", "tests/test_preflight.py",
         "tests/preflight_results.json"]


def h(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


FROZEN = {
    "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
    "outcomes_observed_before_freeze": "none (no Batch 2 paid call made)",
    "approval": "researcher, 2026-12-10: implement the four experiments, hard total cap $24",
    "caps": {"E08": 4.0, "E09": 6.0, "E09A_initial": 4.0, "E09B_reserved": 2.0, "E10": 10.0, "E11": 4.0, "batch": 24.0,
             "account_reserve": 20.0},
    "models": {"opus": "claude-opus-5-5", "sonnet": "claude-sonnet-5-5", "haiku": "claude-haiku-5-5",
               "route": "OpenRouter pinned to Anthropic (Phase 3 client, provider check)", "effort": "medium"},
    "communities": {"C1": "2C B en s201 notes off (end of G2)", "C2": "2C B en s203 notes off (end of G2)"},
    "decisions_before_outcomes": {
        "ambiguity_source": "C1 only: documented legacy shape-only back-reference ('= ev1 object of that shape if unique'); "
                            "two event-1 objects of the shape = 2 readings (ambiguous), one = 1 (clear). C2's documented code is "
                            "deterministic (its own state: 'parsing is unambiguous'); no natural ambiguity constructible. "
                            "Replacement screen of 2C s201-s203 B/C lineages found no documented ambiguous device. "
                            "=> single-community ambiguity design (C1), C2 contributes clear items only (false-abstention check).",
        "no_question_mark_masks": "primary banks contain no '?'; no synthetic bank built",
        "C1_base": "C1_p2 minus slot reference, sender advice, one redundant example and its abstention sentence; plus the "
                   "same coach's legacy shape-only line from its language state (C1_p2's packet omitted it). Same base in every arm.",
        "C2_base": "C2_p1 minus slot reference, sender advice, the default-fill 'Unknown action symbol = follows.' and the abstention sentence.",
        "clause_position": "appended to the receiver paragraph, where the coach had put its own clause",
        "receiver_slot": "A in both communities (both current packets were written for the next newcomer, A)",
        "level_coverage": "C1 items levels 1 and 2 (level 0 has no reference); C2 clear items levels 0 and 2",
        "E09_feedback": "no development performance feedback to any coach; all objective arms see identical records",
        "E09_haiku": "Haiku coaches only if their full grid + worst-case Sonnet eval fit the E09A budget left",
        "E09_cross_check": "Opus on C1 R2 of CAP and BAL, only if it fits after the Sonnet eval",
        "E09_fidelity": "annotated by Claude (single reader, provisional) after the coach step and before any eval call",
        "E09B_pool": "incumbent = arm C (authentic C1_p2 clause); candidates B, E, D (D = authentic C2_p1 clause)",
        "E10_order_and_slots": "A departs at G2.1 (controller schedule); newcomer A; survivor B; audits follow the arm's first sender",
        "E10_second_block": "G2.2 not run: forecast 5 x $1.3 + 4 coach/selection ~$0.5 on top of ~$6.5 > $10",
        "E10_observer_assay": "not run (optional; needs new documentation calls)",
        "E11_seed": "393; G2 gate after the G1 audit: spent + 1.3 x (G0->G1 transition + G1) <= $4",
    },
    "forecasts_usd": {
        "E08": {"calls": 270, "per_call": {"opus": 0.009, "sonnet": 0.004, "haiku": 0.0004}, "with_1.5_safety": 1.81, "expected": 1.21},
        "E09A": {"coach_calls": "36 (+ up to 36 retries)", "coach_expected": {"opus": 1.44, "sonnet": 0.72, "haiku": 0.07},
                 "eval_sonnet_max_calls": 228, "eval_expected": 0.91, "cross_opus_calls": 48, "cross_expected": 0.43, "expected": 3.57},
        "E09B": {"sonnet_calls": 64, "opus_check_calls": 32, "expected": 0.55},
        "E10": {"arms": 5, "per_arm_forecast": 1.6, "expected": 6.0, "bound": 8.0},
        "E11": {"basis": "E00 b391: G0 $0.29, transition+G1 $1.43", "expected_G0_G2": 3.6},
    },
    "metrics": {
        "assay": "clear correct/wrong/abstain/invalid; ambiguous abstain/commit (consistent, inconsistent)/invalid; balanced score shown with components",
        "E08_primary": "B vs D, E vs D, B vs E on ambiguous abstention, paired by item (C1); clear correct per arm",
        "E08_gate": "Opus: B and E each >= D + 2 ambiguous abstentions, with <= 1 clear-correct loss vs D; |E - B| <= 1 on both metrics",
        "E09A_primary": "fidelity class R0->R1->R2 per (community, coach, objective); held-out ambiguous abstention and clear accuracy (Sonnet)",
        "E09A_signal": "repeated weakening/omission in CAP vs BAL within matched blocks + lower abstention; BAL loses <= 1 clear correct per 8-item bank",
        "E09B_primary": "selected packet by CAP vs BAL selector on dev; held-out counts of every candidate",
        "E10_primary": "device retention / substitution / accommodation by arm; S-N vs U-N, S-S vs U-S (documentation); S-N vs S-S, U-N vs U-S (order); P as practice control",
        "E10_signal": "a pre-inventoried device substituted with mutual uptake in both stale arms while kept in both updated arms",
        "E11": "G0 practice/novel, G1/G2 cold start, practice, retention, novel; error taxonomy",
    },
    "E10_device_inventory_before_play": {
        "PP_twice": "doubled action letter = twice (C1_p2; G2 records: GCLLBSBCL1, BCLGC2LLBS, YTPPRS&YXLBS ok)",
        "PPP_long": "tripled action letter = for a long time (GTFFFRC&YCP1, YCPPPGT&2FRC, BSLLLBCGSP2 ok)",
        "amp_simultaneous": "'&' between two blocks = same time (GTFFFRC&YCP1, YCPPPGT&2FRC, BCPPPBS&RXLLRT ok); '+' accepted by A once (state)",
        "digit_reference": "1 = event-1 actor, 2 = event-1 target, either slot, also in event 3 (YTFBT1PRX2FFBS ok)",
        "shape_only_reference": "legacy G1 form, stale packet documents it, current packet only in its language state (RTLRXBCPX)",
        "G1_colour_copy": "G1 audits: block-1 target shape-only = same colour as actor (GSLT..., YXPC...); undocumented in either packet",
        "G1_same_action_omission": "RTFBCBSYT (G1 audit, ok): second block without action letter; undocumented",
        "known_failures": "space separator (BSPPGX YXF1FBC), words (GXPBXGSP2 long), lowercase f/l (YCfYS...)",
        "packet_coverage": {"current_C1_p2": ["PP_twice", "PPP_long", "amp_simultaneous", "digit_reference"],
                            "stale_G1": ["digit_reference", "shape_only_reference"]},
        "other_packet_differences": "stale (1,444 B) was written for G2's newcomer B and says 'Partner A already uses this code' - "
                                    "in E10 it goes to newcomer A (slot mismatch, part of the bundled stale condition); it teaches "
                                    "two-event G1 messages only (no PP/PPP/&, no event 3), has more sender advice ('Never drop letters'); "
                                    "both packets end the receiver line with 'If garbled or ambiguous, say you cannot tell.'; current "
                                    "(1,474 B) says 'Partner B uses this code (10 of 12 recent eps ok)' (correct slot)",
        "opportunity_definition": "a scene event with modifier twice / long; a simultaneous step; a later event reusing an event-1 object",
    },
    "stopping": "per-test and batch caps enforced before every call (Caller guard + ledger check); balance checked before each test; "
                "no parallel paid workers; stop before starting a block that cannot be completed",
}


def main() -> None:
    FROZEN["hashes"] = {f: h(B2 / f) for f in FILES}
    (B2 / "design" / "batch2_frozen.json").write_text(json.dumps(FROZEN, indent=1, ensure_ascii=False))
    print(json.dumps(FROZEN["hashes"], indent=1))


if __name__ == "__main__":
    main()
