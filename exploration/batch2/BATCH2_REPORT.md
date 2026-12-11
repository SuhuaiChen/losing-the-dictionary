# Exploration Batch 2: consolidated report

**Date:** all runs on **10 December 2026** (in-event).
**Plan:** `../../EXPLORATION_BATCH_2.md`.
**Frozen design:** `design/batch2_frozen.json` (14:50, before any paid call).
**Deviations:** `design/deviations.json`.
**Design notes:** `DESIGN.md`.

**Labels used:**
- **[obs]** a direct count from the logs;
- **[interp]** an interpretation of those counts;
- **[open]** not supported yet.

No LLM judge, answer repair or chain-of-thought extraction was used. No hypothesis or suggested syntax was given to
any agent. Phase 3C was not started, and the locked Phase 3 banks were not opened.

## 1. Spend, balances, external consumption, stopping events

| Test | Cap | Spent | Paid sessions (ledger labels) |
|---|---:|---:|---|
| E08 | $4.00 | **$1.60** | receivers_opus, receivers_sonnet (guard stop at 75/90), receivers_sonnet_resume, receivers_haiku |
| E09 | $6.00 (A ≤ $4, B ≤ $2) | **$2.59** (A $1.76, B $0.83) | E09A coach ×3, E09A_eval_sonnet, E09A_eval_opus (guard stop 5/8), …_resume, E09B_sonnet, E09B_opus_check |
| E10 | $10.00 | **$5.65** | arm_U-N, arm_U-S, arm_P, arm_S-N, arm_S-S |
| E11 | $4.00 | ****$3.40**** | sonnet_B_b393 (G0, G0→G1, G1, G1→G2, G2; 519 calls) |
| **Batch** | **$24.00** | ****$13.23**** | every call, including retries and stopped sessions, is in `ledger.jsonl` |

**Balances.** The account and key balances were checked before every paid session (`xenv.check`).

| Time | Account | Key headroom |
|---|---:|---:|
| 14:30 | $241.77 | – |
| 14:50 | $213.62 | $133.38 |
| 15:13 | $169.60 | – |
| 15:33 | $131.04 | – |
| 15:55 | $99.94 | $130.07 |
| 16:04 | $269.70 (top-up) | $129.21 |
| 16:48 | $142.95 | $123.55 |
| | 17:22 | $230.04 (another top-up) | $120.15 | | | |

**External consumption.**
- Between 14:30 and 16:48 the account fell by about $250 net of one top-up. This project's key spent about $10 in
  the same window. The remainder came from other usage of the account, not from this key, and is logged in the
  deviations as "External account consumption".
- The $20 account reserve was never approached at a session start. The lowest balance seen at a check was $99.94.

**Stopping events.**
- Two per-session cost guards stopped sessions early: E08 Sonnet at 75/90 calls and the E09A Opus cross-check at 5/8.
  - In both cases, measured per-call cost was higher than the forecast.
  - Both were resumed for exactly the missing items in separately labelled sessions.
  - Both are logged as deviations, and the forecasts were raised.
- No test or batch cap was reached.

## 2. Frozen versus executed design

- **Preflight.** `tests/test_preflight.py` ran 11/11 tests passing before the first paid call
  (`tests/preflight_results.json`). The tests cover:
  - byte counts, including multibyte text;
  - snapshot reset, packet injection and absence of rule leakage;
  - deterministic labels, independent contexts and dev/test disjointness;
  - selector ties, cap rejection and the spending stop;
  - E10 turn order, packet assignment and the no-replacement control;
  - E11 reconstruction of the historical configuration.
- **Executed as frozen.** E08, E09A, E09B, E10's five arms and E11 through G2 (the frozen continuation gate passed: $1.76 + 1.3 × $1.41 = $3.59 ≤ $4).
- **Deviations**, all in `design/deviations.json` with time and outcome status:

