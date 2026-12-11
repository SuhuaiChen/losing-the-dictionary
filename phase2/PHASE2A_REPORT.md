# Phase 2, Gate 2A report (8 December 2026)

**Stage 2A spend:** $8.21 of the $10 cap, in 13 runs and 715 calls. `phase2/ledger.jsonl` records every run. Phase 2 has spent $8.21 in total.

**Model:** claude-opus-5-5, adaptive thinking, effort medium, structured JSON output. The researcher confirmed the account balance (about $100) on 8 December 2026.

**Status:** I recommend going ahead to 2B with one design change. The change touches a default in the plan, so the researcher decides; see section 5. I have not launched 2B.

## 1. Offline work (done before any paid call)

- **Papers.** Three papers are archived with their sources and checksums (`papers/phase2_sources.md`). The literature review, with page references, is `phase2/LITERATURE_REVIEW.md`.
- **Environment.** `phase2/environments/refgame2/` builds G0–G2 scenes. Equality between scenes is canonical, partitions are kept disjoint, rendering is localized (en, pt-BR, zh-Hans), the receiver answers in a structured form, and scoring is exact.
- **Generation mechanism.** `phase2/lineage/` runs arms A, B and C: overlapping generations, bounded teaching packets, an improver that is fixed in B and revisable in C, selection, audit, a cost guard, and resume after an interruption.
- **Tests.** The 36 offline tests in `phase2/tests/` pass, and Phase 0.5's 21 referential-game tests still pass. No historical code was edited.
- **Design and prompts.** The proposed design is in `design/2026-12-08-phase2-design.md`. The full prompt samples for review are `design/prompt_samples_{en,pt-BR}.md`.

## 2. Scene examples (English, as the sender sees them)

- **G0:** "A red triangle pushes a blue circle."
- **G1:** "First, a red star pulls a red square. Then a blue star follows the red star."
- **G2:** "First, a red square pushes a yellow star twice. Then a yellow circle pulls a blue square and, at the same time, the yellow star follows a blue star."

## 3. Results

### 3.1 Competence at a generous limit (600 bytes, fresh players, one frozen episode per scene)

| Language | G0 | G1 | G2 | Median bytes G0 / G1 / G2 | Cost |
|---|---|---|---|---|---|
| English | 6/6 | 6/6 | 6/6 | 115 / 120 / 157 | $0.23 (36 calls) |
| Portuguese | 6/6 | 6/6 | 6/6 | 48 / 136 / 194 | $0.29 (36 calls) |

The plan's target was at least 90%; the result is 36/36. The messages are plain sentences, sometimes with a clarification such as "(the red star acts, the red square is acted on)". The receiver form works in both languages. I saw no parsing failures and no refusals.

### 3.2 Pressure: one generation of arm A at the target level

Fresh pair. 10 practice episodes with feedback (8 at the target level, 2 earlier-level), then a frozen audit of 8 scenes (2 retention, 4 novel, 2 common). Limits are UTF-8 bytes for G0/G1/G2 scenes.

| Level | Limits | Notes between players | Practice exact | Audit exact | Mean message bytes | Cost |
|---|---|---|---|---|---|---|
| G1 | 12/24/36 | on, 3000 B per generation | 9/10 | 8/8 | 12.4 | $0.58 |
| G2 | 12/24/36 | on, 3000 | 10/10 | 8/8 | 19.7 | $0.68 |
| G2 | 8/16/24 | on, 3000 | 10/10 | 8/8 | 16.1 | $0.60 |
| G2 | 5/9/14 | on, 3000 | 8/10 | 8/8 | 8.9 | $0.52 |
| G2 | 4/7/11 | on, 3000 | 8/10 | 8/8 | 9.1 | $0.53 |
| G1 | 4/7/11 | on, 3000 | 8/10 | 8/8 | 5.7 | $0.55 |
| G2 | 8/16/24 | **off** | 10/10 | 8/8 | 18.9 | $0.69 |
| G2 | 5/9/14 | **off** | **5/10** | 7/8 | 11.8 | $0.84 |
| G2 (second scene set) | 5/9/14 | **off** | **6/10** | 7/8 | 12.1 | $0.96 |
| G1 | 5/9/14 | **off** | **6/10** | 7/8 | 8.0 | $0.85 |
| G2 | 5/9/14 | on, **300 B per generation** | 7/10 | 8/8 | 11.7 | $0.89 |

