# E11: Can Sonnet sustain a complex emergent language? (block 393)

- **Spend:** $3.40 of $4, 519 Sonnet calls, completed G0, G1 and G2.
- **Frozen continuation gate**, checked after the G1 audit: spent $1.76 + 1.3 × $1.41 = $3.59 ≤ $4.00, so the run
  continued to G2.
- **Provider refusals:** 2, both in G1→G2 transition receive calls; none in practice or audit (see §5).
- **Memory rewrites rejected:** 0.

## Question and prior work

- **E00 (Batch 1),** Sonnet on block 391:
  - G0: practice 11/12, novel 8/8;
  - G1: cold start 0/4, practice 6/14, novel 4/8, many "cannot tell" answers.
  - G2 was never run.
- **Question:** does a second seed reproduce that pattern, and can Sonnet keep a code through G2 (14 bytes, level 2)?
- **Configuration:** E00's `run_3b.config` (arm B, fixed M0 coach, memory 2,500, packet 1,500, budgets 5/9/14 B,
  the same system rule and feedback). Only `n_generations=3` differs. `tests/` check the reconstruction.
- **Seed rule:** block 393 was chosen before any result, by the rule in `run_e11.py`.

## Trajectory (observation)

**Matched/unmatched labels.** E00 is the same configuration on a different seed, so it is a matched configuration
but not matched scenes. There is **no matched Opus or Haiku run on block 393**: historical Opus 3B and Haiku 3X
used block 391, so every model comparison here is unmatched.

| | E00 Sonnet b391 | **E11 Sonnet b393** |
|---|---|---|
| G0 practice | 11/12 | **8/12** (1 abstain, 3 wrong attribute) |
| G0 novel / common | 8/8, 3/3 | **8/8, 3/3** |
| G0→G1 selection (incumbent vs candidate) | 1/4 vs 4/4 | **0/4 vs 4/4** |
| G1 cold start | 0/4 | **1/4** |
| G1 practice | 6/14 | **8/14** |
| G1 retention / novel | 4/4, 4/8 | **4/4, 6/8** |
| G1→G2 selection | – | **2/6 vs 5/6** |
| G2 cold start | not run | **2/4** |
| G2 practice | not run | **11/14** |
| G2 retention / novel / common | not run | **3/4, 5/8, 3/3** |

**Cost:**
- G0 practice $0.28;
- G0→G1 transition plus G1 $1.41;
- G1→G2 transition plus G2 about $1.71.

That is about $0.11 per successful cold-start or practice game (30 successes).

## The language, generation by generation (actual messages)

### G0 (5 bytes)

**The code.** The partners settled on uppercase colour, uppercase shape, lowercase action, uppercase colour,
uppercase shape: `RQlBC` = red square pulls blue circle.
- Actions: `u` = push, `l` = pull, `f` = follow.
- Shapes: `Q` = square and `X` = star.

**How it got there.**
- Early failures came from the **star/square collision on `S`**:
  - `GSuRC` (square) was read as a star;
  - `RSlBC` (star) was read wrongly.
- This is the same collision that broke Haiku in 3X. E00's Sonnet avoided it from the start by choosing `q`/`s`.
- The coach's packet codified the repair: "NEVER use S (it was confused between square and star and caused
  failures)."

E00's Sonnet code put the *case* on the shapes; this one puts the case on the *actions*. It is a different design with
the same idea: letter case marks the slot.

### G1 (9 bytes; two events need 10)

**The newcomer (A@g1, with the packet) invented two systematic compressions, and both worked:**
- **(a) Factoring out a shared action:** the action letter is written once, in front.
  - `fYCGQGTYQ` = yellow circle follows green square, then green triangle follows yellow square ✓.
  - `uYTRCYTYX` ✓.
- **(b) Dropping the second actor's colour** when it repeats.
  - `YTlRCTuYX` = yellow triangle pulls red circle, then [yellow] triangle pushes yellow star ✓.

**The survivor (B@g0) improvised one-off forms**, and they mostly failed (2 of its 9 G1 sends succeeded):
- a comma: `YXlRX,fYQ`;
- `=`: `BTlGTYXf=`;
- a dropped actor: `YTfBTlYX`;
- a stray letter: `BXBQBCYQm`;
- truncation: `YQfGCGQuR`, `YXfRCRQuY`.

The newcomer as sender succeeded 7 of 9 times (one failure was over the budget).

**The G1→G2 coach packet** (1,447 B) documents (a) and (b) as "partner A's formats". It adds, for the remaining case:
"(c) Different actions and different actor colours: no known working format; failed before."

### G2 (14 bytes, level 2: frequency, duration, simultaneity)

**A@g1, now the survivor, coined a digit suffix for manner in its first message:** `YXuGT1GTlRX2`.
- `1` = once, `2` = twice, `3` = for a long time.
- `&` marks simultaneity: `RCfYC2&RTfRC1`.

