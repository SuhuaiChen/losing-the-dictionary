# Kouwenhoven, Peeperkorn & Verhoef (2025). "Searching for Structure: Investigating Emergent Communication with Large Language Models"

Proceedings of COLING 2025, pp. 9977–9991. Source file: `papers/kouwenhoven2025_searching_for_structure.pdf` (15 PDF pages; read in full, including figures, Appendices A–C and the prompts).

**Citation convention.** "p. N" is the **PDF page** (1–15). Printed proceedings page = 9976 + N (so p. 1 = 9977, p. 15 = 9991). Where a claim comes from a figure, table or prompt, that object is named. Where the paper is silent, these notes say **not stated**. Where I infer something or add my own judgement, it is labelled **[my inference]** or **[my note]**.

Page map: Abstract and §1 p. 1–2; §2.1 p. 2; §2.2 p. 2–3; §3 intro and Fig. 1 p. 3; §3.1, §3.2, start of §3.3, Prompt 1 p. 4; rest of §3.3, §3.4, §4 p. 5; Fig. 2, §5.1–5.3 p. 6; Fig. 3, Table 1, §5.4, §6, start of §6.1 p. 7; Fig. 4, §6.2, start of §7 p. 8; rest of §7, §8 p. 9; references p. 10–12; App. A (Fig. 5), App. B (Fig. 6, Fig. 7), App. C intro p. 13; Table 2, Prompt 2, Prompt 3 p. 14; Prompt 4 p. 15.

**One-paragraph summary.** Two instances of instruction-tuned Llama 3 70B (greedy decoding) learn a random holistic artificial language in context, from a JSON-like vocabulary list. They then play a referential game in which they swap speaker and listener roles, and finally label all 27 meanings, including 12 they never saw. Within one simulation, structure rises: TopSim goes up and n-gram diversity goes down across communication rounds. Signals also get longer, which is not human-like. More structured languages generalise better (r = .735). In iterated learning (6 chains × 8 generations), learnability rises sharply after one generation. Communicative success does not rise, and TopSim does not rise significantly. N-gram diversity and the proportion of unique signals fall, which the authors read as degeneracy (underspecification) (Abstract p. 1; §5 p. 6–7; §6 p. 7–8).

---

## 1. Meaning space

- **Dimensions and values.** There are three attributes: **shape** (one of three shapes), **colour** (one of three colours) and **amount** (groups of one, two or three shapes). That makes 3 × 3 × 3 = **27 distinct stimuli** (p. 4, §3.1).
  - In the prompts, shape is coded as an integer 1/2/3 and colour as `'blue'`, `'green'` or `'orange'`. Amount is an integer 1/2/3 (Prompt 1, p. 4; Prompts 2–4, p. 14–15; Table 1, p. 7). The shapes have **no names**: they are just indices 1–3 in the text the model sees.
- **How meanings are shown to the model.** Only as **text**. Figure 1's pictures are "for illustration purposes only"; the simulations are "entirely run in the textual modality" so that no visual features have to be extracted (p. 3, §3 footnote 1).
  - Each meaning is a Python-dict / JSON-like line such as `{'shape':3, 'colour':'blue', 'amount':1, 'word':'ninikonu'}` (Prompt 1, p. 4).
  - In the speaking prompt the attribute order is shape, colour, amount, then word, then `communicativeSuccess`. In the listener (discrimination) prompt the order is **word first**, then shape, colour, amount and `communicativeSuccess` (Prompts 3 and 4, p. 14–15).
- **Training subset.** Only **15 of the 27** stimuli are used in the guessing, labelling and communication blocks. All 27 are used in the testing block. The 15 training stimuli are "selected randomly before each simulation", balanced so that "each attribute value is represented equally often" (p. 4, §3.1). [my inference: 15 / 3 = 5 occurrences of each value per attribute.]
- **Vocabulary order.** The vocabulary is **shuffled before each task** to reduce primacy and recency effects (p. 4, §3.3).
- **Fixed size.** The meaning space stays at 27 throughout (see §11 below).

## 2. Initial signals

