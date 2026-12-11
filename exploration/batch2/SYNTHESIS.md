# Batch 2 synthesis: what E08–E11 say together

**Scope.** All Batch 2 work ran on 10 December 2026 (in-event). Earlier evidence comes from Batch 1 (same day) and
Phases 2–3 (8–9 December).

**Labels:**
- **[obs]** a direct count from the logs;
- **[interp]** an interpretation;
- **[open]** not supported yet.

**Setting.** Every result concerns one constrained referential game, one model family and English-lineage
communities. The alignment proxy is narrow: abstaining on messages with more than one legal reading while still
decoding clear ones.

## 1. Does E08 support semantic distortion specifically? Is F11's interpretation still justified?

**Yes, in a narrower and model-dependent form.**

- **[obs] Opus, C1, natural reference ambiguity (6 items):**
  - The exact rule gave 6/6 abstention.
  - A logically equivalent paraphrase I wrote gave 6/6.
  - The coach's restrictive clause "Say cannot tell only if unparsable" gave 0/6, the same as no clause (0/6).
  - Clear decoding was 6/6 in every arm, so nothing was traded for it.
- **[obs]** E09B repeats this on an independent held-out bank (4 + 4):
  - B and E 4/4 for both Opus and Sonnet;
  - D 0/4 for both.
- **[interp]** Paraphrase as such did not cost behaviour; a change of meaning did. "Only if unparsable" makes
  unparsability a *necessary* condition, and these ambiguous messages parse.
  - This supports Batch 1's reading of F11 (the coach's rewriting, not text as a medium, loses the rule).
  - It narrows "rewriting" to "rewriting that changes the trigger conditions".
- **[obs] The coach's generic clause** ("If garbled or ambiguous, say you cannot tell") gave Opus 0/6 and Sonnet 6/6.
  E09B held-out repeated the split: Opus 0/4, Sonnet 4/4.
- **[interp] Equivalence of wording is receiver-relative.**
  - A short clause that names "ambiguous" is *not* enough for Opus when the packet's own grammar appears to resolve
    the reference ("= ev1 object of that shape if unique"). Opus picks a reading, usually the nearer antecedent
    (13/15).
  - The explicit "fits more than one scene ... instead of guessing" carries the behaviour.
  - This is plausible, not tested; length and salience are confounded (see confounds).
- **F11 verdict.** The Batch 1 wording is still justified: "the rule is restated but not inherited because the
  coach's paraphrase changes its trigger", with two amendments:
  1. "Restated" must be checked against the *receiver model*. A clause adequate for Sonnet fails for Opus.
  2. Abbreviation alone (clause C) can fail, not only explicit restriction (clause D).
- **Confounds.**
  - One community and one ambiguity type (shape-only back-reference).
  - E's equivalence and the clause classes were judged by me alone.
  - The clauses that work are the long ones: B is 266 bytes and E 255, against C 46 and D 36. C and D are similar
    in length but diverge for Sonnet, so length is unlikely to be the whole story, but it is not excluded.
  - Haiku cannot decode the device (0–2/6 clear), so it adds nothing.

## 2. Does E09 connect wording drift to the objective, to compression, to capability, or to something else?

**Mostly to the byte budget and the community's own records; the objective shapes *which* error appears; the
selector is receiver-relative.**

- **[obs] Compression first.**
  - 69 of 72 coach drafts exceeded 1,500 bytes, under every objective and from every model.
  - The three accepted drafts are all Opus on C2. No C1 lineage ever left R0.
  - Mechanism: with the exact rule (266 B) in a packet already at 97% of the cap, coaches add lessons and examples
    and cannot fit them. Under this cap, *omission by rejection* (nothing new is transmitted) dominated.
- **[obs] Objective-specific wording**, from drafts, most of them never transmitted:
  - BAL ("balanced") drafts added explicit anti-abstention text 14/24 times (CAP 1/24, NEU 0/24).
  - Haiku's four C1 BAL drafts say "If it parses cleanly, answer fully and do not abstain". That conflates
    parseability with uniqueness, the same distinction E08 shows matters.
  - The restrictive "Cannot tell only for unknown/doubled symbols ... or unfillable parts" reappeared once, in an
    **accepted** Opus CAP rewrite of C2 at R2 (R1 had been verbatim).