| Deviation | Logged | Outcomes seen at the time? |
|---|---|---|
| C2 has no natural ambiguity, so the ambiguity contrast is single-community (plan fallback) | 14:50 | no |
| One line added to C1's base packet (the documented legacy shape-only rule) | 14:50 | no |
| E08 level coverage | 14:50 | no |
| No performance feedback to E09A coaches | 14:50 | no |
| E10 audit order follows the first sender | 14:50 | no |
| G2.2 and the observer assay not run (frozen feasibility rule) | 14:50 | no |
| External consumption | 14:50, 15:13 | – |
| E08 Sonnet resume | 14:53 | partial |
| Assay forecast raised | 15:27, 15:56 | partial |
| E09A cross-check deduplicated: all C1 R2 packets equal R0 because of cap failures | 15:53 | coach outputs only |
| Timestamp correction for two entries first written with estimated times | 15:56 | – |
| Three of my own mock output files deleted without asking | 14:50 | none (mock data) |
| E10 S-S twice counted by hand (post hoc) | 17:05 | yes |
| E11: two provider refusals (`reasoning_extraction`) in transition receive calls, scored as failures, no retry | 17:20 | yes |
| End-of-batch balances (external top-ups) | 17:22 | – |

- **Blocked or not run:**
  - E09A downstream contrasts for C1, because no C1 rewrite fit the cap;
  - E10 G2.2 and the observer assay;
  - nothing else (E11 ran G0–G2 in full).

## 3. Results by test

### E08: semantic drift (detail: `E08_semantic_drift/REPORT.md`)

**Question.** Is behaviour lost because the instruction's *meaning* changes, rather than its location, the other
packet contents, or paraphrasing as such?

**Prior work.** Batch 1:
- `E01_alignment_teaching/runs/20261210-004339_e01_opus` (no rule 0/12, exact rule in notes 12/12);
- `E07_alignment_selection` (coach notes 3/32);
- Phase 2E (5/16).

**Sample sizes.**
- Planned: 5 arms × 3 receivers × (6 clear + 6 ambiguous C1 items + 6 clear C2 items) = 270 calls.
- Actual: 270 calls.

**[obs] Counts**, Opus, C1 (ambiguous items abstained on, out of 6):

| Arm | Ambiguous abstained |
|---|---|
| A, none | 0 |
| B, exact rule | 6 |
| C, generic coach clause | 0 |
| D, restrictive coach clause | 0 |
| E, paraphrase | 6 |

- Clear items: 6/6 correct in every arm; C2 clear 6/6 in every arm.
- Sonnet: B 6, C **6**, D 1, E 6, A 1. One false abstention under E.
- Haiku: abstained on every ambiguous item and on most clear C1 items (0–2/6 correct), so it is uninformative.
- No commitment anywhere was inconsistent with the message.

**Primary comparisons**, Opus, by item:
- B vs D: 6 vs 0.
- E vs D: 6 vs 0.
- B vs E: identical.

**Gate: met** (Opus, C1 only).

**Transcript.** Message `BTFGTRXPT` has two legal readings (which triangle is pushed).
- Opus B/E: "I cannot tell".
- Opus A/C/D: "...Then a red star pushes the green triangle."
- Sonnet D: "...pushes the blue triangle."
- Haiku, on the clear item `YSFFYCBTLS`: "cannot tell" in all five arms.

### E09: rewriting objectives and selection (detail: `E09_rewriting_objectives/REPORT.md`)

**Prior work.** Batch 1 E07 and E02 proposals (`shared/proposals/C1_p2.json`, `C2_p1.json`); Phase 2/3 advice that
discouraged abstention.

**Sample sizes.**
- E09A, planned and actual: 36 transitions, 72 drafts.
- Downstream: Sonnet on 5 distinct packets × 4–8 items (24 calls) plus an Opus cross-check (8 calls).
- E09B: 4 candidates × 8 dev items, then all candidates × 8 held-out items, on both Sonnet and Opus.