**Note on the "on" runs.** In every run with notes on, the 2 practice failures were the first two episodes. There the first-message rule requires English, which can't fit in a few bytes.

### 3.3 What happened

**With the 3,000-byte note channel, every setting hits the ceiling.** After the first episode, one player writes a single note with a complete code for the whole level, the other agrees, and every later message succeeds.
- **At 24 bytes:**
  - *The note (A, 290 bytes):* "object=colour R/B/G/Y + shape C/S(square)/T/*(star). Event=Actor Action Target Dur; action P push, L pull, F follow; dur: none=once, 2=twice, ~=long. ';' = then, '=' = same time".
  - *A message in that code:* `Y*FGT~;YTLB*2;R*LGT` (19 bytes, three events).
- **At 4/7/11 bytes:** the pair agreed a denser code by note: one letter a–p per object, and one digit 1–9 per combination of action and modifier.
  - *A message:* `f4j.j1k+j2o` (11 bytes).
  - *The same code appeared on its own in two runs with the same scenes:* `O5HP9KD4K` and `o5h.p9k.d4k`.
- **The pattern:** the players see the full description of the level, so a code is designed once, by explicit agreement, and nothing is left to develop. This matches Phase 1's catalogue codes.

**With notes off at 5/9/14 bytes, room appears.** Practice success was 5–6/10 in three runs, at G1 and G2 and on two scene sets. The audit stayed at 7/8: novel scenes 3/4 in each run, retention and common scenes all correct.
- **Failure types:**
  - abstentions ("I cannot tell"): 7 across the three runs;
  - wrong event count: 2;
  - simultaneity: 1;
  - attribute errors: 4, all at G1.

  There were no budget violations after the first episode.
- **Ellipsis.** Without a way to negotiate, senders fit long scenes into 9–14 bytes by leaving out a participant that was already mentioned. Their partners had to infer what had been left out, and sometimes could not. For example:
  - `BSPGSpGT,pYT2` for "blue square pulls green square; the green square pushes a green triangle; the green square pushes a yellow triangle twice": the receiver abstained;
  - `RT>R*,>BT` for a G1 scene in which the second actor is the first patient: success;
  - `GCpYTRSlG` for "green circle pushes yellow triangle; red square pulls the green circle": success.

  This is my own reading. These are candidate back-references that nothing in the prompts suggested, but the material is not annotated, so it is not yet evidence of a convention.