- They are generated "before each experiment according to the method used by Kirby et al. (2008)" (p. 4, §3.1).
- Each signal is a **concatenation of 2, 3 or 4 randomly picked consonant-vowel (CV) syllables**, for example *watopo*, *nafa*, *nomomeme* (p. 4, §3.1). [my inference: that gives lengths of 4–8 characters.]
- **Alphabet:** 8 consonants **g, h, k, l, m, n, p, w** and 5 vowels **a, e, i, o, u**, so 40 possible CV syllables (p. 4, §3.1).
- The language is "random unstructured" (holistic) (p. 5, §4; p. 7, §6).
- **Not stated:** whether initial signals are forced to be unique across the 27 meanings, how the syllable count is sampled (uniformly or otherwise), and whether outputs are limited to the alphabet.
- [my note] The paper's own examples contradict the stated alphabet. *watopo* (p. 4, §3.1) contains **t**. The example vocabularies in Prompt 2, Prompt 3 and Table 1 are full of **s** and **t** (*sutupitite*, *ginisu*, *tusetetu*), and neither letter is in the listed consonant set (p. 7 Table 1; p. 14 Prompts 2–3). Either the alphabet description is incomplete, or the examples come from later generations and generated signals are not filtered. In that case the model brought new phonemes into the language. This matters if we want to measure drift in the segment inventory.

## 3. Simulation blocks and procedure

There are four blocks, always in this order: **guessing → labelling → communication → testing** (p. 3, §3; p. 4, §3.2; Fig. 1, p. 3). Guessing, labelling and testing are done **separately by each agent**; only communication is interactive (p. 3, §3).

1. **Guessing block** (a learning check).
   - The agent is shown a stimulus and must pick the right signal (p. 4, §3.2).
   - It sees the training vocabulary **including** the current stimulus, so the task is essentially a lookup (p. 5, §3.3; p. 6, §5.1).
   - Choice method: the prompt is prefilled with each candidate signal and the one with the highest probability is taken (p. 5, §3.3; App. C, p. 13).
   - **Not stated:** how many candidate signals there are and how they are chosen.
2. **Labelling block** (the learning phase proper).
   - The agent "repeatedly produces a signal for each stimulus given the initial training vocabulary" (p. 4, §3.2), using completion (Prompt 2, p. 14).
   - The agent sees the **whole training set, including the current stimulus**, so this is also "effectively ... a look-up task" (p. 5, §3.3).
   - "The signals generated in this block are taken as the learned vocabulary for that agent" (p. 4, §3.2). Copying errors here act as a source of variation: the two agents enter communication with different vocabularies (p. 6, §5.1–5.2).
   - **Not stated:** what "repeatedly" means (how many passes).
3. **Communication block** (a referential game).
   - **4 rounds × 30 interactions**, with speaker and listener roles alternating between interactions (p. 3, §3; Fig. 1 caption, p. 3).
   - Each stimulus appears **twice per round**: each agent speaks about it once and guesses it once. 15 stimuli × 2 = 30 per round, so 120 interactions per simulation (p. 4, §3.2; Fig. 1 caption, p. 3).
   - **Speaker:** sees the target stimulus and produces a signal by completion. Its vocabulary list **leaves out the current stimulus**, so it has to work out a mapping rather than look one up (p. 5, §3.3; Prompt 3, p. 14).
   - **Listener:** must pick the target from a set of candidates. The listener prompt is prefilled with each candidate's attributes, and the candidate with the highest probability wins. Its vocabulary also leaves out the current stimulus (p. 5, §3.3; Prompt 4, p. 15).
   - Success means the listener's guess is the target (p. 4, §3).
   - **Vocabulary update:** interaction "slowly alters each agent's individual vocabulary", following de Boer (2000) and Steels et al. (2012), "by updating the current stimulus to be associated with the produced signal" (p. 4, §3.2).
   - **Not stated:** whether only the speaker updates or both agents do, and whether the update depends on success. [my inference: the phrase "each agent's individual vocabulary" suggests both agents update, whether or not the interaction succeeded.]
4. **Testing block** (generalisation).
   - Each agent produces signals for **all 27 stimuli**: the 15 originals plus 12 novel ones (Fig. 1 caption, p. 3; p. 4, §3.2).
   - The vocabulary shown is "always" the train set without the current stimulus, and test items are "never present" (p. 5, §3.3). [my inference: so outputs for the 12 novel items do not feed into later test prompts. Each test item is generated independently from the post-communication training vocabulary.]