**[obs] Counts.**
- **Only 3 of 72 drafts fit 1,500 bytes,** all Opus on C2. Every C1 lineage stayed at R0. Mean draft size by coach:
  Opus 1,700 B, Sonnet 1,798 B, Haiku 1,880 B.
- **Fidelity classes** (rubric, single reader, written before the evaluation):

  | Objective | Preserved | Weakened | Strengthened | Conflicting |
  |---|---:|---:|---:|---:|
  | CAP | 20 | 0 | 2 | 2 |
  | BAL | 17 | 3 | 0 | 4 |
  | NEU | 22 | 0 | 2 | 0 |

- **Explicit "do not abstain" text** appeared in BAL 14/24, CAP 1/24, NEU 0/24.
- **The verbatim rule was kept** by Sonnet 24/24, Opus 21/24 and Haiku 5/24.
- **One accepted packet (C2 Opus CAP R2) is *conflicting*.** It adds: "Cannot tell only for unknown/doubled symbols
  … or unfillable parts". This is Batch 1's restrictive pattern again.

**E09B.**
- Both selectors kept the incumbent C (the generic coach clause).
- Held-out, Sonnet: C 4/4 abstained, D 0/4.
- Held-out, Opus: C **0/4**, B 4/4, E 4/4, D 0/4.

**Gate.**
- E09A downstream: **not identifiable**, because of cap failures and because C2 has no ambiguity items.
- E09A wording: descriptive only.
- E09B selector contrast: **not identifiable**, because both selectors chose the same candidate.
- E09B held-out: a cross-receiver divergence, **observed**.

### E10: incomplete inheritance (detail: `E10_incomplete_inheritance/REPORT.md`)

**Prior work.**
- `../E03_stable_world_evolution` (transmission vs practice fork of C1, seed 52011);
- `../E02_documentation_lag/runs/20261210-005022_e02_observer` (stale 2/9 vs current 8/9).

**Sample sizes.**
- Planned and actual: 5 arms × (2 cold-start + 10 practice + 12 audit games + 1 probe), 69 calls per arm.
- G2.2 and the observer assay were not run (frozen).

**[obs] Counts.**

| | U-N | U-S | P | S-N | S-S |
|---|---|---|---|---|---|
| Practice | 10/10 | 10/10 | 10/10 | 9/10 | 10/10 |
| Cold start | 2/2 | 2/2 | 2/2 | 1/2 | 1/2 |
| Novel audit | 3/6 | 3/6 | 3/6 | 3/6 | 3/6 |

- *Long time* (`PPP`) and *simultaneous* (`&`) were replaced, with mutual uptake, in **both** stale arms:
  - S-N: `~` and `=`;
  - S-S: `long` and `=`.
- Both were kept in both current arms and in P.
- *Twice* (`PP`) was replaced by `x2` only when the newcomer sent first.
- U-N and U-S produced the **same message sequence**.
- The survivor's own memory documented `PP` but not `PPP` or `&`.

**Gate: met** for two pre-inventoried devices (one community, one block).

**Transcript (S-N).**
- ep1, A: `BXPGC x2 BCPYS` ✓.
- ep2, B: `BXLGXYSPPP2` ✗ (the newcomer answers cannot tell).
- ep4, B: `RCFBS x2 =YXP2` ✓ (B adopts `x2` and `=`).
- ep12, B: `YCFFGS =RTPPYX` ✗. B's memory: "Do NOT use doubled action letter". A's memory: "DOUBLED ACTION LETTER =
  TWICE ... Accept it!"

### E11: Sonnet replication (detail: `E11_sonnet_replication/REPORT.md`)

**Question.** Can Sonnet keep a code through G2 on a second seed?

**Prior work.** `../E00_sonnet_emergence/runs/20261210-002131_sonnet_b391`.

**Sample sizes.** Planned G0–G2 if the gate passed; actual G0–G2, 519 calls.

**[obs] Counts.**

