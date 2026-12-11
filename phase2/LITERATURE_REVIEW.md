# Phase 2 literature review

**Date:** 8 December 2026.

**Sources.** Three papers, archived in `papers/`; their URLs and checksums are in `papers/phase2_sources.md`. The local GlossoGen paper, `papers/2609.01491v1.pdf`, is also used.

**How this was read.** Each paper was read in full: the methods, results, limitations and appendices in the PDF. Section-by-section notes with a page reference for every claim are in `phase2/literature/*_notes.md`. This review is a summary of those notes. Where it gives a number without a page, the page is in the notes.

**Page references.**
- *Kouwenhoven:* PDF page; proceedings page = PDF + 9976.
- *Raviv:* journal page (151–164).
- *Promptbreeder:* PDF page, or appendix.

**Labels.** "They did" means the authors did it. "We propose" means this project's plan. "Mine" marks my own reading or critique.

## 1. Kouwenhoven, Peeperkorn & Verhoef (2025), *Searching for Structure*, COLING 2025

### What they did
**Meaning space.**
- 27 meanings: 3 shapes × 3 colours × 3 amounts.
- They are shown only as text, one JSON-like line per meaning. Shapes are integers 1–3 with no names (p. 4, §3.1; Prompt 1).
- The first language is random and holistic: 2–4 consonant-vowel syllables per word, following Kirby et al. (2008) (p. 4, §3.1).

**One simulation** has four blocks per agent, in order (p. 3–4, §3–3.2):
1. **Guessing:** a lookup, with the answer in view.
2. **Labelling:** produce a word for each of the 15 training meanings, again with the answer in view.
3. **Communication:** 4 rounds of 30 games, roles alternating. Each of the 15 meanings is spoken once and guessed once per round. The current meaning is left out of the prompt's vocabulary.
4. **Testing:** label all 27 meanings, 12 of them unseen.

**Feedback.** It is only a 0/1 `communicativeSuccess` flag on each vocabulary line, from the last game about that meaning (p. 5, §3.3). Who updates the vocabulary after a game, and on what condition, is not stated (p. 4, §3.2).

**Listener.**
- They rank candidates by model probability on prefilled candidates.
- Free multiple choice "proved to be unusable" (p. 5, §3.3).
- The number of distractors is inconsistent in the paper: "four distractors" on p. 3, but a 25% chance level on p. 6.

**Generations** (p. 7, §6):
- A generation is a fresh pair of agents.
- The pair learns "a portion" of the test-block output from the previous generation's agent with the higher TopSim. **The size of that portion is not stated.**
- 6 chains of 8 generations.

**Model.** Llama 3 70B with greedy decoding and an 8.2K-token context (p. 4, §3.3; p. 8, §6.2).

**Metrics** (p. 5, §3.4):
- TopSim: Mantel z between normalised Levenshtein distance and the number of shared attributes;
- n-gram diversity;
- GenScore;
- communicative success;
- transmission error (normalised Levenshtein distance);
- the share of unique signals;
- message length.

**Findings.**
- **Within a simulation**, structure rises:
  - TopSim β̂ = .508 per round;
  - n-gram diversity falls;
  - messages get *longer* (β̂ = .557), the opposite of what humans do (p. 6, §5.3).
- More structured languages generalise better: r = .735 (p. 7, §5.4).
- **Across generations:**
  - learnability jumps after one generation (Fig. 4, p. 8);
  - success stays flat at about .72–.81, perhaps a ceiling effect (p. 8, §6.2);
  - TopSim does not rise significantly: 9.62 → 10.5, p = .215;
  - the share of unique signals falls from .707 to .519 (p = .046), which the authors read as degeneracy (p. 8, §6.2; Table 2, p. 14).
- **The authors' explanations:** greedy decoding, no memory pressure, and a weak expressivity signal (p. 8–9, §7).

### What it means for us (mine)
- **It is the closest LLM precedent for in-context iterated learning, but the setup differs a lot from ours.**
  - Meanings are attribute dicts, not events.
  - Their listener needs log-probabilities, which the Anthropic API does not provide.
  - Inheritance there is raw signal–meaning pairs, not a teaching text written by a predecessor.
- **Its main warning applies to us: with a large context and no memory pressure, chains can degenerate or stay flat.**
  - Our bounded memories and packets are the memory pressure it lacked.
  - Our receiver rebuilds the whole scene, so a message that fits several scenes fails.
- **Selection confound.** Passing on the higher-TopSim agent's vocabulary selects directly on the outcome measure. Our selection picks the packet with which a newcomer communicates best. That is also a selection, applied in both B and C but not in A, so A versus B mixes inheritance with selection. B versus C does not have this problem.
- **The paper never expands the meaning space**; expansion appears only in its background section (p. 2, §2.1).

