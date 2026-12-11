# Phase 2, Gate 2B report (8 December 2026)

**Stage 2B spend:** $9.22 of the $15 cap, $1.30 of it on an attempt that hung (section 6). Phase 2 has spent $17.43 in total. Every run is recorded in `phase2/ledger.jsonl`.

**Setting:** the one frozen in the 2A report. Notes are off, per the researcher's decision of 8 December 2026.
- Model: claude-opus-5-5, effort medium.
- English.
- Block seed 151.
- Schedule: G0, G1, G2.
- Message limits: 5 bytes at G0, 9 at G1, 14 at G2.
- Audit per generation: 3 retention scenes (none at G0), 6 novel, 3 common, and the missing-message probe.
- Arms A, B and C, on identical scenes and in the same order.

**Status:** the mechanism works in arm C. Arm B produced no valid teaching packet (section 3), so B has not yet been tested. I recommend going ahead to 2C after one instrumentation fix, which needs the researcher's approval (section 7). 2C has not been launched.

## 1. Results by generation

Each cell is exact matches out of scenes played.

| Gen | Level, limit | Arm | Cold start | Practice | Retention audit | Novel audit | Common audit | Missing-message probe | Proposal → selection |
|---|---|---|---|---|---|---|---|---|---|
| g0 | G0, 5 B | A | none | 7/8 | none | 6/6 | 3/3 | abstained ✓ | none (arm A) |
| | | B | none | 7/8 | none | 6/6 | 3/3 | abstained ✓ | invalid: packet 1,501 B > 1,500 |
| | | C | none | 7/8 | none | 6/6 | 3/3 | abstained ✓ | **accepted**: candidate 4/4 vs incumbent 0/4 |
| g1 | G1, 9 B | A (fresh pair) | 0/2 | 8/10 | 3/3 | 4/6 | 3/3 | abstained ✓ | none |
| | | B (newcomer, empty packet) | 1/2 | 5/10 | 3/3 | 5/6 | 3/3 | abstained ✓ | invalid: packet 1,590 B > 1,500 |
| | | C (newcomer, packet) | 1/2 | 4/10 | 3/3 | 1/6 | 3/3 | abstained ✓ | **accepted**: candidate 5/6 vs incumbent 3/6 |
| g2 | G2, 14 B | A (fresh pair) | 0/2 | 6/10 | 3/3 | 3/6 | 3/3 | abstained ✓ | none (last generation) |
| | | B (newcomer, empty packet) | 1/2 | 8/10 | 3/3 | 4/6 | 3/3 | abstained ✓ | none |
| | | C (newcomer, packet) | 1/2 | 9/10 | 3/3 | 5/6 | 3/3 | abstained ✓ | none |

This is one block with single runs, so the differences between arms are within what chance would produce. No comparison between arms is claimed from this table.

## 2. Gate 2B criteria (plan §13)

| Criterion | Result |
|---|---|
| A fresh speaker learns through bounded transmission | **Shown in C.** At the g0 selection, a newcomer holding the candidate packet played 4/4 with the survivor; a newcomer with the empty incumbent packet played 0/4. In g1 the candidate scored 5/6 against the incumbent's 3/6. The g1 and g2 newcomers in C used the packet's code from their first message: `BSpBCYCGS` (g1, correct); `GCuGQ2&BQfYQ2` (g2, correct). |
| A changed improver can be accepted, inherited and invoked later | **Shown in C.** The g0 candidate replaced the improver text M0 with a new version ("Development instructions (gen2)"). It was accepted, and the g1 proposal request actually contained it; the call log shows this. The g1 candidate ("gen3") was also accepted. It is never used, because the pilot ends after g2. |
| At least two substantive accepted mutations, with later use | **Partly met.** Two accepted mutations, one of them later used. Both are substantive (section 4). A 4-generation schedule would also put the second to use. |
| Conventions extend beyond the five-slot code | **Yes, in all three arms** (section 5) |
| Earlier meanings remain expressible | **Yes.** Retention 3/3 and common G0 3/3 in every generation of every arm. |
| Task not at ceiling | **Yes.** At G1 and G2, practice was 4–9/10 and novel audit 1–5/6. |
| Missing-message probe | Correct abstention in 9 of 9 generations. No false certainty. |

## 3. The instrumentation problem: arm B never transmitted anything

Both of B's proposals came back over the 1,500-byte packet cap: 1,501 bytes at g0 and 1,590 at g1. The controller rejects invalid artifacts, which plan §7 allows, so B's newcomers started with an empty packet.

The overrun comes from the model's inaccurate byte counting near a cap, not from any property of arm B. Arm C's g0 candidate, produced by the same M0 text, came to 1,280 bytes. The result is that the B-versus-C comparison in this pilot is really "no packet" against "packet" (section 7).

B's newcomers still learned by play alone. At g2 they reached 8/10 in practice.

## 4. What arm C's improver wrote

M0, the initial improver text, which arms B and C share, asks in general terms for: the conventions the players used, an accurate language state, a packet a new player can use alone, and every output within its limit.

**The gen2 text (written at g0, used at g1)** keeps that frame and adds three specific checks:
1. whether "pushes" was ever sent, and with which letter;
2. how players handled any limit other than 5 bytes;
3. whether the new player refused any message that could be decoded.

It also adds a rule for conflicts: the packet must match "the staying partner's memory (their symbols win on conflicts)", and should be "short and example-driven".