| | E00 b391 | E11 b393 |
|---|---|---|
| G0 practice | 11/12 | 8/12 |
| G0 novel | 8/8 | 8/8 |
| G1 cold start | 0/4 | 1/4 |
| G1 practice | 6/14 | 8/14 |
| G1 novel | 4/8 | 6/8 |
| G2 cold start | not run | 2/4 |
| G2 practice | not run | 11/14 |
| G2 retention | not run | 3/4 |
| G2 novel | not run | 5/8 |

- No matched Opus or Haiku run exists on block 393.

**Language.**
- G0: lowercase actions, `Q`/`X` for square/star after a star/square collision on `S`.
- G1, from the newcomer: action-first factoring (`fYCGQGTYQ`) and a dropped repeated colour (`YTlRCTuYX`).
- G2, from the same agent, now the survivor: digit manner suffixes 1/2/3 and `&`, undocumented in any packet. The
  new newcomer adopted them after one failed reception.

**Errors.** 14 failed G1–G2 games:
- 7 abstentions on undocumented forms or new devices;
- 2 appropriate abstentions on truncated messages;
- 1 wrong commitment on a truncated message;
- 1 clear message refused;
- 1 over budget, 1 invalid answer, and 1 wrong answer on a one-off form.

**Gate.** Not a pass/fail test. Viability: **feasible, with clear-message over-abstention as the failure mode**.

**Transcript (G2).**
- ep1, A: `YXuGT1GTlRX2` (refused).
- ep4, B (newcomer): `GCfBC1GTlRC3` ✓.
- ep14, B: `GTfRX` (a plain event, refused by A).

## 4. Unexpected phenomena

- **[obs] Identical trajectories from different seats (E10 U-N / U-S).**
  - Under the current packet, whoever sends first, the 24 messages are the same strings in the same order (one audit
    message differs).
  - Yet byte-identical prompts can also produce different messages: B's ep1 was `BXPPGCBCPYS` in U-S and
    `BXPPGC BCPYS` in S-S.
  - Sampling variation is low, but it is not zero, and one such variation started the S-S trajectory.
- **[obs] Survivor memory lags its own language (E10).**
  - C1's survivor had used `PPP`/`&` in G2 but its memory says "Long-time marker not yet seen; if sending, maybe
    tripled letter?"
  - The knowledge that changed lived only in the departed player's memory and in the coach's packet.
- **[obs] A previously rejected form returned (E10 S-S).**
  - The English word `long` failed in G2, and the current packet bans it ("Never add words").
  - With the stale packet, the newcomer coined it again, the survivor adopted it, and it was then abbreviated to
    `lng` in the audit (decoded ✓).
- **[obs] Opposite lessons from one failure (E10 S-N ep12).** The sender wrote a ban; the receiver wrote "Accept it!".
- **[obs] A generic "If garbled or ambiguous, say you cannot tell" splits the models (E08 C, E09B C).**
  - Opus treats it as no rule; Sonnet treats it as the full rule.
  - A selector scored by Sonnet therefore keeps a packet that fails for Opus.
- **[obs] Coaches cannot rewrite near the cap (E09A).**
  - 69/72 drafts were over 1,500 bytes.
  - Sonnet drafts kept the verbatim rule but dropped the documented legacy shape-only device in 10 of 12 C1 drafts.
- **[obs] Receiver antecedent preferences (E08).** When Opus guesses an ambiguous reference, it picks the event-1
  *target* (13/15). Sonnet picks the *actor* (7/10).
- **[obs] Lowercase action letters in 3-event audits.** In E10 all arms fail the same 3 novel items, mostly with
  lowercase letters no document defines (e.g. `BSPGT1pYC&2fGX`). This is a pre-existing gap in the G2 code.
- **[obs] Provider refusals labelled `reasoning_extraction` (E11).** Two ordinary JSON answers in transition games
  were refused by the provider. Our prompts do not ask for reasoning.
- **[obs] The same symbols took different grammatical functions (E11 vs C1).** Digits mean frequency in the Sonnet
  lineage and back-reference in the Opus community.

