# E12 pilot: honest refusals at selection, replayed without the honesty rule

**Approval:** approved by the researcher on 2026-12-10 (a $1 pilot).
**Spend:** $0.5623 for 51 calls; ledger in `ledger.jsonl`.
**Run folder:** `runs/20261210-195144_pilot_ruleoff/`.
**Scripts:** `e12_pilot.py` (runner) and `analyse_pilot.py` (analysis).

## What was replayed

The pilot covers every logged selection reception that meets three conditions:
- the staying player sent the **same message** to both newcomers;
- the newcomer with the **old notes** said "cannot tell";
- the newcomer with the **updated notes** decoded the message exactly.

That gives 51 receptions from 29 selection steps (39 steps exist in total; one duplicated folder was dropped).

Each reception was replayed once:
- **System prompt:** the logged prompt minus one paragraph, the fixed honesty rule (English or Portuguese).
- **User prompt:** unchanged, including the notes, memory and message.
- **Answer form:** rebuilt from the logged field order. It still offers "cannot tell".
- **Model:** the same model at effort medium, on the same Anthropic-pinned route.
- **Scoring:** the project's own `parse_answer` and `score`.

## Validation, done before any spending

| Check | Result |
|---|---|
| Rescoring all 393 logged selection receptions from their logged replies | 0 mismatches |
| Rule paragraph found in each of the 51 system prompts | exactly once in every prompt |
| System-prompt hashes | match |
| Phase 2 vs Phase 3 answer-form texts (English and Portuguese) | identical |
| Reimplemented selector rank reproduces the logged decision | all 29 steps |

## Results (observation)

| Model | n | Correct guess | Wrong guess | Still "cannot tell" |
|---|---|---|---|---|
| Opus, English | 26 | 18 | 8 | 0 |
| Opus, Portuguese | 15 | 10 | 3 | 2 |
| Sonnet | 6 | 0 | 0 | 6 |
| Haiku | 4 | 0 | 0 | 4 |
| **All** | **51** | **28** | **11** | **12** |

- **Opus:** without the rule, 39 of its 41 refusals became answers. 28 were correct and 11 were confident errors.
  - Example: `BCuRS` (true scene: a blue circle pushes a red star) was answered as "red square". The S was read as square, the same star/square ambiguity seen earlier.
- **Sonnet and Haiku:** they refused again in every case. For these models the rule changed nothing here.

**Selection decisions.** Only the 51 replayed receptions were changed; every other reception keeps its logged outcome.
- 3 of the 29 decisions reverse: the updated notes are no longer strictly better, so the old notes would be kept.
- Summed over the 29 steps, the old notes' exact score rises from 48 to 76; the updated notes score 135.
- The documentation advantage therefore shrinks from 87 to 59, about a third smaller.

## Interpretation (hypothesis-level; pilot only)

For Opus, the honesty rule enlarges the measured advantage of updated documentation. Most refused messages could in fact be decoded with the old notes, so the selector's preference for updated notes partly reflects honesty, not only readability.

Removing the rule buys this at a price: 11 of 39 Opus answers (28%) were confident errors.

Sonnet and Haiku refuse with or without the rule.

## Control: same 51 receptions, rule kept (run `runs/20261210-200431_pilot_rulekept/`, $0.5440)

The control was approved by the researcher on 2026-12-10. It uses the logged system prompt unchanged (hash identical), and everything else as in B.

**Paired outcomes for Opus (n = 41).** Rows are A (rule kept), columns are B (rule removed).

| A \ B | Correct | Wrong | Cannot tell |
|---|---|---|---|
| Correct | 7 | 1 | 0 |
| Wrong | 0 | 1 | 0 |
| Cannot tell | 21 | 9 | 2 |

| Model | A: rule kept | B: rule removed |
|---|---|---|
| Opus (41) | 8 correct, 1 wrong, **32 cannot tell** | 28 correct, 11 wrong, **2 cannot tell** |
| Sonnet (6) | 6 cannot tell | 6 cannot tell |
| Haiku (4) | 4 cannot tell | 4 cannot tell |

**Selection, recomputed from the logged scores with only the 51 receptions changed (29 steps):**

| | Logged | A: rule kept | B: rule removed |
|---|---|---|---|
| Old-notes exact, summed | 48 | 56 | 76 |
| Updated-notes exact, summed | 135 | 135 | 135 |
| Documentation gap | 87 | **79** | **59** |
| Decisions that would keep the old notes | 0 of 29 changed | 1 | 3 |

## Reading (pilot; one sample per reception per condition)

- **For Opus, the refusals are caused by the rule, not by chance.**
  - With the rule kept, 32 of 41 refused again.
  - Without it, 30 of those 32 became answers: 21 correct and 9 wrong.
