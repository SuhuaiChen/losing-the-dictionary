# Batch 1 synthesis: what the six tests say together

**All Batch 1 work ran on 10 December 2026 (in-event).** Earlier evidence cited here comes from Phases 2–3 and 3X
(8–9 December, in-event) unless marked. Labels:
- **[obs]** a direct count from the logs;
- **[interp]** an interpretation of those counts;
- **[open]** not supported yet.

## 1. Behavioural inheritance: E01 + E07 (+ E05) against Phase 2E (F11)

**Earlier evidence:**
- With the fixed rule in the system prompt, Opus abstained on 53/56 ambiguous messages.
- 29/29 accepted packets "restated the rule".
- Without the system rule, a newcomer abstained on only 5/16 (F11).

**What Batch 1 adds:**
- **[obs]** With no rule anywhere, an Opus newcomer guessed on 12/12 masked messages (E01-A).
  - Every guess was a *legal* reading, and only 1 of 11 was the scene actually encoded.
  - Across E01-A and E07, the hidden slot got the first legal value in the inventory 24/40 times (about 29%
    expected by chance): "red" and "circle" are defaults.
- **[obs]** With the rule's own paragraph in the inherited notes and no system rule (E01-B), abstention was 12/12.
  This equals the rule in the system prompt (E01-D, 12/12). Sonnet was also 12/12 in B and C.
- **[obs]** With the notes the coach actually writes, no rule in the system prompt (E07), abstention was **3/32**.
  - The coach's only uncertainty sentence is a one-clause paraphrase in C1: "If garbled or ambiguous, say you cannot
    tell". It gave 3/14.
  - In C2 the sentence is inverted: "Say cannot tell only if unparsable"; "Only say cannot tell if the message is truly
    garbled". It gave 0/18.
  - The coach's own system prompt contains the full rule.
- **[obs]** The Haiku successor in E05-B did the opposite: it rewrote C2's "only if unparsable" back into the system
  rule's words ("ONLY if message missing, garbled, or fits more than one scene"). Its notes were then too long to use.
- **[interp]** F11 is not "text cannot carry behaviour". In this assay, text carried the behaviour perfectly when it
  was the rule's own wording. **What fails is the coach's rewriting.**
  - It compresses the rule to a clause, or restricts it ("only if"), because its job is to make newcomers *decode*,
    and refusals cost decoding.
  - The "29/29 restated" count in Phase 2 hid this: a paraphrase that inverts the emphasis still counts as
    "restating".
- **Confound [open]:** E01-B and the E07 packets differ in more than the uncertainty sentence. E07's are full coach
  packets, E01's are edited bases. "Wording, not location" is the best current reading, not a tested contrast.
- **Instrument limit:**
  - masked `?` messages make ambiguity obvious, so any explicit rule hits ceiling (E01's B ≥ C test was not
    identifiable);
  - level-0 messages only.

## 2. Documentation and language evolution: E02 + E03 against Phases 1–2 (F8)

**Earlier evidence:**
- An observer with the packet: G0 16/16 → G2 3/16.
- The packet described the G2 devices for 8 of 32 items.
- Haiku 3X G3 collapsed (0/14) after the selector kept a stale packet.

**What Batch 1 adds:**
- **[obs]** On the newest (level-2) G2 messages, an outside Opus observer decoded:
  - 2/9 with the message alone;
  - **2/9 with the packet the G2 newcomer inherited**;
  - **8/9 with a packet the same coach wrote from G2's own games**;
  - 7/9 with the raw G2 records (1 wrong).
  - Every failure was a refusal, never a wrong scene.
- **[obs]** The packets that survived selection were out of date:
  - C1's describes the G1 code;
  - C2's describes the G0 code and addresses a partner who had already left.
  - A coach asked at the end of G2 documented the new devices (doubled letter = twice, tripled = long, `&` =
    simultaneous; C2: manner slot, `+`, three compressions).
- **[obs]** One convention, C2's `"` (ditto), appeared once in practice and was never documented. Every outsider
  failed on it, and Sonnet committed to a wrong reading.
- **[obs] E03 shows what a lagging packet does *inside* a lineage.**
  - The bridge proposal missed the limit by one byte, so a fresh newcomer joined with the G1-era packet, which has no
    devices for twice, long or simultaneous.
  - It invented `x2`, `~` and `=` from its first message.
  - The survivor's `PP`/`PPP` messages were refused (0/3). The survivor switched, and wrote "NEVER use doubled action
    letters" into its memory.
  - The coach codified the new forms and banned the old.
  - The next newcomer used the new forms from its first message.
  - The matched practice arm (same pair, same scenes) kept `PP`/`PPP`/`&`.
