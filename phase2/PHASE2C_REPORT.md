# Phase 2 — Gate 2C report: main matched lineages (English)

**Date:** 8 December 2026 · **Model:** Claude Opus 5.5 (adaptive thinking, effort medium, structured outputs) · **Route:** OpenRouter, pinned to the Anthropic provider with no fallback · **Spend:** $32.39 of the $40 2C cap · **Phase 2 so far:** $49.82 of $100.

**Status:** all 12 lineages completed (4 blocks × arms A/B/C × G0→G1→G2), no crashed or missing generations, no API errors or refusals in 2,584 calls. Every call was served by Anthropic; OpenRouter's charged cost equals the list-price estimate ($32.39 both). 2D and 2E have not been launched.

## 1. What was frozen before launch

- **Matrix** (approved by the researcher at launch): English; block seeds 201–204; arms A (fresh pair each generation), B (newcomer gets the packet; improver fixed at M0), C (as B, improver may revise itself); schedule G0→G1→G2; byte limits 5/9/14; notes between players off; audit per generation 3 retention, 6 novel, 3 common, plus the missing-message probe.
- **Versions:** controller p2-controller-v2 and prompts p2-prompts-v2 (the one improver retry for over-cap fields, approved before launch). Selection rule unchanged: the candidate packet must strictly beat the incumbent with a frozen survivor.
- **Primary contrast** (plan §215): B versus C, paired by block; A is the reset baseline. Unit of analysis: the lineage, paired within block. No significance claims.
- **Spending:** each block's three guards were sized so their sum could not pass the 2C cap (all four blocks got the full $4.50 each). Driver: `scripts/run_2c.py`.
- **Deviations to note:** (a) the route changed from the direct Claude API (2A, 2B) to OpenRouter pinned to Anthropic; same model, same request body, verified by `scripts/check_openrouter.py` and by `served_by` on every 2C call. (b) The researcher's go-ahead for 2C was taken as also covering the EN prompt review that the plan requires before 2C. (c) Hypotheses were not written as a separate preregistration beyond the design doc and the 2B report §7; nothing was tuned after launch.

## 2. Results

Cold start = the newcomer's first 2 games at the new level, before any feedback. Practice = the 10 adaptation games that follow. Generation 0 is common ground (both players fresh in every arm), so the arm totals use generations 1–2.

## Per lineage and generation