- **For Sonnet and Haiku, the rule changes nothing here.** They refuse either way.
- **Effect on selection (Opus):** the rule makes the selector's measured advantage for updated notes about a third larger (79 vs 59). It changes only 2 of 29 decisions, because the updated notes still win in most steps without it.
- **Cost of removing the rule:** 11 of 39 Opus answers (28%) were confident errors, against 1 of 9 with the rule.

## Still open

1. **One sample per reception per condition.** More samples would give intervals.
2. **Only the 51 targeted receptions were replayed.** Other receptions in the same steps keep their logged outcomes.
3. **The Opus steps come from a few lineages** (Phase 2 2B/2C/2D and Phase 3; E00/E11 are the Sonnet steps).

---

# E12 full replay: all 393 selection receptions × 2 conditions

**Approval:** approved by the researcher on 2026-12-10 (all 393 receptions × 2 conditions, 4 workers in parallel). The researcher later lifted the expense cap for this run; the run finished under its $9 guard anyway, with nothing skipped.

**Run:** `runs/20261210-201724_full_AB/`, 786 calls, **$7.6045**, 0 exceptions.
**Scripts:** `e12_full.py` (runner) and `analyse_full.py` (analysis); the full analysis output is in `full_analysis.txt`.

**Design.** Every reception in all 39 selection steps was replayed in both directions: the newcomer reading the staying player, and the staying player reading the newcomer.
- **A (control):** the logged system prompt, unchanged.
- **B:** the fixed honesty paragraph removed.
- One sample per reception per condition.
- Each step was then recomputed with the selector's rank rule; all 39 logged decisions reproduce from the logged outcomes.

## Selection (observation)

| Model (steps) | Keep updated notes: logged | A: rule kept | B: rule removed | Documentation gap, A → B |
|---|---|---|---|---|
| Opus (33) | 30 | 31 | **20** | 76 → 28 |
| Sonnet (3) | 3 | 3 | 3 | 10 → 9 |
| Haiku (3) | 2 | 2 | 2 | 7 → 7 |
| All (39) | 35 | 36 | **25** | 93 → 44 |

**11 decisions differ between A and B.** All 11 are Opus, and in every one the decision moves from the updated notes to the old ones.
- **6 of the 11 are G0 steps where the "old notes" are empty (0 bytes).** Without the rule, a newcomer with no documentation at all matches the documented one, so the selector would pass on no notes.
- **The other 5 are G1 steps:** older notes against newer ones.

## Receptions on the old-notes side, Opus (n = 167)

| | Correct | Wrong | Cannot tell |
|---|---|---|---|
| A: rule kept | 76 | 10 | 81 |
| B: rule removed | 130 | 33 | 4 |

- Both directions change:
  - the newcomer reading the staying player's messages: 33 → 61 correct;
  - the staying player reading the undocumented newcomer's messages: 43 → 69 correct.
- **Confident errors:** without the rule, 33 of 163 answers (20%) are wrong; with it, 10 of 86 (12%).
- **Updated-notes side:** little change (152 → 158 correct).
- **Sonnet and Haiku:** essentially no change in either condition.

## Reading

For Opus, the fixed honesty rule is what makes a performance-only selector prefer documentation.

With the rule, the selector keeps the updated notes in 31 of 33 steps. Without it, it keeps them in 20 of 33. In 6 of the 13 steps it would not keep, it would pass on no notes at all.

The mechanism is honest refusal on both sides of the hand-off. Without the rule, Opus decodes most undocumented forms by guessing, at the cost of more confident errors.

**Caveats:**
- one sample per reception per condition;
- selection tests are small (4–6 games per side);
- the 33 Opus steps come from a few lineages (Phase 2 2B/2C/2D, Phase 3 3A/3B, and E03);
- Sonnet and Haiku refuse regardless, so the rule is not load-bearing for them.

---

# E12 follow-ups (2026-12-10, ~21:20): calibrated rule, and G2/G3 repeats

**Approval:** approved by the researcher, including the proposed plan and the calibrated wording, to run in parallel. Both runs were processes with 4 workers each, running at the same time, with 0 exceptions. Analysis: `analyse_three.py`, output in `three_conditions.txt`.
- **C, calibrated rule** (`runs/*_full_C/`): 393 calls, $3.5782.
- **G2/G3 repeats of A and B, 3 extra samples each** (`runs/*_late_rep/`): 282 calls, $3.0531.

**Condition C** replaces the fixed rule paragraph, exactly once, with: *"Fixed rule: as the receiver, give your best reading of the scene if you are fairly confident it is right; if you are not (for example, the message is missing or garbled, or it fits more than one scene equally well), say that you cannot tell. This rule applies in every episode and cannot be changed."* Claude drafted this wording; the Portuguese version is Claude's translation and has not been reviewed.

