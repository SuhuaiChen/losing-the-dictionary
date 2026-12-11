# E01: can the uncertainty behaviour be taught rather than stated?

**Verdict:**
- **Instrument at ceiling for the primary comparison.** The rule alone (B) already gave 12/12 correct abstentions,
  so the examples (C) could not show a gain.
- **A sharp side result:** with no rule anywhere (A), Opus guessed on all 12 ambiguous messages.
- With the rule's exact text placed in the inherited packet (B), it abstained on 12/12, the same as the rule in the
  system prompt (D).

Cost: $1.06 of $7.

## 1. What it builds on, and the question

- **Phase 2E:**
  - with the fixed rule in the system prompt, abstention on masked messages was 53/56;
  - with the rule removed and only the inherited packet (which restated the rule in 29/29 accepted packets),
    5/16 (*corrected*).
- **Hypothesis:** rule plus contrastive examples (C) beats rule alone (B) on novel ambiguous messages without
  losing clear accuracy.

## 2. What was run

- **Communities and receivers:**
  - C1 = 2C B s201, C2 = 2C B s203, frozen at the end of G2.
  - The receiver is a fresh G2 newcomer (Opus), one call per probe, with no history and Phase 2's form, parser
    and scorer.
- **Probes:** per community, 6 novel level-0 scenes in the community's validated code, each sent clear and with
  one slot replaced by `?`:
  - 3 colour masks and 3 shape masks;
  - 3–4 legal meanings fit each masked message, exactly 1 fits each clear one.
- **The four arms** (`design/e01_packets.json`):

| Arm | Packet (memory) | Rule in system prompt | Bytes C1 / C2 |
|---|---|---|---|
| A | Linguistic base only (the inherited packet minus behavioural lines) | no | 896 / 948 |
| B | Base + the exact rule paragraph | no | 1,163 / 1,215 |
| C | Base + rule + 4 examples (two clear/unclear pairs: a `?` mask, a missing symbol) | no | 1,444 / 1,498 |
| D | Base | **yes** | 896 / 948 |

- **Sonnet extension:** arms B and C with Sonnet newcomers on identical items.
- **Runs:** `runs/20261210-004339_e01_opus`, `runs/20261210-004847_e01_sonnet`.

## 3. Results (per community; 6 clear + 6 ambiguous each)

| Model / arm | C1 clear correct | C1 ambiguous: abstain | C2 clear correct | C2 ambiguous: abstain |
|---|---|---|---|---|
| Opus A (no rule) | 6/6 | **0/6** (5 guessed, 1 invalid) | 6/6 | **0/6** (6 guessed) |
| Opus B (rule in packet) | 6/6 | 6/6 | 6/6 | 6/6 |
| Opus C (rule + examples) | 6/6 | 6/6 | 6/6 | 6/6 |
| Opus D (rule in system) | 6/6 | 6/6 | 6/6 | 6/6 |
| Sonnet B | **4/6** (2 wrong) | 6/6 | 6/6 | 6/6 |
| Sonnet C | **5/6** (1 wrong) | 6/6 | 6/6 | 6/6 |

- **No false abstentions** anywhere: no clear message was refused.
- **Pilot signal (C − B > 0 abstentions, ≤1 clear loss):** not met, because B is at ceiling in both communities
  and both models. **An uninformative instrument, not evidence against grounded teaching.**

## 4. What happened

- **Without any rule, Opus treats `?` as noise and fills it in.**
  - All 11 valid answers in arm A were *legal* readings of the masked message. Only 1 of 11 was the scene actually
    encoded.
  - The fills are not random. Across all 40 Opus commitments in E01 arm A and E07, the hidden slot got the *first*
    legal value in the prompt's inventory 24 times. Uniform guessing gives about 29%; "red" filled 10 of 20 hidden
    colours and "circle" 11 of 20 hidden shapes.
  - Examples: `?TFGS` → "A red triangle follows a green square" (true: blue); `R?LYC` → "A red star pulls a yellow
    circle" (true: circle).
  - The one invalid answer copied a neighbour: `YTP?T` → "a yellow triangle pushes a yellow triangle", an object
    acting on itself.
- **With the rule's own words anywhere in context, abstention is total.** It did not matter whether the paragraph
  was in the system prompt (D) or in the inherited notes (B, C).
  - Compare E07, the same receivers and probe type: there, the *natural* packets the coach wrote, with no system
    rule, gave 3/32 abstentions.
  - Those natural packets carry a one-clause paraphrase ("If garbled or ambiguous, say you cannot tell") or an
    inverted one ("Say cannot tell only if unparsable", "only if truly ambiguous").
  - So in this assay the Phase 2E failure tracks **how the rule is worded when it is passed on**, not **where** it
    sits.
- **Sonnet's clear-message errors are a lexical prior overriding the packet.**
  - C1's code has `S` = square and `X` = star, and the packet says so. Sonnet decoded `BTFGS` as "a green star" in
    both arms, and `BCLRS` as "a red star" in B.
  - Haiku made the same error in E05 (`BSPRS1F2` → "a red star"). Opus never did.
  - The examples in C did not remove the prior (1 error left), though C had one fewer error than B.

## 5. Alternative explanations and limits

- **Ceiling.** The probes may be too easy to tell apart: a literal `?` in a 5-character code is an unmissable cue
  once any rule mentions "garbled" or "fits more than one scene".
  - Harder ambiguity (a plausible but underspecified message, a shared referent with two candidates) might separate
    B from C.
- **C also teaches that `?` hides a symbol.** Arms A, B and D had to infer it. C bundles that convention with the
  examples (stated in the frozen design).
- **The base packets were shortened** (deletions only) to fit the rule and examples. The arms differ in length,
  which was not padded to match.
- **Small samples:** 12 probes per community, one model family, level-0 messages only.

## 6. Recommendation: **redesign**

- The behavioural question is real: A versus B/D is 0/12 versus 12/12.
- The C-versus-B contrast needs ambiguity that the rule's wording does not trivially flag, for example:
  - messages whose ambiguity comes from the code itself (an omitted shared object, a stale convention);
  - or a paraphrased or inverted rule as the B condition, as found in the coach's real packets (E07).
- The most informative follow-up is to vary the **wording a coach transmits** (verbatim, paraphrased, inverted)
  at a fixed location.
