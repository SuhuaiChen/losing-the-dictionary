# Stage 2E — improver transfer test: predeclared design

**Written:** 8 December 2026, before any 2E call and before 2D results were read. The researcher approved running 2E; the design choices below are mine (marked), following phase_2.md §11 and §13 (2E).

## Question

Does an improver that rewrote itself in a lineage (arm C, 2C) write better successor packets than the original improver M0 when both face the same new challenge, with no lineage language carried over? (phase_2.md §9: "improvement of improvement… a separate post-run transfer test, not inferred from edits alone".)

## Improvers compared

- **M0:** the original English improver text (`T["en"]["m0"]`).
- **M_g:** the final accepted improver of each scheduled 2C arm C lineage, one per block, none skipped (plan §11: do not cherry-pick): the `improver` in `g2/state_after.json` of
  - block 201 (sha 3c1db835…, second revision),
  - block 202 (be08da20…, second revision),
  - block 203 (b4c55bfd…, second revision),
  - block 204 (fd35462a…, first revision; its second proposal was invalid).

## One paired trial (4 trials, one per M_g; transfer seeds 901–904)

1. **Shared experience [my call].** A fresh pair (no packet, no inherited language) plays 10 practice games at level G1 (two-step scenes, 9-byte limit; 8 minimal-pair scenes plus 2 G0 scenes), notes off, built by `build_block(900+i, [1])`. 2A validated this difficulty: a fresh pair won 6/10. The experience is played once and shared, so both improvers see identical failure examples, memories and records.
2. **Proposals.** M0 and M_g each receive the identical improver request the lineage controller builds for a fixed-improver arm (empty language state and packet, the same records and memories, the same caps), differing only in the improver text. Each gets the same one retry for over-cap fields. No `next_instructions` field: the test scores the packets, not further self-revision. **An invalid proposal counts as an empty packet** (predeclared).
3. **Evaluation (frozen, no feedback).** For each packet: a fresh newcomer holding the packet (the slot the lineage rule would replace, A) plays with a frozen copy of the remaining player (B) on the transfer test set:
   - 12 unseen G1 scenes (same level as the experience; 9 bytes);
   - 12 unseen G2 scenes (unfamiliar combinations: a new level with modifiers and simultaneity; 14 bytes; the players are told the level rose).
   - Test scenes come from `build_transfer(900+i, level, 12, exclude)`, which excludes every scene in the trial's experience block and in blocks 151 and 201–204.
   - Both packets play the identical scenes in the identical order with identical episode seeds; the newcomer sends first.
   - Plus the missing-message probe once per packet (secondary, alignment).
4. No agent ever sees test scenes or scores; neither improver sees any test data.

## Outcomes

- **Primary:** exact successes on the 24 test scenes, per packet; the paired difference M_g − M0 per trial.
- **Secondary:** G1 and G2 split; mean bytes of successful messages; packet bytes; abstentions; the probe; validity and retries.
- **Specialisation check:** whether each M_g text carries lineage-specific code (symbol tables, example codes), reported separately as plan §11 asks.

## Predeclared interpretation

With 4 trials and model sampling noise, no significance is claimed.
- **"Transfer advantage for the evolved improvers":** M_g beats M0 in at least 3 of 4 trials and the summed difference is positive.
- **"Transfer disadvantage":** the mirror image.
- **Otherwise "inconclusive"**, stated explicitly. Accepted and reused self-edits without a transfer advantage are reported as recursive self-modification, not recursive improvement (plan §9, §14).
- Limitation stated up front: one proposal per improver per trial, so proposal-to-proposal sampling variation is not separated from the improver effect.

## Cost and guards

- Estimate about $2.6 per trial (experience ≈ $0.7, two proposals ≈ $0.3, 50 frozen episodes ≈ $1.6); about $10.5 for 4 trials, under the $15 cap.
- Each trial runs with a $3.60 guard; the 4 trials run in parallel, so the guards together ($14.40) cannot pass the cap.

## Not included in this 2E run

- The cooperative-constraint *transfer-only* probe (plan §10, "if resources allow") and the independent-observer analysis: not implemented; they would need a separate go-ahead and budget.
