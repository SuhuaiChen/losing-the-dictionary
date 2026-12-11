# Phase 2 design: proposed, not yet frozen (2026-12-08)

**Basis:** `phase_2.md`, plus `phase2/LITERATURE_REVIEW.md` (sections 5–6 hold the design table and the discrepancies).

**Freeze schedule:**
- **After 2A:** budgets, sizes and caps.
- **After 2B, before 2C:** the matrix size and the stopping rules.

Every item marked **[my call]** is a decision the plan left open. The researcher can overrule any of them.

## 1. What is built (offline, tested)

**Environment:** `phase2/environments/refgame2/`. It is new; `phase05/environments/refgame` is untouched.
- **Semantics** (`semantics.py`, `refgame2-semantics-v1`):
  - **Objects:** 4 colours × 4 shapes, the Phase 0.5/1 inventory.
  - **Actions:** push, pull, follow.
  - **Scene:** an ordered list of steps. A step holds one event, or two events that happen at the same time.
  - **Modifiers:** none, twice, long.
  - **Equality:** canonical. Simultaneous events in either order are the same meaning; swapping two sequential steps is a different meaning.
  - **Ruled out:** an object never acts on itself, and the same action between the same two objects never occurs twice in a scene; repetition is "twice".
- **Curriculum, implemented:**
  - G0: one event (the old game).
  - G1: two sequential events, often sharing a participant (about 60%).
  - G2: two or three events, at least one modifier, and in 35% of scenes one simultaneous pair.
  - G3 (negation or condition) is not implemented. The plan defers it until after 2A.
- **Datasets** (`datasets.py`, `refgame2-datasets-v1`):
  - **Determinism:** fully determined by (block seed, generation, partition).
  - **Disjointness:** one canonical-key registry per block keeps every partition apart.
  - **Adaptation:** minimal pairs. Each pair changes one thing, from: actor or patient attribute, role reversal, relation, step order, shared participant, modifier value, modifier scope, simultaneity. Partners are never adjacent.
  - **`audit_common`:** one frozen set of G0 scenes per block, repeated at every generation.
  - **Transfer sets:** their own seed namespace, checked to be disjoint from given blocks.
- **Rendering** (`render.py`, `refgame2-render-v1`):
  - **Scene sentences** in en, pt-BR and zh-Hans: "First, … Then …", re-mentions with "the", and simultaneity as "X and, at the same time, Y".
  - **Vocabulary** reused word for word from Phase 0.5.
  - **Receiver form:** neutral keys (a, s, e, f1–f6); the order of the event fields is shuffled every episode; options are words in the receiver's language; the form grows with the level (no modifier field before G2); an "I cannot tell" option.
- **Scoring** (`scoring.py`):
  - **Exact:** canonical equality.
  - **Components:** reported separately.
  - **Error labels:** budget, invalid message, invalid answer, abstained, wrong event count, step order, simultaneity, role reversal, modifier, relation, attribute.

**Generation mechanism:** `phase2/lineage/`.
- `client.py`:
  - **Model:** Opus 5.5, adaptive thinking (Opus 5.5 cannot turn it off), effort medium as in Phase 1.
  - **Calls:** structured JSON output; max_tokens set per call; system prompt cached.
  - **Failures:** refusals and unparseable replies come back as data=None and are never repaired.