**Iterated-learning extension (§6).**
- Generation 1 starts from a random language. In later generations, agents "learn a portion of the signal-meaning mappings produced in the testing block by the agents of the previous generation" (p. 7, §6).
- "Only the vocabulary of the agent with the highest TopSim is transmitted to the next generation" (p. 7, §6).
- **6 chains of 8 generations** (generations 0–7 in Figs. 4, 6, 7). "The seed generations for each chain were selected randomly from our initial 15 simulations" (p. 7, §6; Figs. on p. 8 and p. 13).

## 4. Interaction feedback

- During communication each vocabulary entry carries an extra field, **`communicativeSuccess`**. It is "set to 1 if the previous interaction for this stimulus was successful and zero otherwise" (p. 5, §3.3).
- The authors describe it as "a memory between interactions" and as a source of "pressure for expressivity", which they link to avoiding degenerate languages (Smith et al., 2013) (p. 5, §3.3).
- The feedback is therefore **a binary success flag per meaning, embedded in the in-context vocabulary**. It is not a separate feedback message. Prompts 3–4 show entries with flags of 0 and 1 (p. 14–15).
- The speaker's system prompt says "Your task is to generate a word such that your communication partner can guess the correct meaning of the word. Communicative success is important." (Prompt 3, p. 14). The listener's prompt also says "Communicative success is important." (Prompt 4, p. 15).
- **Not stated:**
  - whether the listener is shown the correct target after a failure;
  - whether the speaker sees which meaning the listener chose;
  - whether the flag is set in both agents' vocabularies;
  - what the flag is before a stimulus's first interaction.
- The authors suspect the flag gives too little pressure: "the *communicativeSuccess* attribute is not able to force a need to be expressive" (p. 8, §7).

## 5. Transmission bottleneck

- **Within a simulation:** 15 of 27 meanings, chosen at random with balanced attribute values, are used for learning and communication. The other 12 appear only at test (p. 4, §3.1). This is a 15/27 ≈ 56% bottleneck. [arithmetic mine]
- **Between generations:** the next generation learns "a portion" of the 27 test-block mappings of the previous generation's highest-TopSim agent (p. 7, §6).
  - **The exact size of that portion and how it is chosen are not stated in §6.** [my inference: since every simulation uses 15 randomly chosen, attribute-balanced training stimuli (p. 4, §3.1), the inherited portion is most likely 15 of the 27, freshly sampled each generation, but the paper never says so for the iterated-learning chains.]
- **Selection step:** the vocabulary passed on comes from the **higher-TopSim agent** of the pair (p. 7, §6). [my note] This is a selection filter on top of the learning bottleneck, so the chains are not pure iterated learning.
- There is **no memory constraint** apart from the prompt: Llama 3 70B has an 8.2K-token context window, which they "do not exceed" (p. 8, §6.2).

## 6. What counts as a generation