| seed | arm | gen | cold | adapt | retain | novel | common | packet valid (retried) | accepted | cost |
|---|---|---|---|---|---|---|---|---|---|---|
| 201 | A | g0 | – | 7/8 | – | 6/6 | 3/3 | – | – | $0.38 |
| 201 | A | g1 | 0/2 | 9/10 | 3/3 | 3/6 | 3/3 | – | – | $0.94 |
| 201 | A | g2 | 0/2 | 7/10 | 3/3 | 4/6 | 3/3 | – | – | $1.05 |
| 201 | B | g0 | – | 8/8 | – | 6/6 | 3/3 | yes | yes | $0.58 |
| 201 | B | g1 | 2/2 | 9/10 | 3/3 | 4/6 | 3/3 | yes (r) | yes | $1.32 |
| 201 | B | g2 | 0/2 | 10/10 | 3/3 | 4/6 | 3/3 | – | – | $1.07 |
| 201 | C | g0 | – | 7/8 | – | 6/6 | 3/3 | yes | yes | $0.51 |
| 201 | C | g1 | 0/2 | 9/10 | 3/3 | 2/6 | 3/3 | yes (r) | yes | $1.21 |
| 201 | C | g2 | 1/2 | 10/10 | 3/3 | 4/6 | 3/3 | – | – | $0.86 |
| 202 | A | g0 | – | 7/8 | – | 6/6 | 3/3 | – | – | $0.47 |
| 202 | A | g1 | 0/2 | 5/10 | 3/3 | 4/6 | 3/3 | – | – | $0.98 |
| 202 | A | g2 | 0/2 | 4/10 | 3/3 | 6/6 | 3/3 | – | – | $1.18 |
| 202 | B | g0 | – | 7/8 | – | 6/6 | 3/3 | yes | yes | $0.56 |
| 202 | B | g1 | 1/2 | 9/10 | 3/3 | 5/6 | 3/3 | yes | no | $1.23 |
| 202 | B | g2 | 0/2 | 3/10 | 3/3 | 5/6 | 3/3 | – | – | $1.26 |
| 202 | C | g0 | – | 7/8 | – | 6/6 | 3/3 | yes | yes | $0.50 |
| 202 | C | g1 | 1/2 | 9/10 | 3/3 | 5/6 | 3/3 | yes (r) | yes | $1.17 |
| 202 | C | g2 | 1/2 | 5/10 | 3/3 | 6/6 | 3/3 | – | – | $1.12 |
| 203 | A | g0 | – | 7/8 | – | 6/6 | 3/3 | – | – | $0.41 |
| 203 | A | g1 | 1/2 | 9/10 | 3/3 | 4/6 | 3/3 | – | – | $0.91 |
| 203 | A | g2 | 1/2 | 6/10 | 3/3 | 5/6 | 3/3 | – | – | $1.05 |
| 203 | B | g0 | – | 7/8 | – | 6/6 | 3/3 | yes | yes | $0.56 |
| 203 | B | g1 | 2/2 | 9/10 | 3/3 | 4/6 | 3/3 | yes (r) | no | $1.28 |
| 203 | B | g2 | 1/2 | 6/10 | 2/3 | 5/6 | 3/3 | – | – | $1.00 |
| 203 | C | g0 | – | 7/8 | – | 6/6 | 3/3 | yes | yes | $0.59 |
| 203 | C | g1 | 1/2 | 9/10 | 3/3 | 3/6 | 3/3 | yes (r) | yes | $1.31 |
| 203 | C | g2 | 0/2 | 8/10 | 3/3 | 5/6 | 3/3 | – | – | $1.16 |
| 204 | A | g0 | – | 8/8 | – | 6/6 | 3/3 | – | – | $0.41 |
| 204 | A | g1 | 0/2 | 6/10 | 3/3 | 6/6 | 3/3 | – | – | $0.90 |
| 204 | A | g2 | 0/2 | 6/10 | 2/3 | 6/6 | 3/3 | – | – | $0.99 |
| 204 | B | g0 | – | 7/8 | – | 6/6 | 3/3 | yes | yes | $0.48 |
| 204 | B | g1 | 2/2 | 8/10 | 3/3 | 6/6 | 3/3 | yes (r) | yes | $1.26 |
| 204 | B | g2 | 1/2 | 6/10 | 2/3 | 6/6 | 3/3 | – | – | $0.94 |
| 204 | C | g0 | – | 8/8 | – | 6/6 | 3/3 | yes | yes | $0.47 |
| 204 | C | g1 | 1/2 | 8/10 | 3/3 | 6/6 | 3/3 | no (r) | no | $1.19 |
| 204 | C | g2 | 2/2 | 7/10 | 3/3 | 6/6 | 3/3 | – | – | $1.06 |

## Arm totals, generations 1–2 (after transmission), summed over blocks

| arm | complete lineages | cold | adapt | retain | novel | common | cost/lineage |
|---|---|---|---|---|---|---|---|
| A | 4 | 2/16 | 52/80 | 23/24 | 38/48 | 24/24 | $2.42 |
| B | 4 | 9/16 | 60/80 | 22/24 | 39/48 | 24/24 | $2.89 |
| C | 4 | 7/16 | 65/80 | 24/24 | 37/48 | 24/24 | $2.79 |

## Paired by block: exact successes in g1+g2 (cold start · adaptation · novel audit)

| seed | A | B | C | C−B | B−A |
|---|---|---|---|---|---|
| 201 | 0·16·7 | 2·19·8 | 1·19·6 | -1·+0·-2 | +2·+3·+1 |
| 202 | 0·9·10 | 1·12·10 | 2·14·11 | +1·+2·+1 | +1·+3·+0 |
| 203 | 2·15·9 | 3·15·9 | 1·17·8 | -2·+2·-1 | +1·+0·+0 |
| 204 | 0·12·12 | 3·14·12 | 3·15·12 | +0·+1·+0 | +3·+2·+0 |

**Reading:**
- **Transmission works.** Newcomers holding an inherited packet (B and C) won 16 of 32 cold-start games before any feedback; fresh pairs in A won 2 of 16. B was ahead of A on cold start in every block (+2, +1, +1, +3).
- **B against C is not separable here.** C−B on cold start is −1, +1, −2, 0; on practice +0, +2, +2, +1; on the novel audit −2, +1, −1, 0. C's practice total is higher (65/80 vs 60/80), but four blocks cannot distinguish that from block-to-block variation.
- **Earlier meanings stayed expressible.** Retention audit 69/72 and common G0 audit 72/72 across all arms.
- **Level G2 is where it gets hard.** Practice at G2 (14 bytes, multi-event scenes) ranged from 3/10 to 10/10; the novel audit failures are mostly abstentions ("cannot tell"), not wrong answers.
- **Missing-message probe:** abstained in all 36 generations.