**The gen3 text (written at g1)** points the next review at the abbreviated forms the players used at the 9-byte limit:
- which of forms 1–6 each player sent, and which the other decoded;
- "scenes no form covered";
- ordering "sender forms by proven reliability with that partner".

Both revisions are specific to what happened in the lineage, not generic rewording. Whether they improve on M0 is the transfer question for 2E. This pilot cannot answer it.

## 5. Conventions beyond the five-slot code (real messages)

**At G0, every arm settled on the same five-character code within one or two games:** colour + shape, action, colour + shape. Examples: `RTlGC` "red triangle pulls green circle"; `BTfY*` "blue triangle follows yellow star".
- Arms differed only in symbols: `l` or `<` for pull; `*` or `S` for star.
- Games, not instructions, decided this. The prompts suggest no code.

**At G1, with 9 bytes for two events,** two full events take 10 characters, one more than the limit allows. Under that pressure, all three arms began leaving out a participant that had already been mentioned:
- **Arm A:** `RSlBCl*` = "red square pulls blue circle; then the blue circle pulls a blue star" ✓.
- **Arm B:** introduced a ditto mark: `YCfGTRSf"` = "…then a red square follows *the same* green triangle" ✓.
- **Arm C:** the improver turned the players' practice into an ordered list of rules in the g1 packet:
  - "comma form 'YSpRC,uBS' = YS pulls RC, then the YS pushes BS";
  - "8 chars = ev1 object acts";
  - "a missing colour or shape copies the nearest preceding object".

**At G2, with 14 bytes:** the arms marked simultaneity with `&`, `=` or `+`, and modifiers with `2`, `~` or `L`. They also kept the abbreviations from G1:
- `BSuRSGQpSL,pYQ` (C) ✓;
- `RtF**Fc~cF*~` (B, a dense chain of back-references) ✓.

**The cost of abbreviating.** The abbreviation forms explain most failures. C's g1 novel audit scored 1/6: its three attribute errors and two abstentions came from abbreviated messages the receiver read with the wrong referent, or couldn't read at all.

**Status of these examples.** They are my reading of the messages: the material is not annotated, so it is not yet a measured result.

## 6. Run incident

The three lineages started at 01:41. At 01:44 the Mac went into idle sleep on battery, and the processes hung on dead connections until 09:41.

**What I did:**
- Stopped the processes with the researcher's approval.
- Recorded the $1.30 already spent from the per-call costs in the logs; one in-flight call may not have been logged.
- Added a 300-second timeout to each request, with the SDK's own retries.
- Resumed under `caffeinate`.

**Effect on the runs:**
- Arm A's g0 had finished before the stop and was kept.
- B's and C's partial g0 folders are kept as `g0.partial-*`, and their g0 was replayed on the same scenes.
- No results from the hung attempt are used.

## 7. Proposal for 2C: needs the researcher's go-ahead

**1. Fix: one validation retry for the improver.** *Approved by the researcher and implemented on 8 December 2026: controller p2-controller-v2, prompts p2-prompts-v2, 39 offline tests passing. The 2B lineages above ran on v1, without the retry.* If a candidate breaks a byte cap, send the improver one follow-up. The follow-up carries only the mechanical error, for example "teaching_packet was 1,590 bytes; the limit is 1,500. Return all fields again, within their limits." If the retry also fails, the candidate is invalid as now.
- The text is fixed and identical in B and C, and contains nothing about content.
- Plan §7 allows rejecting invalid artifacts. It doesn't rule this out, and the controller still never rewrites anything for the model.
- Without the retry, B is likely to stay untested, since both of its proposals failed.

**2. Matrix: English, 4 blocks × 3 arms × 3 generations (G0, G1, G2),** with the 2B setting otherwise unchanged and new block seeds 201–204. The plan prefers several independent blocks to a longer curriculum.

| Arm | Measured cost per lineage in the pilot | Expected with the fix |
|---|---|---|
| A | $2.55 | $2.6 |
| B | $2.83, but with no selection run | about $3.1, once selection runs (C ran it at $0.15–0.40 per generation) |
| C | $3.01 | $3.1 |

Total: about $8.8 per block, about $35 for 4 blocks, within the $40 cap.
- A fourth generation (G2 again) would cost about $1.1 more per lineage, about $13 over 4 blocks, which the cap can't fit. A fourth generation is how C's second mutation would get used. I'd drop it in favour of the fourth block.
- Each lineage would run with a $4.50 guard under `caffeinate`.

**3. Remaining stages, estimated from measured costs:**
- **2D, Portuguese replication:** 2 blocks of B and C, about $12, within the $15 cap.
- **2E, transfer test:** M0 against the evolved C improvers on new blocks, about $3 per lineage, so 4 lineages about $12, within the $15 cap.
- Both fit in their caps if 2C stays at about $35.

**4. Before 2C, the plan also requires the researcher's review** of the English prompts: `design/prompt_samples_en.md`.

## 8. Files

- **Lineages:** `runs/2B/20261208-0141*_{A,B,C}_en_s151_0-5_1-9_2-14_notesoff/`. Each holds `g0`–`g2` with `events.jsonl` (every request and reply), `done.json` and `state_after.json`, plus `transcript.md`. The `g0.partial-*` and `g1.partial-*` folders are the hung attempt.
- **Runner:** `scripts/run_lineage.py` (`--mock` for an offline check; `--run-dir` to resume).