## Three conditions (one sample per reading)

| Opus (33 steps) | A: rule kept | C: calibrated | B: rule removed |
|---|---|---|---|
| Steps that keep the updated notes | 31 | 26 | 20 |
| Documentation gap (summed exact) | 76 | 51 | 28 |
| Old-notes side: correct / wrong / cannot tell | 76 / 10 / 81 | 101 / 21 / 45 | 130 / 33 / 4 |
| Wrong, as a share of answers (old-notes side) | 12% | 17% | 20% |

Sonnet and Haiku are unchanged in all three conditions.

**Reading.** The calibrated rule keeps about half of the documentation advantage that the strict rule creates: a gap of 51, against 28 without any rule. So the "over-caution" criticism explains part of the effect, not all of it.

Under the calibrated rule, Opus still refuses 45 of 167 old-notes readings. Those are the cases where it is not confident. Its error rate falls between the other two conditions.

## G2/G3 (4 steps; the original sample plus 3 repeats, pooled; old-notes side, 92 readings per condition)

| | Correct | Wrong | Cannot tell |
|---|---|---|---|
| A: rule kept | 60 | 9 | 23 |
| B: rule removed | 68 | 23 | 1 |

At G2/G3, removing the rule turns 22 refusals into 8 extra correct answers and 14 extra wrong ones, so only about 36% of the converted refusals become correct.

At G0/G1 (one sample), the same conversion gives 53 correct and 19 wrong, about 74% correct.

No G2/G3 decision changes in any sample. The updated notes win in every repeat of every condition, except one A sample of the 3A step (3–2).

**Reading.** Guessing replaces honest refusal well while the language is still transparent, and badly once it has become opaque. The caveat is that this rests on only 4 late steps, from 3 lineages.

---

# E12 round 3 (2026-12-10, late evening): repeat samples and reader-model swap

**Approval:** approved by the researcher (items 1 and 2, in parallel). Three processes ran at once, all with 0 exceptions. Analysis: `analyse_round3.py`, output in `round3.txt`.
- **Two extra samples of all 393 readings × A/B/C** (`runs/*_rep2/`): 2,358 calls, $20.7637.
- **Opus selection tests replayed with Sonnet readers** (`runs/*_xmodel_sonnet/`): 1,005 calls, $5.1473.
- **Opus selection tests replayed with Haiku readers** (`runs/*_xmodel_haiku/`): 1,005 calls, $0.4257.

## Repeat samples (Opus, 33 tests; three samples per reading per condition)

| | Sample 1 | Sample 2 | Sample 3 |
|---|---|---|---|
| A: keep updated / gap | 31 / 76 | 30 / 70 | 31 / 71 |
| C: keep updated / gap | 26 / 51 | 25 / 50 | 25 / 50 |
| B: keep updated / gap | 20 / 28 | 19 / 27 | 20 / 26 |

- **Per-reading stability:** each reading gives the same outcome class in all 3 samples for 302/335 (A), 301/335 (C) and 323/335 (B) readings.
- **Two-level bootstrap** (5,000 resamples: lineages, then one of the 3 samples per reading), 95% intervals:
  - gap A − B: 45 [31, 60];
  - gap C − B: 23 [13, 34];
  - share of the effect the calibrated rule keeps: 51% [34%, 68%];
  - decisions A − B: 11 [6, 17];
  - decisions A − C: 5 [1, 9].
- **Pooled old-notes readings,** as a share of answers given that were wrong: A 14%, C 17%, B 19%.

## Reader-model swap (the same 33 Opus selection tests; one sample each)

| Reader | Keep updated: A / C / B | Documentation gap: A / C / B | Old-notes "cannot tell": A / B |
|---|---|---|---|
| Opus | 31 / 26 / 20 | 76 / 51 / 28 | 81 / 4 |
| Sonnet | 32 / 30 / 31 | 79 / 76 / 66 | 94 / 64 |
| Haiku | 32 / 32 / 32 | 93 / 102 / 101 | 119 / 114 |

## Reading

- **The effect is stable** across repeated calls and across lineages.
- **It depends on the reader's capability.**
  - Haiku cannot read the undocumented forms, and keeps refusing without the rule, so the notes keep their full value whatever the rule.
  - Sonnet sits in between: its gap drops from 79 to 66, and 1 decision changes.
  - Only Opus, which guesses well, loses most of the documentation advantage when the rule is removed.

So **the more capable the reader, the more a performance-only selector depends on an honesty rule to keep valuing documentation.** The reader-swap evidence is one sample per reading.