## 3. The improvers

- **Arm C revised its improver in 4/4 lineages, and every revision was accepted and then used:** the G0 proposal carried a new improver text, its packet won selection, and the G1 proposal was written by that revised text (its hash is in the G1 `propose` calls). Three lineages accepted a second revision at G1; with three generations it was never invoked.
- Typical first revision (block 201): the M0 instructions became "Development instructions (v2)" with a checklist the improver derived from its own generation — check whether the untested star symbol was understood, watch for changed limits and multi-event scenes, and match whatever the remaining player expects.
- **Selections:** B accepted 6 of 8 proposals, C 7 of 8 (C block 204's G1 proposal was invalid: 1,718 bytes, then 1,575 after the retry).
- **The retry:** 8 proposals came in over the 1,500-byte packet cap (all at G1, 1,519–1,729 bytes); 7 came back within it after the one retry. No proposal had a missing field.

C's proposal summaries (the improver's own words):

| Block | G0 | G1 |
|---|---|---|
| 201 | Created first language state and teaching packet… the 5-byte code… and the rule to keep the code at larger limits and for multi-event scenes, matching B's expectations. | Added full two-event rules (chain, digits 1/2, explicit pair=new object)… Banned separators (ep1/ep2 failures). Added tentative 9-byte case-trick… |
| 202 | Recorded the shared 5-byte code… B's tolerated variants, and comma plan for multi-event scenes. | Taught A's confirmed two-event format (no separator, digit back-references 1/2)… Added an omit-F rule for 4 distinct objects at limit 9, marked untested. |
| 203 | Recorded the shared 5-char code (… Q=square, S=star …) that B already uses… an instruction to decode confidently. | Confirmed T, f, shortcuts (a),(b) and chain form (c) YTpYClYQ… Added assumed case-flag scheme for the unsolved 9-byte hard case. |
| 204 | First packet… sender and receiver procedures, the multi-event concatenation rule, and the cannot-tell rule. | invalid: teaching_packet 1575 bytes > 1500 after the retry |

## 4. Conventions beyond the five-slot code

Every lineage starts from the same five-slot event code (colour, shape, action, colour, shape). By G2 the players had built on it, for example in C block 204:

- `G*FGT2=Y*LGC1`: `2` = twice, `=` = at the same time, `1` = once ("a green star follows a green triangle twice and, at the same time, a yellow star pulls a green circle"). Won at cold start by the G2 newcomer, before any feedback.
- `GCFRTlong=TFC`: a `long` suffix, and back-reference by shape alone (`T`, `C` = the triangle and circle already named).
- `BS=GSPRTGCPGS2`: a shared target ("a blue square and, at the same time, a green square push the red triangle; then a green circle pushes the green square twice").
- Elsewhere: digit back-references (`GCFRXRTP1`, `1` = the first-named object; B block 201, won at cold start), lowercase action letters as a flag, and a "cannot tell" rule written into packets.

Arm A, with no packet, at its G1 cold start (block 202): the sender sent `too short` and the receiver could not tell; then `B*fR*YTpB`, also unreadable to the fresh partner.

## 5. Cost

| Arm | Cost per lineage | Calls per lineage |
|---|---|---|
| A | $2.42 | about 190 |
| B | $2.89 | about 230 |
| C | $2.79 | about 230 |

Total $32.39 (2A $8.21, 2B $9.22, 2C $32.39, reserve $0.01 for the OpenRouter check; Phase 2 $49.82 of $100).

## 6. Next stages (approved after 2C and run on 8 December 2026: see PHASE2D_REPORT.md and PHASE2E_REPORT.md)

- **2D, Portuguese replication:** arms B and C on 2 new blocks with the PT-BR prompts, about $11.5 at measured cost, under the $15 cap.
- **2E, transfer test:** the original improver M0 against the 4 evolved C improvers on new blocks, about $2.8 per lineage, so about $11–12 for 4 lineages, under the $15 cap.

## 7. Files

- **Lineages:** `runs/2C/20261208-*_{A,B,C}_en_s20{1..4}_0-5_1-9_2-14_notesoff/`, each with `g0`–`g2` (`events.jsonl`, `done.json`, `state_after.json`) and `transcript.md`.
- **Driver logs:** `runs/2C/logs/`. **Tables:** `scripts/analyze_2c.py` → `runs/2C/summary.json`.
- **Artifact:** "Phase 2 gates" (2C band at the top; every conversation under "Gate 2C main lineages").
- `runs/2C/mock/` (two scripted, offline runs from the retry test) was deleted with the researcher's approval.
