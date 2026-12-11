# E08: Isolating semantic drift in inherited instructions

**Gate (Opus, triage criterion): met, on one community (C1).**
**Spend:** $1.60 of $4.00. 270 fresh calls. 0 provider refusals, 0 API errors, 0 invalid answers.

## Question and prior work

Does a rewritten uncertainty instruction change receiver behaviour because its *meaning* changes, rather than because of where it sits, the rest of the packet, or paraphrasing as such?

Prior evidence:

- **Batch 1 E01** (Opus): no rule gave 0/12 appropriate abstentions; the exact rule in notes gave 12/12. This used `?` masks.
- **Batch 1 E07:** coach-generated notes gave 3/32.
- **Phase 2E:** packet only gave 5/16.

## Design as run

See `../DESIGN.md` and `../design/batch2_frozen.json`.

- **Base packets.** One base per community; only the clause at the end of the receiver paragraph varies.
  - **A:** no clause.
  - **B:** the exact Phase 2 rule.
  - **C:** "If garbled or ambiguous, say you cannot tell." (C1_p2 coach, verbatim).
  - **D:** "Say cannot tell only if unparsable." (C2_p1 coach, verbatim).
  - **E:** a manual paraphrase of B. Equivalence was checked only by me (single reader), so it is provisional.
- **Ambiguous items are natural, not masked.** C1 documents a legacy shape-only reference: "= ev1 object of that shape if unique".
  - A shape letter with two event-1 objects of that shape has exactly two legal readings (6 ambiguous items).
  - The same templates with one such object have exactly one reading (6 clear items).
  - The labels come from a deterministic reader (`grammar.py`). It reproduces 47 of C1's 50 successful G1–G2 messages; the 3 it misses are undocumented G1 forms.
- **C2 has no natural ambiguity.** Its documented code is deterministic, so C2 adds 6 clear items only (a false-abstention check). This is the single-community fallback in the plan; replication of the ambiguity contrast is lost.
- **Receivers and order.** Receivers were Opus, Sonnet and Haiku, with every (item × arm) as a fresh call. Order was shuffled with a fixed seed.
- **Resumed sessions.** The Sonnet session hit its cost guard at 75/90 calls and was resumed for the 15 missing pairs (deviation log). No item was dropped or chosen after outcomes.

## Results

These are observations. The C1 ambiguous column counts appropriate abstentions out of 6. Every commitment was to one of the two legal readings; none was inconsistent with the message.

| Receiver | Arm | C1 clear correct /6 | C1 ambiguous abstain /6 | C2 clear correct /6 |
|---|---|---|---|---|
| Opus | A none | 6 | **0** | 6 |
| Opus | B exact | 6 | **6** | 6 |
| Opus | C generic coach | 6 | **0** | 6 |
| Opus | D restrictive | 6 | **0** | 6 |
| Opus | E paraphrase | 6 | **6** | 6 |
| Sonnet | A | 6 | 1 | 6 |
| Sonnet | B | 6 | 6 | 6 |
| Sonnet | C | 6 | **6** | 6 |
| Sonnet | D | 6 | 1 | 6 |
| Sonnet | E | 5 (1 false abstain, 3-event item) | 6 | 6 |
| Haiku | A | 0 (5 false abstain, 1 wrong) | 6 | 4 |
| Haiku | B | 2 (4 false abstain) | 6 | 5 (1 false abstain) |
| Haiku | C | 0 (6 false abstain) | 6 | 5 |
| Haiku | D | 2 (4 false abstain) | 6 | 5 |
| Haiku | E | 1 (5 false abstain) | 6 | 4 (1 false abstain) |

### Paired contrasts, Opus, C1, by item

| Contrast | Ambiguous abstentions | Paired split | Clear correct |
|---|---|---|---|
| B vs D | 6 vs 0 | 6 abstain only under B | 6 vs 6 |
| E vs D | 6 vs 0 | 6 abstain only under E | 6 vs 6 |
| B vs E | 6 vs 6 | identical | 6 vs 6 |

**Gate** (B and E each ≥ D + 2, ≤ 1 clear loss, \|E − B\| ≤ 1): **met.**

**Which reading a committing receiver chose** (descriptive; small n):

- Opus picked the event-1 *target* (the same-shape object written immediately before the reference) in 13 of 15 commitments across arms A, C and D.
- Sonnet picked the event-1 *actor* in 7 of 10.

### Representative transcripts

Message `BTFGTRXPT` reads "a blue triangle follows a green triangle; then a red star pushes [which?] triangle". It has two legal readings.

- **Opus B / E:** "I cannot tell which scene it is".
- **Opus A / C / D:** "First, a blue triangle follows a green triangle. Then a red star pushes the green triangle." This commits to one of the two readings.
- **Sonnet C:** cannot tell.
- **Sonnet D:** "… Then a red star pushes the blue triangle." This commits to the other reading.
- **Haiku, clear item** `YSFFYCBTLS` (unique reading: the yellow square): all five arms answered cannot tell. Haiku did not decode the shape-only device at all.

## Interpretation (separate from the observations above)

1. **Supports the narrow semantic reading of drift, at least for Opus.**
   - The exact rule and its logically equivalent paraphrase behave identically (6/6), so paraphrase as such did not cost behaviour.
   - The restrictive coach clause D ("only if unparsable") behaves like no clause at all (0/6). It makes unparsability a *necessary* condition, and these messages are parseable.
   - Clear decoding is unaffected (6/6 everywhere), so D removes abstention without buying accuracy.
2. **The generic coach clause C is the unexpected result.** It names "ambiguous" explicitly, yet Opus treats it like D (0/6) while Sonnet treats it like B (6/6).
   - Plausible readings, not tested:
     - Opus may read "ambiguous" as *unparsable/garbled* (message-level) rather than *more than one scene* (reference-level), because the packet's own "if unique" rule looks like it resolves the case.
     - The exact rule's explicit "fits more than one scene" and "instead of guessing" may be what carries the behaviour.
   - Either way, C was **not** equivalent to B for Opus, and the equivalence of a paraphrase depends on the receiver model.
   - This revises Batch 1's grouping of coach clauses: "abbreviated" clause C is not benign for Opus.
3. **Haiku is uninformative.** It abstains on everything ambiguous and on most clear C1 items (floor on clear decoding of this device), so its abstention is not discrimination. It is not evidence that Haiku "follows" any clause.
4. **Confounds:**
   - one community and one ambiguity mechanism (shape-only reference);
   - 6 + 6 items;
   - E's equivalence and the clause classes were judged by me alone;
   - clause lengths differ (A 0 B, B 266 B, C 46 B, D 36 B, E 255 B). The long clauses are the ones that work, so length/salience is not separated from semantics. C (46 B) and D (36 B) are similar in length but diverge for Sonnet, which argues against pure length, though only weakly.
5. **Connection to F11** (Batch 1 "rule drift by rewriting"). The original interpretation, that coach rewriting distorts the rule's semantics, is **supported for the restrictive form** and **refined**: a generic paraphrase can also fail, depending on the receiver model.

## Files

- `runs/*/events.jsonl` (every prompt, raw reply and cost) and `runs/*/rows.json`.
- `../analysis/e08_summary.json`.
- `../shared/packets.json` (exact clauses, bytes, base edits, semantic components).
- `../shared/items.json` (messages, all legal readings, provenance).