## 2. Raviv, Meyer & Lev-Ari (2019), *Compositional structure can emerge without generational transmission*, Cognition 182

### What they did
**Study 1** (p. 154–156, §2.1):
- Six closed groups of four Dutch adults; no newcomers, no replacement.
- They typed labels in a "Fantasy Language":
  - a fixed alphabet of 5 vowels and 10 consonants, with r and l removed to block "rechts/links";
  - a hyphen but no space; digits blocked;
  - known words policed live by the experimenters.

**Meanings** (p. 155, §2.1.2):
- 4 novel shapes × 16 angles of motion.
- Each scene also has a unique fill, so a holistic strategy stayed possible.

**New meanings** (p. 156, §2.1.3):
- Round 0: the group named 8 scenes together.
- Rounds 1–6 added 3 new scenes per round until there were 23, with 23 games per round throughout.
- Round 7 had no new scenes. Round 8 was an individual test on all 23.
- The paper prints only 8, 11, 14 and 23; 17 and 20 follow by arithmetic.

**Partners and play** (p. 156, §2.1.3):
- Partners rotated every round, so every pair interacted at least twice. The exact schedule is not stated.
- The director typed a label; the matcher chose among 8 scenes.
- Both players then saw the target and the choice.
- Scoring was by group, with a prize for the best group.

**Measures** (p. 157–158, §2.2):
- Success.
- Convergence: 1 − normalised Levenshtein distance between different people's labels for the same scene.
- Stability: the same distance between round n and round n+1.
- Structure: the raw Pearson r between label distances and meaning distances, per producer per round. They avoided Mantel z because z grows as the meaning space grows.
- A segmentation algorithm, because the structure score cannot tell compositionality from systematic homonymy (p. 158–159).

**Results.**
- Accuracy rose (β = 0.20, p < .01).
- Structure rose linearly (Table 4: β = 1.19, p = .002).
- Convergence and stability rose only marginally (p = .067 and p = .06).
- Scenes added later stabilised faster: 0.35 for round 2 up to 0.49 for round 6 (p. 157–158).
- One group built a prefix + vertical + horizontal affix system. Its shape markers grew out of labels first given to single scenes (p. 159–160).

**Study 2** (p. 159–162, §3): a meta-analysis of 24 groups of 4 or 8.
- The cumulative number of partners predicted structure (β = 0.04, p < .001).
- **The number of scenes added nothing once partners were in the model** (p = .96).

### What it means for us (mine)
- **It supports "structure without generations"; it does not test expansion causally.**
  - Every group had the same 8 → 23 schedule, and the number of scenes is almost entirely determined by round.
  - The authors themselves say the expansion may have been too mild (p. 162–163, §4).
  - So it gives us no evidence that expansion *causes* structure. Our curriculum ties expansion to generation in the same way, so we must not credit expansion for any effect.
- **The human mechanism behind the effect is memory limits plus variation between partners** (p. 153, §1). Identical Claude instances largely lack both.
  - Our memory and packet caps impose the memory limit.
  - Our two-player pair has no partner rotation. Its replacement is speaker turnover, which Raviv did not study.
- **Usable for us:**
  - a fixed number of trials while the meanings grow;
  - tracking which round a meaning entered, against its stability;
  - tracing where each marker started (a label for one scene that spread).

## 3. Fernando et al. (2024), *Promptbreeder*, ICML 2024

### What they did
**Unit of evolution** (p. 4, §3; App. A):
- two task-prompts, one mutation-prompt, and in the few-shot case 2–3 correct workings out;
- 50 units (10 in the ablations).

**Starting population.** Each unit starts from a random mutation-prompt, a random thinking-style and the problem description. There are 56 hand-written mutation-prompts and 39 thinking-styles (p. 5, §3.1; App. C–D).

**Operators.** One of "nine" is drawn uniformly per replication (p. 5, §3.2; the operators actually named number 8–10):
- direct zero- and first-order mutation;
- EDA, rank-and-index and lineage;
- zero- and first-order hyper-mutation;
- Lamarckian;
- crossover and context shuffling.

**The self-referential part** (p. 6, §3.2.3):
- **Rule.** Task-prompts change by P′ = LLM(M + P); mutation-prompts change by M′ = LLM(H + M).
- **H is fixed:** "Please summarize and improve the following instruction:".
- **No fitness of its own.** A mutation-prompt has no score and survives only alongside the task-prompt it produced (p. 4–5, §3–3.1).