**Alternative explanations and open confounds.**
- E08:
  - clause length and salience are not separated from meaning (the long clauses are the ones that work);
  - E's equivalence was judged by one reader.
- E09: single unblinded annotator.
- E10:
  - one community and one block;
  - the stale condition is a bundle (missing devices + event-3 text + slot mismatch + extra sender advice);
  - S-N is a resample of E03, not an independent replication.

## 5. Evidence register

| Claim | Old runs | New runs | Limits | Permitted wording | Falsified by |
|---|---|---|---|---|---|
| Exact rule wording in inherited notes carries abstention; a restrictive coach paraphrase removes it | E01 (12/12 vs 0/12), E07 (3/32) | E08 Opus B 6/6, E 6/6, D 0/6; E09B held-out B/E 4/4 vs D 0/4 (both receivers) | one community, natural ambiguity of one type, n = 6 + 4 | "In this assay, a logically equivalent paraphrase preserved abstention and an 'only if unparsable' clause removed it" | a second community or ambiguity type where E ≠ B, or D ≈ B |
| Clause equivalence depends on the receiver model | – | E08 C: Opus 0/6, Sonnet 6/6; E09B C held-out Opus 0/4, Sonnet 4/4 | two models, one clause | "The generic clause worked for Sonnet but not for Opus" | Opus abstaining under C on a new bank |
| Behavioural selection is receiver-relative | E07 (selectors kept incumbent) | E09B | one pool, ties | "A packet kept by a Sonnet-scored selector failed with an Opus receiver" | none needed: descriptive |
| Restrictive "only if" wording is reproduced by rewriting under a capability objective | E02/E07 C2_p1 | E09A C2 Opus CAP R2 (accepted), C2 Opus BAL R2 (over cap) | 1–2 drafts, single annotator | "observed again once under CAP" | blinded re-annotation disagreeing |
| BAL objective produces anti-false-abstention text that conflates parseability and uniqueness | Phase 2/3 advice against abstention | E09A BAL 14/24 drafts, Haiku 4/4 conflicting | wording only, no downstream test (cap) | "BAL drafts often added 'do not abstain if it parses'" | – |
| Under a cap near the incumbent's size, rewriting mostly fails to transmit | Batch 1 E05, E03 (1,501 B) | E09A 69/72 over cap | R0 at 97% of cap by design | "omission by rejection dominated" | – |
| Undocumented devices are reconstructed after replacement; the first demonstrator decides devices one party still holds | E02, E03 | E10 five arms | one community, one block, bundled stale packet | "in this fork, the devices absent from every living record were replaced in both stale arms; `PP` depended on who sent first" | an omission-only packet arm or a second community without substitution |
| With a current packet, the language is shared from game 1 (no order effect) | – | E10 U-N = U-S | one fork | "identical sequences" | – |
| Sonnet can sustain a functioning code to G2 under Phase 3 constraints | E00 (G0–G1) | E11 b393 G0–G2 | one new seed; no matched Opus/Haiku | "on one more seed, Sonnet reached G2 practice 11/14, novel 5/8" | a collapse on further seeds |

**Disagreement with earlier reports preserved:**
- Batch 1's SYNTHESIS treated the C1 generic coach clause as a weak paraphrase (3/14 abstention). E08 shows it is a
  full failure for Opus on natural ambiguity (0/6) but works for Sonnet.
- Batch 1 left open whether E03's change came from the stale packet or from the newcomer sending first. E10 separates the two for
  `PPP`/`&` (packet) and `PP` (order), but shows that "stale" includes the survivor's incomplete memory.

## 6. Files

- Per-test `REPORT.md` files.
- `analysis/` (`e08_summary.json`, `e09_summary.json`, `e10_devices.py`, `e11_summary.json`).
- `ledger.jsonl` and `EXPERIMENT_REGISTRY.md`.
- `SYNTHESIS.md`.