- `play.py`:
  - **Episode flow:** send, measure (bytes; Phase 0.5's `lengths.py`, unchanged), receive, parse, score.
  - **Practice episodes:** feedback, memory rewrites, and bounded notes with a per-generation total.
  - **Frozen episodes:** no feedback, no memory change.
- `controller.py`: the immutable controller. Arms A, B and C; overlapping generations; cold start, practice, audit, proposal, selection, transmission; state saved at every boundary; resumes after an interruption.

**Tests:** `phase2/tests/`, 36 offline tests. They cover:
- **Semantics and scoring:** canonical semantics; minimal contrasts; disjoint and deterministic partitions; several hundred valid scenes per level; the form's round trip in every language; malformed answers failing cleanly; no canonical IDs in the sentences; scoring labels.
- **Channels:** byte budgets, including the 3-byte Chinese characters; over-budget messages not delivered; the receiver never seeing the scene; no audit scene reaching the improver; the language state never reaching a player.
- **Generations:** the newcomer starting from the packet; the survivor keeping its memory; replacement alternating; the fixed arm keeping M0; the recursive arm actually sending the revised improver text in the next proposal; two successive changes; a rejected candidate not spreading; selection ties going to the incumbent.
- **Matching:** the same scenes and sender order in every arm.
- **Guards:** the cost guard; resuming after an interrupted run.

The tests use a scripted model: a perfect oracle pair whose newcomer fails without a packet.

## 2. Decisions the plan left open

1. **Artifacts and who reads them [my call]:**
   - `speaker_X` memory, 1,500 bytes: rewritten by its owner after every practice episode.
   - `teaching_packet`, 1,500 bytes: becomes the newcomer's initial memory. It is capped at the memory size, so newcomer and survivor have equal memory limits.
   - `language_state`, 2,000 bytes: read **only by the improver**, never by a player. Otherwise both players would share a document, which would be an unmeasured extra channel between them.
   - `improver`, 2,500 bytes: the development instructions.
   - All caps are UTF-8 bytes.
2. **What the improver sees [my call]:** this generation's cold-start and practice records, the notes, both players' current memories, the current language state and packet, and the improver text in force. Never audit, selection or transfer data.
3. **Selection [my call, within plan §6.1 step 5 and §9.1]:**
   - **Players:** a fresh newcomer who starts from the packet plays the `selection_dev` scenes with a frozen copy of the player who will stay.
   - **Conditions:** no feedback; the newcomer sends first.
   - **Fitness:** compared lexicographically on exact successes, then retention successes, then mean bytes of successful messages (lower is better), then packet bytes (lower is better).
   - **Acceptance:** the candidate must be strictly better than the incumbent; a tie keeps the incumbent.
   - **Invalid candidates** (over a cap, or a missing field) are rejected without being played.
   - **First boundary:** the incumbent packet is empty.
4. **Recursive arm [plan §7.1]:**
   - The improver's permission to revise itself sits in the fixed wrapper; M0's text is identical in B and C.
   - The revised improver passes on **only with the packet it produced** (Promptbreeder-style hitchhiking).
   - B is checked by assertion to keep M0.
5. **Indexing [plan §6.1, my call]:**
   - **Audit:** the state *played* in generation g is audited in g, after practice.
   - **Proposal:** made at the end of g, as the candidate for g+1.
   - **Last generation:** no proposal after it.
6. **Cold start [my call]:**
   - **When:** at every g > 0, in every arm.
   - **Arm A:** both players there are fresh, so its cold start is a "from scratch" baseline.
   - **Results:** they join both players' histories only after the cold-start block ends.
7. **Arm A:** no proposal and no selection. Its cost per generation is therefore lower, which will be reported as cost and not hidden.
8. **Matched randomness:**
   - **Seeds:** scenes, sender order, field order and the display order of simultaneous events are seeded by (block, generation, phase, index). Arms on the same block therefore see identical episodes.
   - **Cold start differs:** A's cold start players are fresh, B's and C's are not.
9. **Languages:**
   - **Prompts:** EN and PT-BR written (`p2-prompts-v1`). ZH only if 2D runs it.
   - **First pilot:** **EN**. It is easiest to debug, and the plan allows it (§6).
   - **Review:** both languages need the researcher's review before 2C (plan §6). Samples are in `design/prompt_samples_{en,pt-BR}.md`.
10. **Probes:** the missing-message probe runs at every generation. The duplicate-signal probe is built in 2E from collisions in a lineage's own logs (literature review §6.5).

## 3. Parameters to calibrate in 2A (provisional)

| Parameter | Provisional | Calibrated by |
|---|---|---|
| Message byte limit per scene level | G0 12 / G1 24 / G2 36 | Competence medians at 600 bytes and pressure runs: aim for room to improve, neither ceiling nor universal failure |
| Practice episodes per generation | 8 at G0, 10 later (4 minimal pairs + 2 retention) | Fixed unless 2A shows too little or too much adaptation |
| Cold start / selection / audit | 2 / 6 (4 current + 2 retention) / 3 retention + 4 novel + 3 common + 1 probe | Kept small for cost |
| Notes | 300 bytes per note, 3,000 bytes per generation | Fixed |
| Memory / packet / state / improver / summary caps | 1,500 / 1,500 / 2,000 / 2,500 / 400 bytes | Fixed unless rejections show they bind badly |
| Effort | medium | Fixed (Phase 1) |

## 4. Cost model (to be replaced by measured costs in 2A)

**Calls per generation:**
- **B or C:** about 2 cold start × 2 + 10 practice × 4 + 11 audit × 2 + 1 proposal + 2 × 6 selection × 2, about **91 calls**.
- **A:** about **66 calls**.

**Price per call.** Phase 1 referential-game calls on Opus averaged about $0.01. Phase 2 prompts are longer, so assume $0.012–0.02 per player call and $0.10–0.25 per proposal.

**Per generation:** about $1.2–2.0 for B or C, and $0.8–1.3 for A.

**Main matrix** (3 blocks × 3 arms × 4 generations): about $40–60, which may exceed the $40 cap for 2C. If the measured costs confirm this:
- the plan says to cut auxiliary comparisons before the B/C comparison and the transfer test;
- the first cuts would be A's last generation or the size of the audit.

## 5. Deviations from phase_2.md

- **G3 not implemented:** the plan says to implement it only after Gate 2A.
- **Probes:** only the missing-message probe so far (see 2.10).
- **No ZH prompts yet:** written in 2D if needed.
- **`language_state` is improver-only:** the plan does not say who reads it; this is my call (see 2.1).

## 6. Open questions for the researcher

1. **Account balance.** Can you confirm that the account actually has about $100 of credit? The ledger cannot see the balance (plan §13).
2. **Prompt review.** Please review the EN and PT-BR prompt samples before 2C, and before 2D if it runs in PT-BR.
3. **Phase 1 offline cleanup carried into Phase 2 (plan §14):** the judge labels, the localization review, and the formal annotation. These remain open from Phase 1.