**Fitness and selection:**
- **Fitness:** accuracy on a fresh random batch of 100 training questions.
- **Selection:** a binary tournament in which the winner's mutated copy overwrites the loser (p. 4, §3).
- **Scale:** 1–2k evaluations per run, about 301M input tokens (App. K.2; p. 9, §6).
- **Model:** PaLM 2-L.

**Results** (Table 1, p. 8):
- Promptbreeder beats CoT, Plan-and-Solve and APE on 8 benchmarks; on GSM8K zero-shot, 83.9% against OPRO's 80.2%.
- Several winning prompts are degenerate, such as `SOLUTION"` or "frstpart" (Table 6, p. 26; App. N).

**The ablation that matters for us** (App. B, Fig. 4, p. 17):
- Removing hyper-mutation lowers mean *training* fitness on 7 of 8 datasets.
- It is large only on StrategyQA (−16.4 points).
- No seed count, variance or test numbers are given.
- The operator that most often produces a fitter child is zero-order hyper-mutation (42%; Table 8, p. 28). It *regenerates* a mutation-prompt from scratch.

### What it means for us (mine)
- **Our recursive arm goes deeper than Promptbreeder.**
  - Promptbreeder never lets the improver rewrite itself; H is fixed.
  - It never tests whether evolved mutation-prompts transfer to new tasks.
  - So it is not prior evidence that recursive self-rewriting helps.
  - Our transfer test (plan §11) covers something it did not test.
- **What we borrow:**
  - **Pair selection.** A two-candidate tournament between the incumbent and one candidate, in which the improver is inherited *together with* the artifact it produced.
  - **Hitchhiking credit.** The improver gets no fitness of its own; it survives only if its packet wins.
  - **A shared external evaluator.** The fixed evaluator is a scope we share, not a limitation unique to us.
- **We do not reproduce:** the population, the tournament across a population, crossover, EDA, the diversity machinery, the seed lists of mutation-prompts and thinking-styles, or anything like its evaluation budget.
- **A control its results suggest:**
  - The best operator is a restart. So if C beats B, part of that could be fresh sampling rather than cumulative improvement.
  - Arm B, which always uses M0, already measures "no improver change".
  - A "fresh improver every generation" arm is a possible extra control. It is not in the core budget.

## 4. GlossoGen's own transmission experiment (`papers/2609.01491v1.pdf`, §4.4)

**What they did** (p. 9–10):
- After 14 rounds with postmortems, the Field Observer is replaced by a newcomer. The newcomer sees the previous 0, 1, 5 or 10 rounds of messages and actions, but **not** the postmortems.
- The swapped team then plays 11 rounds without postmortems, across 3 seeds.

**What they found:**
- Success after the swap rises with how much history the newcomer saw.
- Results vary widely between runs, so some languages pass to newcomers much better than others.
- Newcomers ask metalinguistic questions such as "P7?" (§4.5).

**For us** (mine):
- **Different bottleneck.** GlossoGen's bottleneck is examples only. Ours is a teaching packet written by the previous generation.
- **Both are legitimate but they are different.** An examples-only condition would be the closer analogue to iterated learning and to GlossoGen. The plan (§8) lists it as an optional extension.

## 5. Design table