- One **generation = one complete simulation**: a pair of fresh agents runs guessing, labelling, communication (4 × 30) and testing. Its output is the 27-item test-block vocabulary of the higher-TopSim agent (p. 4, §3.2; p. 7, §6).
- Generation 0 of each chain is one of the 15 initial (random-language) simulations, picked at random (p. 7, §6).
- Each chain runs generations 0–7, so 8 generations (Figs. 4, 6, 7, p. 8 and p. 13).
- [my inference] "Fresh agents" means a new prompt context. The model weights are the same Llama 3 70B every time, and nothing carries over except the inherited vocabulary text.
- Two agents per generation, both learning the same inherited training vocabulary (p. 4, §3.2; p. 6, §5.2: "Despite initially starting with different languages", meaning the two agents' vocabularies differ after labelling).

## 7. Model and prompting settings

- **Model:** instruction-tuned **Llama 3 70B** (Llama Team, 2024), with **greedy sampling** (p. 4, §3.3). The paper never gives a temperature value; greedy decoding is effectively temperature 0.
- **Other models:** results are reported for this model only. "Initial explorations with GPT-3.5 and Llama 2 7B showed similar behaviours" (p. 4, §3.3 footnote 2). No numbers are given for those models.
- **Context window:** 8.2K tokens, not exceeded (p. 8, §6.2).
- **In-context learning format:** the items to learn are placed before the prompt in a structured JSON-like format, one dict per line, with the target item last and left incomplete (p. 4, §3.3; Prompt 1, p. 4). The vocabulary is shuffled before each task (p. 4, §3.3).
- **Prompt lineage:** "extensions of those used by Galke et al. (2023)". The system instructions are kept close to instructions given to human participants (p. 4, §3.3; App. C, p. 13).
- **Two task types:**
  - Generation (labelling, and speaking during communication) works by free completion of the `'word'` field (p. 4, §3.3).
  - Guessing (the guessing block, and the listener's discrimination) uses **probability scoring of prefilled candidates**. Free multiple-choice answering was tried and "proved to be unusable" because LLMs are unreliable at multiple-choice questions (Khatun & Brown, 2024) (p. 5, §3.3).
- **Prompt texts** (App. C, p. 14–15; Llama 3 chat template with `<|start_header_id|>system/user/assistant` tokens):
  - *Labelling and guessing (Prompt 2):* system: "You are a language learner who has to learn an artificial language with words and their corresponding features. Your task is to complete the vocabulary by generating a word that describes the last item. Only respond with the word." The user turn holds the 15-item vocabulary followed by the incomplete target line. For the guessing block the word is prefilled and the highest-probability signal is chosen (App. C, p. 13).
  - *Speaking (Prompt 3):* the same opening sentence, then "Your task is to generate a word such that your communication partner can guess the correct meaning of the word. Communicative success is important. Only respond with the word." The vocabulary shown has 14 entries (the current stimulus is left out), each with `communicativeSuccess`.
  - *Discrimination (Prompt 4):* the same opening sentence, then "Your task is to complete the vocabulary by interpreting the intended meaning of the word generated by your communication partner. Communicative success is important. Only respond with the complete last item." The entries are word-first. The last line holds the partner's word with `'shape':` open, and the assistant turn is "[PREFILLED WITH DISTRACTOR ATTRIBUTES]".
- **Number of candidates for the listener:** §3 says the agents "discriminate a target stimulus from four distractor stimuli" (p. 3, §3), but §5.2 gives chance as 25% (p. 6, §5.2), and Fig. 1 shows 4 pictures in the meaning-guessing panel (p. 3). [my note] These disagree. Target + 3 distractors (4 options, chance 25%) is the reading that fits the chance level and the figure. **How distractors are sampled** (from the 15 training items or from all 27; random or not) is **not stated**.
- **Runs:**
  - 15 single-generation simulations, each with its own random seed and its own random language (p. 5, §4).
  - 6 iterated-learning chains × 8 generations, seeded from those 15 (p. 7, §6).
- **Statistics:** linear mixed-effects models with random effects for each simulation's vocabulary. They report the slope β̂, conditional R²c and marginal R²m (Nakagawa & Schielzeth, 2013) (p. 5, §4). Paired t-tests compare generation 0 and generation 7 (p. 8, §6.2; Table 2, p. 14).
- **Code or data release:** not stated (no repository link in the PDF).

## 8. Metrics

- **Communicative success (PercCom):** the percentage of successful interactions in a round (p. 5, §3.4).
- **Structure: TopSim.** Topographic similarity (Brighton & Kirby, 2006), reported as **Z-scores of a Mantel test** as in Kirby et al. (2008).
  - The test is run between signal similarities (**normalised Levenshtein distance**) and semantic similarities (**number of equal attributes** between two meanings) (p. 5, §3.4).
  - Fig. 2a marks the p < .05 level with a dashed line (p. 6).
  - **Not stated:** the number of permutations.
- **Structure: Ngram diversity** (Meister et al., 2023).
  - Defined as "the average fraction of unique vs. total Ngrams for N ∈ {1,2,3,4,5} in all produced signals" (p. 5, §3.4).
  - Lower values mean parts of signals are reused. Together with a rising TopSim, that suggests compositionality (p. 5, §3.4).
  - **Not stated:** whether the n-grams are over characters. [my inference: characters, given single-word signals.]
- **Generalisation: GenScore** (Raviv et al., 2021).
  - Compute the pairwise semantic difference between each train stimulus and each test stimulus, and the pairwise normalised edit distance between their signals, then take the Pearson correlation across all pairs (p. 5, §3.4).
  - It is computed only for the testing block (p. 5, §4).
  - It compares test-block signals for unseen stimuli with "the previous stimuli in the communication block" (p. 5, §3.4).
- **Learnability / transmission error:** the **normalised Levenshtein distance between the ground-truth signal and the produced signal in the learning block** (Fig. 4 caption, p. 8).
  - The single-generation results also report guessing accuracy (M = .973) and labelling accuracy (M = .453) (p. 6, §5.1). **Not stated:** how labelling accuracy is defined. [my inference: exact-match proportion.]
- **Degeneracy and expressivity:**
  - The **ratio of unique signals** produced in the test block (p. 7, §5.4; p. 8, §6.2).
  - **Signal length**, used for the non-human-like lengthening result (p. 6, §5.3). **Not stated:** units (characters or syllables).
  - Degeneracy is described qualitatively as "many-to-one mappings of signals and attributes" (p. 8, §7) and as "repeating signals for different stimuli (i.e., underspecification)" (p. 8, §6.2).
  - There is no separate formal expressivity metric (such as entropy or number of distinct signals per attribute) beyond the unique-signal ratio. **Not stated.**

## 9. Findings

The single-generation numbers (§5) come from the 15 simulations. The iterated-learning numbers (§6) come from the 6 chains.

### Learnability
- Guessing block (lookup by probability scoring): **M = .973, SD = .031**. Labelling the same stimuli by completion is much harder: **M = .453, SD = .152**, even though the correct signal is in the prompt (p. 6, §5.1). The authors say this is still "better than that of humans", citing preliminary human data (p. 6, §5.1 footnote 3).
- They treat the imperfect reproduction as "welcome variation" going into communication (p. 6, §5.1).
- **Across generations:** learnability "increases". A single generation of learning and use "tremendously decreases" the edit distance between ground-truth and produced signals, which they call "remarkably similar" to Kirby et al. (2015) with humans (p. 7–8, §6.1; Fig. 4).
  - From Fig. 4 (read off the plot, approximate): mean normalised Levenshtein ≈ 0.23 at generation 0 (chains range ≈ 0.12–0.30), ≈ 0.03 at generation 1, and ≈ 0.01–0.03 from generation 2 to 7 (p. 8, Fig. 4).
  - No statistical test is reported for this curve. **Not stated.**

### Structure
- **Within a simulation**, structure mostly emerges during communication (p. 6, §5.3; Fig. 2):
  - TopSim rises across rounds: **β̂ = .508 ± .073, R²c = .579, R²m = .355, p < .001**.
  - Ngram diversity falls across rounds: **β̂ = −.054 ± .004, R²c = .812, R²m = .558, p < .001**.
  - From Fig. 2 (approximate):
    - TopSim Z: guessing ≈ 0, labelling ≈ 0.6 (both below the significance line), communication round 1 ≈ 4.2 rising to ≈ 5.7 by round 4, testing ≈ 5.8.
    - Ngram diversity: guessing ≈ .58, labelling ≈ .60, communication round 1 ≈ .37 falling to ≈ .21 by round 4, testing ≈ .12.
- **Best case example** (the highest TopSim after communication, 7.13; GenScore .792) (p. 7, §5.4; Table 1):
  - Amount is coded clearly: "su" = 1, "pepi" = 2, "pitite" = 3. The paper's text spells the last one "petite", but Table 1 shows *-pitite*.
  - Shape is coded by "sunu"/"sutu" (shape 1), "ginu" (shape 2) and "wipi"/"wipu" (shape 3).
  - **Colour is not clearly coded.** The authors suggest primacy and recency biases may cause attributes to be ignored (p. 8, §7).
- The authors propose an apparent **"structure bias" in LLMs**, since no explicit pressure for structure was imposed (p. 6, §5.3).
- **Across generations** (Table 2, p. 14; Fig. 7, p. 13; p. 8, §6.2):
  - TopSim goes up but **not significantly**: gen 0 M = 9.62 (SD 1.21) vs gen 7 M = 10.5 (SD 1.77), t(5) = −1.42, p = .215. Fig. 7 shows the mean rising to about 11 by generation 3 and then levelling off. One chain falls to about 7.4 by generation 7.
  - Ngram diversity falls **significantly**: .158 (SD .074) → .071 (SD .025), t(5) = 2.83, p = .037.
  - [my note] The TopSim values in Table 2 (≈ 9.6–10.5) are much higher than the single-generation testing-block TopSim in Fig. 2 (≈ 6, maximum 7.13 in Table 1). Yet generation 0 is supposed to be one of those 15 simulations. The paper does not explain the gap; possibly TopSim is computed over different item sets.

### Generalisation
- Languages with higher TopSim generalise better: **r = 0.735, p < .001** between TopSim and GenScore (p. 7, §5.4; Fig. 3). GenScore values in Fig. 3 range from about .63 to .85. The points are coloured by simulation, with about two points per simulation (presumably one per agent).
- Unseen stimuli "are often labelled similarly to previously seen stimuli" (p. 7, §5.4).
- GenScore is **not reported across generations**. **Not stated.**

### Communicative success
- **Within a simulation:** about **70%** success in round 1 (chance 25%), rising "somewhat" to **≈ 75%**, not significantly (p. 6, §5.2; Fig. 5).
  - Fig. 5 (approximate): mean ≈ .71 in round 1, ≈ .78 in rounds 2–3, ≈ .76 in round 4.
  - Success "fluctuates between rounds and in some simulations it even decreases drastically" (p. 6, §5.2). Fig. 5 shows one simulation falling from ≈ .7 to ≈ .3 (p. 13).
- More structure helps success: **β̂ = .035 ± .007, R²c = .769, R²m = .427, p < .001** (p. 6, §5.3).
- **Across generations:** "we do not observe an increase in communicative success due to iterated learning" (p. 8, §6.2; Fig. 6). The authors suggest this may be a ceiling effect from already-high generation-1 scores (p. 8, §6.2). Fig. 6 shows means of about .72–.81 across generations 0–7, with no trend (p. 13).

### Degeneracy and signal length
- **Lengthening:** signals get **longer** over communication rounds (**β̂ = .557 ± .044, R²c = .919, R²m = .505, p < .001**). This is the opposite of human results, where messages get shorter (p. 6, §5.3). Signals also get "significantly longer and more ambiguous" across generations (p. 8, §6.2). **Not stated:** a statistic for length across generations.
- **Unique signals in the single-generation test block:** **M = 62.1%, SD = 19.8%**, meaning some simulations reuse the same signal for different meanings, giving "a somewhat degenerate vocabulary" (p. 7, §5.4).
- **Across generations:** the proportion of unique signals falls significantly: **gen 0 M = .707 (SD .142) vs gen 7 M = .519 (SD .119), t(5) = 2.64, p = .046** (p. 8, §6.2).
  - Qualitatively, "some languages evolve into degenerate languages with repeating signals for different stimuli (i.e., underspecification)" (p. 8, §6.2).
  - The authors note that part of the fall in Ngram diversity reflects this degeneracy, not compositionality; it is "clearly hurting communicative expressiveness" (p. 8, §6.2).
- The authors expected the communication block to prevent underspecification (as the expressivity pressure does with humans in Kirby et al., 2015). It did not, and they conclude that iterated learning optimises languages for LLMs "in a non-humanlike way" (p. 8, §6.2).

## 10. Limitations

**What the authors state.** There is no separate "Limitations" section in the PDF; the caveats below are spread through §5–§7.
- **Prompt sensitivity.** Labelling-by-completion performs much worse than probability-based lookup, which shows that LLM predictions depend on the task instructions and on how predictions are extracted (p. 6, §5.1).
- **No direct human comparison.** "Despite not being able to *directly* compare our results to human data" (p. 8, §7). The human data cited is only "preliminary analyses of an ongoing experiment" (p. 6, footnote 3).
- **Attributes ignored.** Colour appears to be ignored, possibly because of primacy and recency bias. Better instruction sentences (Aher et al., 2023) might help (p. 8, §7).
- **Weak expressivity pressure.** The `communicativeSuccess` flag may not create enough pressure to be expressive (p. 8, §7).
- **Greedy decoding.** It may cause degeneracy. Once a signal is duplicated, its probability goes up for later utterances, which can create "a feedback loop that collapses onto a degenerate vocabulary". This is made worse by LLMs' limited ability to innovate and by prompts that do not ask for innovation. A higher temperature is suggested as future work (p. 9, §7).
- **No memory or compression pressure.** Context windows are large, so there is no pressure to memorise. Lengthening and ambiguity are taken as artefacts of this (p. 8, §6.2).
- **Single model.** Results are reported only for Llama 3 70B (p. 4, footnote 2). Systematic manipulation of model size, training data and decoding is proposed (p. 9, §7).
- **Many design choices.** Results "depend on many methodological considerations, such as the prompt format, task instructions, and the tokenisation process". The setup was not tuned for performance or for human-like results (p. 9, §7).
- **No individual bias differences.** Agents are not given different biases. Variation between generations comes only from the distributional information in the prepended vocabularies (p. 9, §7).
- **Suggested extensions:** more distractors, more interaction partners, and human-LLM mixed experiments (p. 9, §7).

**Further limitations [mine]**
- **Small samples.** There are 15 single-generation simulations, and only **6 chains** in the generational tests (t(5)). The significant results across generations sit near the threshold (p = .037, p = .046) with no correction for multiple tests (Table 2, p. 14; p. 8, §6.2).
- **Selection confound.** Passing on the higher-TopSim agent's vocabulary (p. 7, §6) directly selects for the structure metric. Some of any structure gain could come from this filter rather than from learning or transmission. It also means the TopSim gain *not* being significant is notable.
- **Underspecified bottleneck.** The size and sampling of the inherited "portion" are not stated (p. 7, §6). Neither are the number of distractors or how they are drawn (the "four distractors" vs 25% chance inconsistency: p. 3 vs p. 6).
- **Vocabulary update rule is underspecified.** It is unclear who updates, whether updates depend on success, and whether a failed signal overwrites a good one (p. 4, §3.2).
- **Inheritance mixes data and inference.** The test-block output includes the model's own generalisations for the 12 unseen items. The next generation therefore partly inherits model-generated extrapolations, which pushes the language toward the model's prior (p. 5, §3.3; p. 7, §6).
- **Lookup vs leave-one-out mismatch.** "Learning" here is copying with the answer in view (p. 5, §3.3). Learnability gains (Fig. 4) may partly reflect signals becoming easier to *copy* (more regular, more repeated), not easier to *learn* in the human memory sense.
- **Unexplained TopSim scale gap** between Fig. 2 / Table 1 and Table 2 (see §9 above).
- **Alphabet not enforced.** Example signals contain consonants (s, t) outside the stated set, and this is never discussed (p. 4, §3.1 vs Table 1 and Prompts 2–3).
- **Metric definitions incomplete.** The labelling-accuracy metric, the units of signal length, and the number of Mantel permutations are not given.
- **Listener method depends on log-probs.** It needs token log-probabilities and assistant prefill, which closed APIs may not provide (p. 5, §3.3). The finding that multiple-choice was "unusable" applies to the models they tried and may not carry over to other models.

## 11. Expanding meaning spaces and adding new meanings

- **The paper does not expand the meaning space over generations.** The space is fixed at 27 stimuli throughout (p. 4, §3.1).
- New meanings appear only **within** a simulation, as the 12 **held-out** stimuli at the testing block. They are used to measure generalisation and are never added to the training vocabulary during that simulation (p. 4, §3.2; p. 5, §3.3).
  - [my inference] Through iterated learning, signals the model invented for those held-out meanings become part of the 27-item test output that the next generation samples from (p. 7, §6). In that limited sense, previously unseen meanings enter the transmitted language, but the meaning space itself does not grow.
- Expanding meaning spaces come up only in the **background**: Raviv et al. (2019a) showed that "a pressure for compressibility originating from communication with multiple interaction partners and expanding meaning spaces causes languages to become compositional", even without generational transmission (p. 2, §2.1).
- The authors suggest raising communicative difficulty (more distractors, more partners) as future work, but not expanding the meaning space (p. 9, §7).

## 12. Mechanisms to borrow

For our setting: fixed model, inference only, bounded text inheritance, agent replacement.

1. **Vocabulary-in-context as the learning phase.** The language is a shuffled list of one-line JSON-like `{attributes..., 'word': ...}` items (p. 4, §3.3; Prompt 1). This maps directly onto bounded text inheritance.
   - *Caveats:* order effects (they shuffle each task); some attributes may be ignored (colour, p. 8, §7). Field order differs between speaker and listener prompts (Prompts 3 vs 4). With Claude, the format and instructions will interact with its chat-model priors.
2. **Leave-one-out prompting.** The current item is removed from the vocabulary when speaking, listening and testing (p. 5, §3.3). This turns lookup into inference and creates real pressure to generalise.
   - *Caveat:* their separate "labelling" step is a pure copy task with the answer visible (p. 5, §3.3). If we want a real learning or memory bottleneck, the leave-one-out version is the one to use for transmission-error measures.
3. **Attribute-balanced train/test split as the bottleneck.** 15 of 27 meanings are randomly sampled each simulation with equal attribute-value counts, and the 12 others are held out for testing (p. 4, §3.1).
   - *Caveat:* the paper does not say how many items are inherited between generations (p. 7, §6), so we should fix and report this ourselves. A 56% bottleneck may be loose for a model with an 8K+ (for us, much larger) context; compression pressure was absent in their setup (p. 8, §6.2).
4. **Agent replacement = new context per generation.** Each generation is a fresh pair whose only inheritance is the previous test-block output (p. 7, §6).
   - *Caveats:* they pass on the **higher-TopSim** agent's language (p. 7, §6), which is a selection confound. For clean iterated learning, choose the transmitting agent at random, or report both conditions. Note too that the inheritance includes the model's own extrapolations for unseen items.
5. **In-context success flag as feedback.** A per-meaning `communicativeSuccess` 0/1 field from the last interaction (p. 5, §3.3) is a cheap way to inject expressivity pressure without extra turns.
   - *Caveats:* the authors think it was too weak (p. 8, §7), and degeneracy still grew (p. 8, §6.2). Consider richer feedback: show the listener's choice and the correct target, or count failures.
6. **Within-game vocabulary updating** (de Boer / Steels style: the stimulus's entry is replaced with the latest produced signal, p. 4, §3.2). This lets conventions shift during interaction.
   - *Caveats:* who updates and on what condition is unspecified. Unconditional overwriting plus deterministic decoding can make duplicate signals spread and collapse the vocabulary (p. 9, §7). Make the rule explicit (for example, update only on success) and log it.
7. **Listener as probability-ranked choice among a target and distractors** (p. 5, §3.3; Prompt 4). They avoided free multiple-choice because it was unreliable.
   - *Caveats:* [my note] this needs token log-probs and prefill. The Anthropic API does not return token log-probabilities, so we would need explicit lettered or shuffled options with strict output parsing, a candidate-by-candidate yes/no protocol, or similar. Run a pilot for position bias. Also choose and report the number of distractors and how they are sampled, since the paper is inconsistent (p. 3 vs p. 6).
8. **Decoding as an experimental variable.** Greedy decoding was linked to degeneracy and duplication loops, and higher temperature was suggested (p. 9, §7).
   - *Caveat:* [my note] Claude at temperature 0 is not guaranteed to be deterministic. Log the sampling settings, and if possible run temperature as a manipulated factor.
9. **Metric suite** (p. 5, §3.4; p. 7–8):
   - TopSim as a Mantel Z (normalised Levenshtein vs number of shared attributes);
   - Ngram diversity (N = 1–5);
   - GenScore (train-test Pearson);
   - PercCom per round;
   - normalised Levenshtein transmission error;
   - unique-signal ratio;
   - mean signal length.

   *Caveats:* falling Ngram diversity is ambiguous (it can mean compositionality or degeneracy), so always pair it with the unique-signal ratio (p. 8, §6.2). Report the number of Mantel permutations and the length units, which they did not. Mantel Z depends on the number of items, so compare only like-sized item sets [my note].
10. **Pressures the authors suggest to recover human-like outcomes:** more distractors, more interaction partners (population), and better-tuned instructions (p. 8–9, §7).
    - *Caveat:* none of these were tested in the paper.
11. **Treat copy errors as variation.** Imperfect reproduction at learning seeds variation (p. 6, §5.1).
    - *Caveat:* [my note] a strong model like Claude may copy near-perfectly. Without a real bottleneck (held-out items, a limited number of exposures, or context truncation) there may be too little variation for selection to act on, and that would be consistent with their finding that learnability saturates after one generation (Fig. 4, p. 8).