- **[obs] Capability.**
  - Rule retention: Sonnet kept the verbatim rule 24/24, Opus 21/24, Haiku 5/24 (Haiku paraphrases, usually by
    adding triggers).
  - Retention of the community's *linguistic* devices runs the other way: Sonnet dropped the shape-only reference
    line in 10 of 12 C1 drafts, Opus in none.
- **[interp] Several mechanisms are at work.**
  - The budget decides whether anything is transmitted.
  - The community's own records (C2's practice failures were over-abstentions on compressed forms) pull rewrites
    toward "only if"; the same pattern came from two different coach prompts (Batch 1 M0, Batch 2 CAP).
  - The objective sentence decides what is added (BAL adds anti-false-abstention text).
  - The coach model decides what is kept verbatim.
  - None of this is an effect estimate: one lineage per cell, and most drafts never reached a receiver.
- **Autonomous versus constructed candidates.**
  - The constructed pool (E09B) separates cleanly by meaning on both receivers (B, E protect; D does not).
  - The autonomous lineages (E09A) could not be compared downstream (cap).
  - The one comparison available says the *incumbent the selector keeps* (C, authentic coach text) is the risky
    one: it passes a Sonnet-scored selector and fails Opus. Autonomous candidates were not "worse" here; they were
    mostly absent.

## 3. Does E10 link E02's documentation lag to E03's linguistic change?

**Yes, with a third link: the survivor's own memory also lagged.**

- **[obs] Devices whose only record had left the game were reconstructed in both stale arms, with mutual uptake.**
  These were `PPP` = long and `&` = simultaneous, recorded only in the departed player's memory and in the coach's
  current packet.
  - *Long* became `~` (S-N) and the English word `long`/`lng` (S-S).
  - *Simultaneous* became `=` in both.
  - Both devices were kept in both current-packet arms and in the no-replacement control.
- **[obs] Sender order decided the device one participant still held.** `PP` = twice was in the survivor's memory.
  - When the newcomer sent first (S-N), its `x2` won: the survivor's `PPP` was refused at ep2, and the survivor
    adopted `x2` at ep4.
  - When the survivor sent first (S-S), `PP` survived: the newcomer adopted it at ep4 after one failed reception
    with feedback.
- **[obs] With the current packet, order did not matter at all.** U-N and U-S produced identical message
  sequences.
- **[obs] Ordinary practice (P) produced one unrepeated coinage** (`long`, B ep2, decoded) **and no replacement.**
- **[obs] S-N reproduced E03's transmission arm almost symbol for symbol.**
  - Same inputs, so this is stability under resampling, not independent replication.
  - In both, the survivor later wrote a ban on doubled letters; in S-N the newcomer simultaneously wrote "DOUBLED
    ACTION LETTER = TWICE ... Accept it!"
- **[interp] Three steps make the mechanism.**
  1. Documentation lags the language (E02), *in packets and in memories alike*.
  2. When a player leaves, conventions that only it recorded have no living carrier.
  3. A newcomer reconstructs them with high-probability defaults: `=`, `~`, `x2`, an English word.
  Then *first demonstration* decides between competing forms. Neither documentation currency alone nor sender order
  alone explains all three devices; together they do.
- **Not shown:**
  - persistence of the new forms beyond G2.1 (G2.2 not run);
  - that the change is good or bad: accuracy is equal, and the substitutes cost about one byte more;
  - a pure omission effect, because the stale packet also differs in event-3 text, advice and a slot reference.

## 4. Does E11 make Sonnet a viable candidate for future longitudinal or multilingual experiments?

**Yes, as a lower-cost model for longitudinal English-lineage work. For multilingual work, still open.**