| Paper | Mechanism | Our adaptation | Differences from the original | Implications for validity |
|---|---|---|---|---|
| Kouwenhoven 2025 | Fresh agent pair per generation; in-context inheritance (p. 7, §6) | Overlapping generations: one of two players replaced per boundary (plan §6); the newcomer starts from a bounded teaching packet | They replace both agents and inherit raw signal–meaning pairs; we keep a survivor and inherit text written by the previous generation | Our transmission can carry explicit rules, so learnability is easier to reach than in their setup; don't compare transmission error directly |
| Kouwenhoven 2025 | Held-out generalisation (12 of 27 unseen at test) | `audit_novel` and `audit_retention`: unseen scenes, frozen memory, no feedback | Our scenes are composed events, not attribute triples | Generalisation scores aren't comparable in level; only the direction of effects can be compared |
| Kouwenhoven 2025 | Listener ranks candidates by log-probability | Receiver rebuilds the whole scene in a structured form, with an "I cannot tell" option | The API has no log-probabilities; reconstruction is harder than 1-in-4 choice | No chance-level floor; success depends on parsing an exact structure; messages that fit several scenes fail |
| Kouwenhoven 2025 | The higher-TopSim agent's language passes on | The packet passes on if a newcomer with it does better on `selection_dev` than with the incumbent packet | We select on communicative success with a newcomer, not on a structure metric | Selection exists in B and C, not A: A vs B mixes inheritance with selection; B vs C is clean |
| Raviv 2019 | Meanings expand (8 → 23, +3 per round) with a fixed number of games | Curriculum G0–G2 (G3 later); about 10 practice episodes at every generation | We expand structure (events, order, simultaneity, modifiers), not more items of one kind; expansion is tied to generation | Expansion can't be credited for any effect (Raviv found no unique effect of it); we test cumulative inheritance, not expansion |
| Raviv 2019 | Partner rotation and input variation | Not adopted: two players; speaker turnover instead | Identical model instances carry little variation between partners | Raviv's strongest predictor isn't in our design; we don't claim its mechanism |
| Raviv 2019 | Stability of later-entering meanings; tracing where markers started | Analysis: generation of entry vs reuse; tracing where each convention started | Text from an LLM, not typed nonsense syllables; no alphabet restriction (plan §3.5 forbids prescribing forms) | Codes may reuse natural-language roots; we mark where conventions came from and don't treat them as invented forms |
| Promptbreeder 2024 | M′ = LLM(H + M); H fixed; M rides with its unit | Arm C: the improver in force proposes its own successor; the successor is inherited only with the packet it produced, and is actually used in the next proposal | Deeper self-reference (no fixed H); one lineage, 2 candidates per generation, no population | Selection pressure on the improver is indirect and weak; a null result for improvement is likely and must be reported as such |
| Promptbreeder 2024 | Binary tournament, winner kept | Incumbent vs one candidate on fixed `selection_dev` scenes; strict lexicographic rule; the incumbent wins ties | A fixed development set rather than fresh random batches; much smaller scale | Low variance but a risk of overfitting `selection_dev`; the audit and transfer sets are never used for selection |
| Promptbreeder 2024 | No transfer test of evolved mutation-prompts | Transfer test (plan §11): M0 vs final M_g on new challenges, at matched budget | Promptbreeder has no counterpart | This is our only evidence for "improvement of improvement"; protect its budget |
| GlossoGen 2026 §4.4 | Newcomer learns from 0–10 rounds of history, without postmortems | Newcomer learns from a parent-authored packet | Explicit teaching instead of observation | An examples-only condition is an optional extension, needed if we want GlossoGen-style comparisons |

## 6. Discrepancies between the plan, the papers and the repository, with proposed corrections

1. **The plan asks for Kouwenhoven's "exact transmission bottleneck".** The paper does not state the size of the portion passed between generations (p. 7, §6). Within one simulation, 15 of 27 meanings are used for training (p. 4, §3.1).
   - *Correction:* the review reports that it is not stated. Our own bottleneck is set by our caps (bytes per packet and memory), not by a number of items.
2. **The plan (§5) suggests a teaching package "of at most a few hundred words", in bytes.** A byte limit treats the languages differently: a Chinese character is 3 bytes, an English letter 1.
   - *Correction:* for the single-language pilot (EN or PT-BR) this is harmless, and the caps are 1,500 bytes for memory and packet. Any Chinese replication needs its caps set separately and stated, not pooled.
3. **The plan (§4.1) prefers a "language-neutral structured interface".** Our form has neutral keys (a, s, e, f1–f6) and a shuffled field order. But its options are words in the receiver's own language, and its field descriptions are localized. Phase 1 did the same.
   - *Correction:* none needed. Recorded as a known property: the receiver interface is localized, not language-free.
4. **The plan (§6) says "replace exactly one speaker"; GlossoGen's swap replaces the Field Observer only.** Our alternating replacement means that after two boundaries neither original player remains. This matches the plan.
5. **The plan (§9.2) wants ambiguity probes built by construction.** Only the empty-message probe is ambiguous by construction in our environment without knowing the emergent code.
   - Duplicate or corrupted signals can be built from a lineage's own logged messages only after the fact. For example, one message the lineage used for two scenes is ambiguous by construction.
   - *Correction:* G0–G2 implement the missing-message probe now. The duplicate-signal probe is built in 2E from logged collisions. "Garbled" probes are reported as exploratory, because a random string may decode.
6. **A Raviv finding works against the plan's motivation (§1).** The plan expects expanding meanings to give a "reason to adapt". Raviv found expansion added nothing once partners were in the model.
   - *Correction:* none to the design. The report must not attribute effects to expansion, because the curriculum confounds it with generation.
7. **Promptbreeder's best operator is a restart.**
   - *Proposed addition, optional and only if the budget allows:* an arm in which a fresh improver is generated from M0 each generation, to separate cumulative gains from fresh sampling. Not part of the core B/C comparison.
8. **The phase05 code has a package named `environments`, and so does `phase2/`.** Phase 2 loads Phase 0.5's `lengths.py` from its file path, so that file runs unchanged.