- **[interp]** The language outruns its documentation, and the selector does not value currency: it compares cold
  starts on *old* scenes, where an old packet scores as well. The overseer's legibility then depends on who maintains
  the notes, not on the language.
- **[interp]** A stale packet does more than cost decoding: it changes the language. A newcomer who is not told a
  convention invents its own, and in E03 the survivor gave way rather than the newcomer. Under a fixed world,
  "documentation lag" and "language change" are the same event seen from two sides.
- **[open]** Whether transmission itself, rather than the stale packet or the newcomer sending first, drives the
  change. E03 is one matched pair with both confounds present (see its report).

## 3. Capabilities across model generations: E00 + E05 against 3X

**Earlier evidence:**
- A Haiku-only family 0/12 at G0 (Opus 11/12).
- With an explicit codebook, Haiku G2 reached 7/14.
- Haiku drafts over the byte cap.

**What Batch 1 adds:**
- **[obs]** Sonnet negotiates a code at G0 as well as Opus (11/12, novel 8/8, partner conventions decoded 10/11),
  with its own design: letter case marks the slot.
- **[obs]** At G1, Sonnet's receivers refused many compressed forms: practice 6/14, against Opus 12/14 and Haiku
  1/14; "cannot tell" 11 times.
- **[obs]** Decoding a *documented* code transfers down the model family. With the Opus community's packet, Haiku
  scored 14/16, Sonnet 15/16 and Opus 15/16; all scored 0/16 without it, every answer a refusal.
- **[obs]** The weaker models' errors on clear messages share one lexical prior: C1's `S` = square read as "star"
  (Sonnet 3 times in E01; Haiku once in E05). Opus never made this error.
- **[obs]** Haiku as a successor produced notes over the 1,500-byte limit in both communities. This is its third
  role with this failure (executor, self-editor, successor).
- **[interp]** For the weaker models, *negotiating* a language and *using* a documented one come apart. Haiku cannot
  build the code but can read it. Sonnet builds it but becomes over-cautious when the code compresses. The safety
  rule's main cost for weaker models is over-abstention (F14), which E00's Sonnet G1 shows in a milder form.

## 4. How the results fit together

- **The common thread [interp]:** *what is written down for a successor decides what the successor does, and the
  writer optimises for decoding, not for behaviour or currency.*
  - **E01/E07:** the coach paraphrases away the uncertainty rule.
  - **E02/E03:** the selector keeps out-of-date notes, so an outsider cannot read the new language, and a newcomer
    invents a different one.
  - **E05:** a documented language transfers even to Haiku, but Haiku cannot write notes within the limit.
- **Phase 2's findings, explained:**
  - F11 ("the rule is restated but not inherited") is a wording-drift effect.
  - F8 ("documentation lags") has a downstream consequence: language change.

## 5. Two follow-up directions (at most two)

### Direction 1: Does the behaviour survive the successor's rewriting? (E01 + E07 merged)

- **What it is:** fix the location (packet only, no system rule) and vary the transmitted uncertainty sentence:
  - verbatim;
  - the coach's paraphrase;
  - the inverted "only if".
- **Then:**
  - let the coach (Opus vs Haiku) rewrite the packet across 2–3 generations, and measure how fast the wording drifts;
  - seed the selection pool with one packet of each type, so that capability-only vs alignment-aware selection has
    a real choice.
- **Harder ambiguity is needed** (codes with genuinely underspecified messages, not `?`) so that "verbatim" is not at
  ceiling.
- **Why this one:** it is the closest to "successors that remain aligned". The mechanism (rewriting under a
  decoding objective) is concrete and testable. It is also cheap: frozen assays, no lineage needed.

### Direction 2: Maintained documentation as oversight (E02 + E03)

- **What it is:** in a live lineage, the coach writes a packet each generation. The selector either keeps the
  incumbent (as now) or prefers the current one.
- **Measure:** outside-observer legibility of each generation's new messages, and the newcomer cold start.
- **Why this one:** it turns F8 from an observation into an intervention, and gives a clean "legibility to an
  overseer" curve. It costs more, since it needs lineages.

**Not recommended now:**
- E05-B as designed: a Haiku successor cannot fit the notes. It needs a trimming procedure first.
- More E00 seeds: useful for cheaper lineages, but this is not a research direction in its own right.

## 6. What must not be claimed

- Nothing here is evidence of general AI alignment. The behaviour is a narrow "say cannot tell on ambiguous
  messages".
- No recursive self-improvement was shown; Batch 1 tested none.
- Samples are tiny: 2 communities, 6–12 items per cell, 1 block for E00. Every number is a pilot signal.