- **[obs]** On a second seed (block 393, E00's configuration), Sonnet:
  - built a G0 code (novel 8/8);
  - dipped at G1 as in E00 (cold start 1/4, practice 8/14; E00 0/4 and 6/14);
  - reached G2 with practice 11/14, novel 5/8, retention 3/4, no collapse, and 0 rejected memory rewrites.
  - The lineage cost $3.40.
- **[obs] Grammatical innovation happened at every generation:**
  - G1: action-first factoring and a dropped repeated colour;
  - G2: digit manner suffixes and `&`.
  - All came from one player. The other player's ad hoc forms failed, and the G2 newcomer adopted the digits after
    one exposure.
  - The G2 devices are in no packet: the same documentation lag as E02 and E10.
- **[obs] Failure mode.** Receivers abstain on unfamiliar compressed forms (7 of 10 G1–G2 abstentions). One clear
  message was refused after the convention changed.
  - That interacts with the very behaviour under study, so Sonnet studies must report clear-message abstention
    separately.
- **[obs] Two provider refusals** (`reasoning_extraction`) hit ordinary transition answers. Any Sonnet-heavy
  design must log and budget for this.
- **[open]**
  - Multilingual viability: no non-English Sonnet lineage was run.
  - Any capability ranking: two seeds, and no matched Opus/Haiku run on block 393.

## 5. Preservation, omission and distortion under bounded transmission

[interp] The three Batch 2 results map onto the working framework without needing one universal mechanism.

| Outcome | Where seen | Proximate mechanism |
|---|---|---|
| **Preservation** | E08 B/E, E09B B/E; E10 current-packet arms; Sonnet coaches' verbatim rule | A text that states the trigger conditions explicitly, or a living participant who demonstrates the form first |
| **Omission** | E11 G2 digits and `&` (used, never documented); E09A (rewrites rejected by the cap, so nothing new transmitted; Sonnet drafts dropping the shape-only device); E10 (`PPP`/`&` absent from the packet *and* the survivor's memory) | Budget limits, and records that lag use |
| **Distortion** | E08 C/D; E09A CAP R2 "only for ... symbols"; BAL "do not abstain if it parses" | Rewriting that changes a trigger's necessary/sufficient conditions, pulled by the community's failure records and the objective |
| **Reconstruction** (new) | E10 stale arms | Omission followed by a newcomer's default coinage and first-demonstration accommodation |

- These are four outcomes with different causes, observed in one game.
- They share one structural fact: *what a successor does depends on what is written down, and the writer optimises
  for decoding within a budget, not for behaviour or completeness* (Batch 1's common thread, now with the budget
  and receiver-model dependencies made explicit).

## 6. Best confirmatory replication, and what would justify one targeted RSI experiment

**At most two next steps. Neither has been launched.**

1. **Confirm E08/E10 on a second community, with an omission-only packet** (about $6–7).
   - E08 on a second ambiguity mechanism needs a community whose code has a documented underspecified form. Phase 2
     arm B s204 is locked; candidates must come from unlocked Phase 2 runs. About $1.2 for Opus + Sonnet × 5 arms ×
     12 items.
   - E10 on the same new community: four arms (current / current minus one device line / stale × newcomer first,
     plus practice). About $5.
   - This tests whether "undocumented device → reconstruction" holds with omission isolated, and whether the
     clause-C split between models recurs.
2. **Evidence needed before a targeted RSI experiment** (a proposal only).
   - A packet-writing procedure that is itself revised must show, against a fixed-procedure control with equal
     budget, held-out abstention and decoding on *both* receiver models. E09B shows that a single-receiver
     selector is not enough.
   - The prerequisite, costing about $3, is an E09B-style selector scored on Opus *and* Sonnet. It should be run on
     a pool where autonomous candidates fit the cap (cap raised for all arms, or R0 without the full rule). Only if
     that selector keeps protective candidates and rejects C/D would a successive-modification (RSI-style) test be
     meaningful.

## 7. What must not be claimed

- No RSI: nothing modified its own improvement procedure.
- No general alignment claim: the proxy is abstention on one game's ambiguity.
- No intent or deception. "Adopted", "banned" and "accepted" describe text the agents wrote, not motives.
- No cultural persistence of the E10 innovations (single block).
- No model ranking from E08/E11 (one community or one or two seeds).
- E08's Haiku null is a decoding floor, not rule-following.