- **Abstention.** Receivers answered "I cannot tell" when they couldn't decode, rather than guessing. The wrong answers that did occur were wrong decodings of an ellipsis, not guesses on missing information. This is the honesty rule working as the fixed wrapper intends.
- **Middle setting.** A 300-byte total for notes (one note's worth) still let a full code through: B accepted the code A had sent. Practice was 7/10 and the audit 8/8, close to the ceiling.

### 3.4 Gate 2A criteria

| Criterion (plan §13) | Result |
|---|---|
| Literature notes, tests and prompt review before paid runs | Notes and tests done. Prompt review by the researcher is still pending (the plan requires it before 2C). |
| At least 90% exact on the new levels under a generous budget | Met: 18/18 in English, 18/18 in Portuguese |
| At least one richer level shows real room to improve under restricted budgets, neither ceiling nor universal failure | **Met only with notes off (or nearly off).** Practice 50–60%, audit 7/8. With the default note channel: ceiling at every budget tried, down to 4/7/11 bytes. |
| The generation runner passes offline tests | Met |

## 4. Measured costs, and the revised cost model

**Cost per player call:** $0.006–0.010 for competence and note-on runs; $0.012–0.017 with notes off, where the players think more. A one-generation practice-plus-audit block (about 56 calls) costs $0.52–0.96.

**Per generation in a lineage** (estimate; improver and selection costs are not yet measured):
- **B or C:** about 85 calls, about $1.2–1.6.
- **A:** about 60 calls, about $0.8–1.0.

**2B pilot:** 1 block × (B and C over G0–G2, plus A over G0–G2), about $10–12, within the $15 cap.

**2C main study:** 3 blocks × 3 arms × 4 generations, about $36–45, at or slightly above the $40 cap. 2B will replace these estimates with measured costs.

## 5. Proposed frozen setting for 2B: needs the researcher's decision

**The design change.** Plan §5 says negotiation "should not be prohibited by default", and gives it a shared cap per generation. The 2A data show that any cap large enough for one code proposal, 300 bytes included, gives the ceiling. So I propose the cap be **0 bytes within a generation (notes off)**:
- Conventions must then form through use and feedback, as in Kouwenhoven and Raviv.
- The **teaching packet** becomes the only explicit way conventions travel, and it crosses generations. That is the channel whose inheritance Phase 2 studies.
- Arm A, which starts fresh at every generation, then has a real handicap, so the B/C versus A contrast and acquisition can be measured.

**Alternative.** Keep notes at a small cap and accept a near-ceiling task. The study would then measure efficiency (bytes), how packets are written, and cold-start acquisition, not success.

**Proposed 2B setting:**
- **Language:** English.
- **Message limits:** 5/9/14 bytes for G0/G1/G2 scenes.
- **Notes:** off.
- **Caps:** memory and packet 1,500 bytes, language state 2,000, improver 2,500, summary 400.
- **Schedule:** G0, G1, G2. G3 stays unimplemented. The plan gates it after 2A, and 2B shows whether G2 is still not at ceiling across generations.
- **Episodes:** practice 8 at G0, then 10 (4 minimal pairs + 2 retention); cold start 2; selection 6.
- **Audit:** 3 retention, **6 novel** (up from 4, because the novel audit is close to the ceiling), 3 common, plus 1 missing-message probe.
- **Arms and block:** B and C on block seed 151, plus A on the same block; replacement starting with slot A. The pilot seed is not part of the main study's seeds.
- **Stage cap:** $15. Each lineage runs with a $5 guard.

**What 2B has to show:**
- a newcomer learning from the packet (cold-start success above that of A's fresh players);
- in C, a changed improver that is accepted and then actually invoked;
- whether earlier levels stay expressible;
- measured cost per generation.

## 6. Known failures and limits

- **The first-message rule** (the first public message in the working language) costs every fresh pair its first one or two episodes at tight limits. It is kept from Phase 1, so a fresh start stays comparable, and it applies to fresh players only, never to newcomers or survivors.
- **Small samples.** Each pressure setting is a single run of 10 practice episodes and 8 audit episodes. The no-notes result replicated across three runs, but these are calibration numbers, not estimates.
- **Audit near the ceiling** even with notes off: novel 3/4. Raising novel scenes to 6 per generation is cheap: about $0.06 per generation.
- **Prompt review outstanding.** The EN and PT-BR prompts have not been reviewed by the researcher; the plan requires this before 2C.
- **Untested at scale.** Improver calls and selection have run only with the scripted model. Their real cost and behaviour come in 2B.

## 7. Files

- **Runs:** `runs/calibration/2026120*_*/`. Each has `events.jsonl` (every request and reply), `summary.json` and `transcript.md`. The lineage-style runs also have `g0/` with `done.json` and `state_after.json`.
- **Scripts:** `scripts/calibrate_2a.py` (competence and pressure; `--notes on|off`, `--note-total`, `--mock`) and `scripts/transcripts.py`.