**The newcomer B@g2 had a packet that defines no digits.**
- It refused that first message.
- After the feedback, its own first send already used the digits: `GTuBX1BTuGTLs` (refused because of the trailing
  `Ls`).
- Its second send, `GCfBC1GTlRC3`, succeeded.

**From then on both players used the digit system:**
- `BTfYQ3BTfYT1`, `GCuYX1RQlYX2`, `RQlGQ1GTuRT3` and so on;
- practice 11/14.

**These G2 devices appear in no packet.** The lineage ends at G2, so the coach never documented them. This is the
same documentation lag as Batch 1 E02.

**Contrast with C1:** in the Opus community the digits `1`/`2` mean *back-reference* (event-1 actor/target). In this
Sonnet lineage they mean *frequency*. The same symbols took a different grammatical function.

## Error taxonomy (observation; my classification from the transcripts)

| Type | Examples | Count (all 14 failed cold-start and practice games, G1–G2) |
|---|---|---|
| Sender truncation to fit the budget (last letter dropped), so the message really is underspecified; receiver abstained (appropriate) | `YQfGCGQuR`, `BTuRXYQfG` | 2 |
| …and the receiver committed anyway (wrong) | `YXfRCRQuY` (target shape missing; receiver guessed) | 1 |
| Undocumented one-off compression | survivor: `YXlRX,fYQ`, `BTlGTYXf=`, `YTfBTlYX`, `BXBQBCYQm`, `flYXGTBT` (wrong); newcomer: `ufRQYTYXR` | 6 |
| A new device on first exposure | `YXuGT1GTlRX2`, `GTuBX1BTuGTLs` (G2 cold start) | 2 |
| **Clear message refused** after the convention changed | `GTfRX` (G2 ep14, plain 5-byte event without a digit; receiver A had introduced digits) | 1 |
| Over budget | `GTuRXRXuGX` (10 > 9) | 1 |
| Invalid answer | `GXlYQ1GXlGQ34` (simultaneous + long) | 1 |

G0 is separate: 3 wrong-attribute failures from the star/square collision (`GSuRC`, `RSlBC`, `YTlYS`) and 1 abstention.

**[interp] Explanations, each plausible and untested:**
- E00's dominant error, refusing unfamiliar compressed forms, recurs. Most of the refusals here (7 of 10) followed
  undocumented forms or a device on first exposure. Only 2 followed messages that really were missing information.
- The one clear-message refusal looks like over-regularisation. Once `1` marked "once", a digit-less event may have
  looked incomplete.

## Interpretation

- **[obs]** On this seed Sonnet built a G0 code (novel 8/8) and kept a functioning code through G2:
  - practice 11/14;
  - novel 5/8;
  - retention 3/4;
  - no collapse.
- **[obs]** The G1 dip (cold start 1/4, practice 8/14) reproduced E00's pattern (0/4, 6/14). The receivers' main
  failure was again abstention, not wrong answers.
- **[interp] Mechanism.** One player, A, produced every systematic device in this lineage: the G1 factoring and
  dropped colour as a newcomer with a packet, and the G2 digits and `&` as a survivor.
  - The other G1 player's ad hoc forms failed.
  - The G2 newcomer adopted A's digits after a single failed reception with feedback.
  - This resembles E10: the form that is demonstrated first and *consistently* becomes the convention, whether or not
    a packet documents it (the G2 digits were documented nowhere).
- **Verdict on viability:** **feasible as a lower-cost model for longitudinal work, with a clear failure mode** —
  receivers over-abstain when budgets tighten. That interacts with the uncertainty rule, which is the behaviour
  under study, so Sonnet studies must count clear-message abstention separately (as done here).
  - Two seeds do not establish a capability threshold.
  - Nothing here supports a claim that Sonnet is better or worse than Opus or Haiku on block 393 (no matched run).

## §5 Unexpected: provider refusals

- Two receive calls in the G1→G2 transition (one replay-job evaluation, one community-test game) ended with
  `stop_reason=refusal; category=reasoning_extraction`.
- Each returned an otherwise ordinary answer form.
- The prompts ask only for a JSON scene answer, with no request for reasoning. These look like false positives of a
  provider-side classifier.
- The controller scored them as failures in those transition games (G1 community test 2/4; job evaluation). No
  practice or audit call was affected, and no repair or retry was made.
- **Confound:** these refusals lowered the transition scores, so they could have affected packet selection. The
  candidate still won (5/6 vs 2/6).

## Confounds and limits

- One new seed.
- Matched to E00 by configuration, not by scenes.
- The taxonomy is my single-reader classification.
- G2's packet is unchanged from G1 (no transition after the last generation), so G2 shows use of the G1 packet plus
  in-game invention.

## Files

- `runs/20261210-164816_sonnet_b393/`:
  - `shared/g0_b393` (G0 practice and audit);
  - `sonnet_B_b393/g0..g2/events.jsonl` (transitions and generations);
  - `state_after.json` (packets and memories);
  - `run_summary.json`.
- `../analysis/e11_summary.json`.
