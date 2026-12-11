# Raviv, Meyer & Lev-Ari (2019). Compositional structure can emerge without generational transmission. *Cognition* 182, 151–164. doi:10.1016/j.cognition.2018.09.010

Research notes for the Phase 2 literature review. Read in full from `papers/raviv2019_compositional_structure.pdf` (text, tables and figures, all 14 pages).

**Citation format.** (p. N [PDF M], §X.Y). Journal page = PDF page + 150 (journal p. 151 = PDF p. 1). The paper's own section numbers: §1 Introduction; §2 Study 1 (§2.1 Method, §2.2 Results); §3 Study 2: meta-analysis; §4 General discussion; §5 Conclusion.

**What the PDF does not contain.** "Appendix A" (the full list of shapes and angles per stimulus version) and "Appendix B" (the meta-analysis model outputs) are referenced in the text (p. 155 [PDF 5], §2.1.2; p. 161 [PDF 11], §3.2) but are **online supplementary material only** (p. 163 [PDF 13], "Appendix A. Supplementary material"). I have not seen them. Raw data for Study 1: https://osf.io/wht86/ (p. 156 [PDF 6], §2.2). Data for the 18 extra groups is available "upon request" (p. 159 [PDF 9], fn. 3).

Values marked "≈ from Fig. N" are my readings of the plots, not numbers printed in the text.

---

## 0. One-paragraph summary

The study was framed against Kirby, Tamariz, Cornish & Smith (2015). Kirby et al. found that pairs who kept communicating without generational turnover developed holistic languages, and argued that compositionality needs both communication (an expressivity pressure) and transmission to new learners (a compressibility pressure) (p. 152 [PDF 2], §1). Raviv et al. argue that ordinary communication already contains compressibility pressures, from two sources: (a) talking with multiple partners and (b) an expanding meaning space (p. 153 [PDF 3], §1). In Study 1, six closed groups of four Dutch adults played a typed referential game in rotating dyads. The game used a nonsense alphabet, and the set of scenes grew from 8 to 23 over rounds. Structure increased significantly over rounds. Communicative success also increased significantly. Convergence and stability increased only marginally. One group developed a clean affixal system (shape prefix + up/down + left/right) (pp. 156–160 [PDF 6–10], §2.2). Study 2 was a meta-analysis of 24 groups (sizes 4 and 8). In it, the cumulative **number of partners** predicted structure, and the **number of scenes** added nothing once partners were in the model (p. 161–162 [PDF 11–12], §3.2). The paper has no single-dyad control, no fixed-meaning-space control, no chain or transmission condition, and no held-out generalisation test.

---

## 1. Participants, groups, sessions and overall design

### Study 1
- **N = 24 adults**: mean age 23.2, 18 women. **Six closed groups of four** (p. 154 [PDF 4], §2.1.1).
- A pilot with 3 groups had suggested that 3 groups were enough. The authors doubled this "to ensure that the results are robust" (p. 154–155 [PDF 4–5], §2.1.1).
- All were native Dutch speakers from the MPI for Psycholinguistics participant database (p. 155 [PDF 5], §2.1.1).
- **Pay**: €20–26, depending on time in the lab (2:00–2:45 h). The four members of the winning group got another €20 for the highest points (p. 155 [PDF 5], §2.1.1).
- Ethics approval: Faculty of Social Sciences, Radboud University Nijmegen (p. 155 [PDF 5], §2.1.1).
- Study 1 was part of a larger project on **group size** that also ran **six groups of eight**. Those are reported elsewhere (Raviv, Meyer & Lev-Ari, under review, "Larger communities create more structured languages"). The authors state that the compositionality results hold for all 12 groups, or for the six omitted groups alone (p. 155 [PDF 5], §2.1.1).
- **Session structure**: 8 rounds in about 2 hours (round count as given at p. 156 [PDF 6], §2.1.3). They fall into three phases:
  - **Round 0**: group naming phase.
  - **Rounds 1–7**: communication phase.
  - **Round 8**: individual test phase.
  - One or two experimenters were present throughout (p. 156 [PDF 6], §2.1.3).
- After the test, participants filled in a questionnaire, e.g. "Did you notice any structure in the scenes…?" and "Did you try to adopt your partner's language?". Then they were debriefed (p. 156 [PDF 6], §2.1.3). **Questionnaire results: not stated / not reported.**
- **Pilot** (Raviv, Meyer & Lev-Ari, 2017, CUNY):
  - 3 groups of 4.
  - Stimuli: four novel shapes in sizes 2–9 cm², each with a unique fill pattern.
  - Started with 8 items, and more were added over six rounds.
  - Structure increased significantly over rounds. On closer inspection this held perhaps for only 2 of the 3 groups.
  - Structure was mostly coded for shape, and little or not at all for size. The authors link this to the "shape bias", and so replaced size with motion in Study 1 (p. 154 [PDF 4], §1).
  - The pilot also deliberately **combined both pressures rather than teasing them apart** (p. 154 [PDF 4], §1).

### Study 2 (meta-analysis)
- **24 groups, 144 adults**:
  - the 6 Study 1 groups (24 people);
  - 120 more participants (mean age 24.9, 88 women), forming **6 small groups of 4** and **12 large groups of 8** (pp. 159–160 [PDF 9–10], §3.1.1).
- The extra participants were paid €40–46 for 4:30–5:15 h, including a lunch break. They were also native Dutch speakers from the MPI database, with Radboud ethics approval (p. 160 [PDF 10], §3.1.1).
- The 18 extra groups played an **extended 16-round version**:
  - the first 8 rounds were identical to Study 1;
  - then a lunch break, during which they were told not to talk about the experiment;
  - then rounds 9–15 (communication) and round 16 (second test) (p. 160 [PDF 10], §3.1.3).
- These 18 groups were run to test other hypotheses and are reported elsewhere. The meta-analysis itself "is not reported anywhere else" (p. 159 [PDF 9], fn. 3).
- *My observation (not resolved in the paper):* §2.1.1 says the bigger project had six groups of eight, but Study 2 uses twelve groups of eight (p. 155 [PDF 5], §2.1.1 vs p. 160 [PDF 10], §3.1.1). The paper does not explain the difference. Possibly six of the eight-person groups belong to another sub-project.

### Analysis framework (both studies)
- Mixed-effects regressions in R: lme4, and pbkrtest with the Kenward–Roger approximation for conservative p-values (p. 156 [PDF 6], §2.2).
- Groups are treated as the unit, analogous to participants in ordinary experiments (p. 156 [PDF 6], §2.2).
- All models converged with maximal random effects. Unless otherwise noted, these were random intercepts for the 6 groups and the 23 scenes, plus random slopes for all fixed effects by group and by scene (p. 156 [PDF 6], §2.2).

---

## 2. Meaning space

### Stimuli (Study 1; identical in Study 2, p. 160 [PDF 10], §3.1.2)
- Each stimulus is a **dynamic scene** with two semantic dimensions: **shape** and **angle of motion**. The authors call the result a "semi-structured, continuous meaning space" (p. 155 [PDF 5], §2.1.2).
- **Display**: each scene sits in a white 8 cm² frame. It contains exactly one of **four novel, ambiguous shapes** (2.55 cm²), which moves repeatedly from the centre of the frame in a straight line at a given angle. The shapes were made novel "to prevent easy labeling with existing words" (p. 155 [PDF 5], §2.1.2).
- **Idiosyncratic feature**: every moving shape token had a **unique blue-hued fill pattern**. This gives each scene a non-repeating feature, so a holistic strategy (individuating scenes by fill) remained possible (p. 155 [PDF 5], §2.1.2).
- **Why semi-structured**: some features (shape, direction) repeat across scenes and some (fill) do not, "to simulate the real world" (p. 155 [PDF 5], §2.1.2).
- **Why motion is continuous**: the design does not suggest any particular way of categorising motion. Participants "could differ in the way they categorized what is 'new' and what is a 'recombination'" (p. 155 [PDF 5], §2.1.2).
- **How the scenes were built** (p. 155 [PDF 5], §2.1.2):
  1. Start from a fixed pool of **28 static items**: 7 tokens per shape, each with a unique fill.
  2. Draw **23** of them at random, with each shape appearing **4 to 7 times**.
  3. Give each item an angle drawn from **16 angles**: 0°, 30°, 45°, 60°, 90°, 120°, 135°, 150°, 180°, 210°, 225°, 240°, 270°, 300°, 315°, 330°.
  4. Constraint: each shape gets at least one angle from each of the four quadrants. The remaining angles are random.
- **Three stimulus versions** of 23 scenes each, differing in how shapes and angles are distributed. Each version was played by two groups, and the second group received the scenes in **reverse order** during the communication phase (p. 155 [PDF 5], §2.1.2).
- **Technical error** (footnote 1): in the last test round, **two groups** saw angles from a 36-angle set spaced 10° apart. These were in effect unseen angle values. The authors say participants "did not notice this error and were easily able to name these scenes" (p. 155 [PDF 5], fn. 1). This is the only (accidental, unquantified) evidence of generalisation to new meanings.

### Expansion schedule (p. 156 [PDF 6], §2.1.3)

| Round | Phase | Distinct scenes in play | New scenes added | Games per pair | Sampling constraint |
|---|---|---|---|---|---|
| 0 | Group naming | 8 | 8 (initial) | n/a (each scene named once, then 2 more exposures) | 8 drawn from the group's 23; every shape and every quadrant at least once |
| 1 | Communication | 8 | 0 | 23 | 8 naming-phase scenes repeated to fill 23 games |
| 2 | Communication | 11 | 3 | 23 | familiar ≥1×, new ≥2×, random order |
| 3 | Communication | 14 | 3 | 23 | same principle |
| 4 | Communication | 17* | 3* | 23 | same principle |
| 5 | Communication | 20* | 3* | 23 | same principle |
| 6 | Communication | 23 | 3* | 23 | each scene exactly once, no repetition |
| 7 | Communication | 23 | 0 | 23 | no new scenes, "communicate about the entire meaning space more than once" |
| 8 | Test (individual) | 23 | 0 | n/a | all 23 scenes, random order |

\*The text gives 8 → 11 → 14 explicitly, says this "continued for all following rounds until there were exactly 23 different scenes in round 6", and confirms 23 in rounds 6 and 7 (p. 156 [PDF 6], §2.1.3). The values 17 and 20 for rounds 4–5 follow arithmetically from +3 per round. They are not printed. Fig. 8's x-axis ticks (8, 11, 14, 17, 20, 23) agree (p. 161 [PDF 11], Fig. 8).

- The authors describe the growth as "almost triple the number of scenes" (8 → 23) (p. 154 [PDF 4], §2).
- **Extended version (Study 2)**: **no new items after round 8**. Rounds 9–16 used the same 23 scenes (p. 160 [PDF 10], §3.1.3).
- "Item Current Age" is the number of rounds a participant has been exposed to a scene. Naming-phase scenes start at age 2, and all other scenes at age 1 (p. 156–157 [PDF 6–7], §2.2.1).

---

## 3. Partner rotation, community structure and interaction constraints

### Pairing and community
- Groups were **closed micro-societies of 4**: no newcomers and no replacement (p. 154 [PDF 4], §2; p. 155 [PDF 5], §2.1.1).
- In each communication round the group split into **two pairs**. The pairs sat in different corners of the same room behind a large divider, with one laptop per participant (p. 156 [PDF 6], §2.1.3).
- **Partners changed every round**, "such that each pair in the group interacted at least twice overall" (p. 156 [PDF 6], §2.1.3). A participant "interacted with the other three members of the group at least twice" (p. 154 [PDF 4], §2).
- **Exact pairing schedule: not stated.**
  - *My arithmetic:* a group of 4 has 3 possible pairings into two pairs (AB|CD, AC|BD, AD|BC). Over 7 rounds, each pairing occurs 2 or 3 times.
- **Number of partners so far** ranged 1–3 in small groups and 1–7 in large groups (p. 161 [PDF 11], §3.2). It was 0 during naming (p. 161 [PDF 11], Fig. 8 caption).
- **Large groups (8)**: each participant named only **one** item in the naming phase, and each pair interacted "only half as many times as each pair in the small groups" (p. 160 [PDF 10], §3.1.3). The exact rotation is not stated.
- The naming phase (round 0) was a **whole-group** activity (all four around one computer), so the initial lexicon was common ground for everyone (p. 156 [PDF 6], §2.1.3).

### Medium and constraints
- **Medium**: typed text on laptops. **No talking or gesturing.** Participants were told to use only the "Fantasy Language" and their laptops (p. 155 [PDF 5], §2.1.3).
- **Nonsense syllables: yes.** Participants were told to create novel, "gibberish" labels, and Dutch or any other language was forbidden (p. 156 [PDF 6], §2.1.3).
- **Known words were forbidden** and policed live: experimenters monitored productions, and any label containing a known word had to be changed (p. 155 [PDF 5], §2.1.3).
  - This was "highly successful, with only a few exceptions". The exceptions were implicit and went undetected by both participants and experimenters during the session.
  - Most of them referred to the **idiosyncratic fill pattern**, which "hinder[ed] rather than promot[ed]" compositionality (p. 155 [PDF 5], §2.1.3).
- **Restricted alphabet** (p. 155–156 [PDF 5–6], §2.1.3):
  - lower-case only;
  - 5 vowels: a e i o u;
  - 10 consonants: w t p s f g h k n m;
  - a **hyphen**, but **no space bar**.
  - The consonants were limited to make known Dutch words harder to type. "r" and "l" were excluded so participants could not use acronyms for *rechts/links* (right/left).
- **Numbers 1–8** were available only to the guesser for responding, and were **blocked** in descriptions (p. 156 [PDF 6], §2.1.3).
- **Turn-taking**: within each round's 23 games, partners **alternated** producer and guesser roles (p. 156 [PDF 6], §2.1.3).
  - Who produced the odd (23rd) game: not stated.
  - *My arithmetic:* each participant produced about 11–12 labels per communication round.
- **Feedback**: after each guess, the guesser's screen showed the **target and the chosen scene** with a correct/incorrect mark. The guesser rotated the screen to show the producer, "allowing participants to learn and align" (p. 156 [PDF 6], §2.1.3; p. 155 [PDF 5], Fig. 1C). At the end of each round, pairs saw the points they had earned that round (p. 156 [PDF 6], §2.1.3).
- **No limit on label length**: not stated. In the naming phase they could use "one or more nonsense words" (p. 156 [PDF 6], §2.1.3).
- **Time limits per turn**: not stated.

---

## 4. The communication game

- **Naming phase (round 0)** (p. 156 [PDF 6], §2.1.3):
  - All four participants sit at a single computer.
  - The 8 selected scenes are shown one at a time in random order. Participants take turns (A, B, C, D, A, …) typing a description, so each names **exactly two** scenes.
  - Each new label is shown with its scene to the group for about 5–7 s.
  - After all 8, the scene–label pairs are shown **twice more** in random order "to establish common ground".
- **Framing**: participants were told they were creating a new "Fantasy Language" (p. 155 [PDF 5], §2.1.3). They were told the goal was to be communicative and earn points as a group. Experimenters stressed that it was "not a memory game but a communication game". Participants **could keep the naming-phase labels or replace them** if they had a label they thought their partner would understand better (p. 156 [PDF 6], §2.1.3).
- **One game** (p. 156 [PDF 6], §2.1.3; p. 155 [PDF 5], Fig. 1):
  1. The **producer** sees the target scene and types a description, then presses Enter.
  2. The description appears in large font **without** the scene. The producer rotates the screen on a rotating platform to show only the description.
  3. The **guesser** sees a grid of **8 scenes** (target + 7 distractors), numbered 1–8, and presses the number they choose.
  4. Feedback (target + chosen) is shared with both players.
- **How distractors were selected: not stated.** Whether the 8-scene array is drawn only from scenes already in play: not stated.
- **Scoring**: 1 point per successful game, for the pair. All pairs' points are summed into a **group score**, and the goal was to maximise the group score (p. 156 [PDF 6], §2.1.3).
- **Incentives**: groups were told they were competing against other groups, and the highest-scoring group won €20 each (p. 156 [PDF 6], §2.1.3; p. 155 [PDF 5], §2.1.1). This is cooperative within the group and competitive between groups.
- **Test (round 8)**: each participant **individually** sees all 23 scenes in random order and types a Fantasy Language description. There is no partner and no feedback; whether any feedback was given here is not stated (p. 156 [PDF 6], §2.1.3).

---

## 5. Measures (how each was computed)

The four measures are communicative success, convergence, stability and compositional structure. The authors call structure the main target (p. 156 [PDF 6], §2.2).

**Normalised Levenshtein distance (nLD)** is used throughout. It is the minimum number of single-character insertions, substitutions and deletions needed to turn one string into the other, divided by the length of the longer string. Similarity is 1 − nLD (p. 157 [PDF 7], §2.2.2).

### 5.1 Communicative success
- Accuracy (1/0) per game during the communication phase, rounds 1–7 (p. 156 [PDF 6], §2.2.1; p. 157 [PDF 7], Fig. 2).
- Model: logit mixed model with fixed effects Round Number and Item Current Age, both centred (p. 156 [PDF 6], §2.2.1).
  - Round Number is meant to capture overall proficiency and shared history.
  - Item Current Age is meant to capture familiarity with a specific scene (p. 157 [PDF 7], §2.2.1).
- Chance level: not stated in the paper. *My arithmetic:* 1/8 = 0.125 with 8 choices.

### 5.2 Convergence (shared lexicon)
- For each scene in round n: the mean nLD between all labels that **different participants** produced for that scene in that round, converted to similarity as 1 − nLD (p. 157 [PDF 7], §2.2.2).
- The figure covers rounds 1 to 8, with 8 being the test (p. 157 [PDF 7], Fig. 3).
- Model: linear mixed model, Round Number + Item Current Age, both centred (p. 157 [PDF 7], §2.2.2).

### 5.3 Stability (labelled "Learnability" in Kirby et al. 2008/2015)
- For each scene: the mean nLD between **all labels for that scene in round n and all labels for it in round n+1**, as 1 − nLD (p. 157 [PDF 7], §2.2.3).
- The authors explicitly reinterpret this measure. Here the same people produce the labels in consecutive rounds, and participants were not asked to memorise labels. So it measures **language stability, not transmission fidelity** (p. 157 [PDF 7], §2.2.3).
- Round index 1 = round 1 vs naming round; round index 8 = test vs round 7 (p. 158 [PDF 8], Fig. 4 caption).
- Model: linear mixed model, Round Number + Item Current Age, both centred (p. 157 [PDF 7], §2.2.3).
- Extra descriptive analysis: stability split by **items' entrance round** (2–6) (p. 158 [PDF 8], Fig. 5).

### 5.4 Compositional structure / systematicity (p. 158 [PDF 8], §2.2.4)
- **Meaning distance** between two scenes:
  - shape term: 1 if the shapes differ, 0 if the same;
  - angle term: |angle difference| / 180, which lies in [0, 1];
  - the two terms are **added**, giving a range of 0 to 2.
  - The 180° maximum angle difference was weighted equal to a shape difference. Shape was treated as "perceptually favorable" because it is categorical.
  - Circular wrap-around (e.g. 350° vs 10°) is not explicitly stated; dividing by 180 implies the smaller arc.
- The paper says meaning distances range from **0.18** (same shape, angles 10° apart) to **2**.
  - *My observation:* 10/180 = 0.056, not 0.18, and the main 16-angle set has a minimum step of 15° (15/180 ≈ 0.083). The stated minimum does not follow from the stated formula. It may be a typo, or there may be an unstated scaling.
- **String distance**: nLD between all pairs of labels that **participant p produced in round n**, excluding pairs of labels for the **same scene** (p. 158 [PDF 8], §2.2.4).
- **Structure score**: the **Pearson r** between the two sets of pairwise distances, computed **per participant per round** (p. 158 [PDF 8], §2.2.4).
- **No Mantel z-scores**: iterated-learning work usually reports Mantel-test z-scores, but z grows with the number of observations, and the meaning space expands here. So the authors used **raw correlations**. They state that using z-scores does not change the significance or direction of any effect (p. 158 [PDF 8], §2.2.4).
- How round 0 was scored per participant is not stated. Each person named only 2 scenes in round 0, which would give a single meaning pair, yet Fig. 6 plots round 0 (p. 159 [PDF 9], Fig. 6).
- **Caveat the authors state**: this measure (like Kirby et al. 2015's) **cannot distinguish compositionality from structured ambiguity**, such as systematic homonymy. It shows only how much structure there is (p. 158 [PDF 8], §2.2.4).
- **Supplementary segmentation**: they used Stadler's (in preparation) **mutual-predictability segmentation algorithm** (pp. 158–159 [PDF 8–9], §2.2.4).
  - For one semantic dimension, in one participant's final-test language, it searches for non-overlapping substrings that co-occur with each meaning value.
  - It picks the substring with the highest mutual predictability for each value, and merges values that are predicted by the same string.
  - Reported as MP scores with p-values.
- **Model** (p. 158 [PDF 8], §2.2.4):
  - Linear mixed model with linear and quadratic centred Round Number (following Beckner et al. 2017).
  - Random intercepts for producers nested in groups. There is no scene random effect, because the score is computed over all scenes in a round.
  - By-producer random slopes for round.
  - Rounds 0–8.

### 5.5 Learnability / generalisation to new items
- There was **no planned test of generalisation to held-out items.** The test phase (round 8) used all 23 scenes, every one of which had already been seen in rounds 6–7 (p. 156 [PDF 6], §2.1.3).
- Proxies for productive generalisation:
  1. **Entrance-round stability**: scenes introduced later are less changed in the next round (p. 157–158 [PDF 7–8], §2.2.3; Fig. 5).
  2. The accidental **novel 10° angles** in the final test for two groups, named "easily", with no statistics (p. 155 [PDF 5], fn. 1).
- There was no iterated-learning style learnability test (learning a language from exposure and reproducing it) (p. 157 [PDF 7], §2.2.3).

### 5.6 Study 2 predictors (p. 161 [PDF 11], §3.2)
- **Number of Scenes** participants had been exposed to so far: 8–23 before centring.
- **Number of Partners** they had interacted with so far: 1–3 (small groups) or 1–7 (large groups).
- **Round Number**: 0–16, with linear and quadratic terms.
- Random intercepts, plus random slopes for round, for participants nested in groups.
- Method:
  - two separate models, each adding one predictor to the round-only model;
  - a full model with both predictors;
  - likelihood-ratio tests between the models.
- Maximum VIF < 6, which the authors judge "acceptable" (p. 161 [PDF 11], §3.2).

---

## 6. Results

### Study 1

| Measure | Round effect | Other effects | Descriptive values | Ref |
|---|---|---|---|---|
| Accuracy | β = 0.20, SE = 0.06, z = 3.1, p < 0.01 (Table 1: 0.202047, SE 0.0651, z 3.1, p = 0.001) | Item Current Age n.s. (β ≈ −0.0004, p = 0.985); intercept −0.27, p = 0.207 | ≈ 0.3 (round 1) to ≈ 0.6 (round 7) on the model line; group lines end between ≈ 0.3 and ≈ 0.9 (≈ from Fig. 2) | p. 157 [PDF 7], §2.2.1, Table 1, Fig. 2 |
| Convergence | β = 0.02, SE = 0.01, t = 2, **p = 0.067 (marginal)** (Table 2: 0.02655, SE 0.01266, t 2.096) | Item Current Age n.s. (p = 0.806); intercept 0.39 | Never fully aligned: final-round similarity **≈ 0.5**, "about half of their characters" shared (text). Model line ≈ 0.3 → ≈ 0.48 (≈ from Fig. 3); some groups stay ≈ 0.2–0.35 | p. 157 [PDF 7], §2.2.2, Table 2, Fig. 3 |
| Stability | β = 0.028, SE = 0.01, t = 2.19, **p = 0.06 (marginal)** (Table 3: 0.02811, SE 0.01279, t 2.1967, p = 0.0609) | Item Current Age n.s. (p = 0.735); intercept 0.43 | Model line ≈ 0.33 → ≈ 0.53 (≈ from Fig. 4). **By entrance round**: scenes entering in rounds 2/3/4/5/6 had stability **0.35 / 0.38 / 0.41 / 0.47 / 0.49** | pp. 157–158 [PDF 7–8], §2.2.3, Table 3, Figs. 4–5 |
| Structure (raw r) | Text: β = 1.19, SE = 0.1, t = 4.4, p < 0.01. **Table 4: 1.19169, SE 0.2166, t 5.501, p = 0.002** | Quadratic n.s. (−0.206, p = 0.341), so the increase is linear; intercept 0.44 | Some groups reach **r ≈ 0.6**; model line ≈ 0.25 (round 0) → ≈ 0.55 (round 8) (≈ from Fig. 6); one group starts ≈ −0.25 at round 0 | pp. 158–159 [PDF 8–9], §2.2.4, Table 4, Fig. 6 |

- **Text/table mismatches** (mine): for structure, the text says SE = 0.1, t = 4.4, while Table 4 gives SE = 0.2166, t = 5.501. For convergence, the text says t = 2 and the table t = 2.096. Cite the table values if precision matters.
- **Stability by entrance round** (p. 157–158 [PDF 7–8], §2.2.3): the round at which each value was measured is not stated explicitly. Fig. 5 suggests each value is the item's first n → n+1 comparison. The authors interpret it this way: later scenes changed less "presumably because… participants have developed structured languages that provided a predictable and consistent way of describing new meanings".
- **Qualitative example: Group 6, one participant's final-test language** (pp. 159–160 [PDF 9–10], §2.2.4; Fig. 7):
  - **Shape prefixes**: hakima (shape 1), nena/nenu (shape 2), ges (shape 3), wush (shape 4).
    - "wush" was associated with all and only the shape-4 scenes: MP = 1, p < 0.01.
    - For shape 2 the algorithm recovered only "nen", because the final letter varied (fn. 2).
  - **Motion as two orthogonal affix slots**:
    - vertical: hi (up) / na (down);
    - horizontal: mwahp (right) / hinn (left).
    - Example: "na-mwahp" for down-right (300°, 315°, 330°), MP = 1, p < 0.01.
    - Some direction affixes had MP = 1 but were not significant, e.g. down (270°), because few scenes carried them (fn. 2).
  - Example label: "hakima-hi-mwahp" = shape 1 moving at 60° (Fig. 7 caption).
- **Where the shape markers came from** (p. 159 [PDF 9], §2.2.4):
  - Some shape prefixes (nenu, hakima) began as **naming-phase labels for one specific scene**. They spread through the group and were generalised to all scenes with that shape.
  - "Similar trajectories were observed in all groups." The authors liken this to grammaticalisation and semantic extension.
  - Some motion affixes likewise came from a label given to a specific scene with a similar direction.
- **Variation across groups** (p. 159 [PDF 9], §2.2.4):
  - Not all groups split motion into horizontal and vertical.
  - Group 1 used **seven prototypical directions**, each marked by a single-character suffix.
  - Group 4 used **different affix orders and doubling** to distinguish directions.
- **Summary as the authors give it**: groups became more accurate, and their languages more stable, shared and structured. Compositional structure emerged without generational turnover (p. 160 [PDF 10], §2.2.5).
  - Note: stability and convergence were only marginal statistically (p. 157 [PDF 7], §§2.2.2–2.2.3). The summary's "increasingly stable, shared" glosses over that.

### Study 2 (meta-analysis, 24 groups)

**Structure over rounds** (p. 161 [PDF 11], §3.2):

| Window | Linear β | SE | t | p | Quadratic term |
|---|---|---|---|---|---|
| Rounds 1–8 | 4.65 | 0.3 | 15.4 | < 0.001 | β = −0.74, SE = 0.2, t = −3.6, p < 0.005 |
| Rounds 9–16 | 0.77 | 0.2 | 3.7 | < 0.005 | not stated |
| All 16 rounds | 5.6 | 0.4 | 13.6 | < 0.001 | β = −2.4, SE = 0.2, t = −11.1, p < 0.001 |

- So structure **levels off**. Most of the increase happened in the first eight rounds, while the meaning space was still expanding and partner counts were still rising (p. 161 [PDF 11], §3.2).

**Separate models**, each predictor added alone to the round model (p. 162 [PDF 12], §3.2):

| Predictor | β | SE | t | p |
|---|---|---|---|---|
| Number of Partners | 0.04 | 0.005 | 7.05 | < 0.001 |
| Number of Scenes | 0.007 | 0.002 | 2.9 | < 0.01 (smaller effect) |

**Model comparisons** (p. 162 [PDF 12], §3.2):
- Full vs scenes-only: **ΔAIC = 26, p < 0.0001**, so the full model is favoured.
- Full vs partners-only: **ΔAIC = 2, p = 0.96**, so the two are similar.
- In other words, **Scenes adds no unique contribution** once Partners is in the model.

**Full model, Table 5** (p. 161 [PDF 11], Table 5):

| Term | Estimate | SE | t | p |
|---|---|---|---|---|
| Intercept | 0.535 | 0.018 | 28.9 | < 0.001 |
| No. of Scenes | 0.0001 | 0.002 | 0.04 | 0.96 |
| **No. of Partners** | **0.0407** | **0.006** | **6.37** | **< 0.001** |
| Round, linear | 3.10 | 0.642 | 4.83 | < 0.001 |
| Round, quadratic | −0.887 | 0.447 | −1.98 | 0.048 |

**Fig. 8** (p. 161 [PDF 11]):
- Structure plotted against the number of items gives a **flat** model line at ≈ 0.56.
- Structure plotted against the number of partners rises from ≈ 0.36 (0 partners) to ≈ 0.61 (7 partners) (≈ from Fig. 8).
- Large-group (8-person) curves extend to 7 partners and end around r ≈ 0.5–0.72 (≈ from Fig. 8).

**Conclusion the authors draw**: interacting with multiple people was "the main driver for the emergence of compositionality in our design" (p. 162 [PDF 12], §3.2).

---

## 7. What the experiment supports, and doesn't, about expanding meaning spaces without generational transmission

### Supports
- **Structure can rise in a closed group within one "generation"**, under the bundle of rotating partners + expanding meaning space + restricted typed nonsense medium + cooperative group scoring (p. 159 [PDF 9], §2.2.4; p. 162 [PDF 12], §4; p. 162 [PDF 12], §5). The 24-group meta-analysis replicates this (p. 161 [PDF 11], §3.2).
- **New meanings get folded into existing structure**: labels for later-entering scenes changed less, consistent with productive coining (p. 157–158 [PDF 7–8], §2.2.3; p. 162 [PDF 12], §4).
- **Path to structure**: idiosyncratic labels for single scenes get reanalysed into class markers (p. 159 [PDF 9], §2.2.4). This is a concrete pathway we can look for in transcripts.

### Does not support, or leaves open
- **No causal test of the expanding meaning space.** Every group got the same 8→23 schedule, and there was no fixed-meaning-space condition. Number of Scenes is almost fully determined by round (8 at rounds 0–1, +3 per round to 23 at round 6, then constant). So its effect is hard to separate from the linear and quadratic round terms. *(My point; the authors acknowledge the predictors are "closely related", VIF < 6, p. 161 [PDF 11], §3.2.)*
- **The null for scenes may reflect a weak manipulation.** The authors concede that "a more extreme manipulation of the expanding meaning space would yield a stronger compressibility pressure", and suggest testing each pressure on its own (p. 162–163 [PDF 12–13], §4).
- **No single-dyad control** in this paper. The contrast with the holistic languages of Kirby et al. 2015 is **across studies**, with different stimuli and a different structure metric (raw r vs Mantel z) (p. 152 [PDF 2], §1; p. 158 [PDF 8], §2.2.4). *(My point.)*
- **The partners effect is confounded too** *(my point)*:
  - Number of Partners is cumulative and grows with round.
  - Its range beyond 3 comes only from the 8-person groups, which also differ in group size, naming-phase load (1 item each) and repeat contacts per pair (half as many) (p. 160 [PDF 10], §3.1.3).
  - So "partners" here partly stands in for group size and community structure.
- **No generational transmission and no speaker replacement.** The design is the closed-group arm only. It cannot say whether transmission would add structure on top of these pressures. Kirby et al.'s claim that transmission is *sufficient* is not challenged; only the claim that it is *necessary* is (p. 152–153 [PDF 2–3], §1; p. 162 [PDF 12], §4).
- **Generalisation is untested** (§5.5 above).
- **"Compositionality" vs "structure"**: the main metric cannot separate compositional structure from systematic homonymy (p. 158 [PDF 8], §2.2.4). The compositional claims rest on the segmentation algorithm, run on the final test, and on illustrative examples, chiefly one participant in one group (pp. 158–160 [PDF 8–10], §2.2.4, Fig. 7).

### The authors' argument
- **The frame**: Kirby et al. (2015) map expressivity onto horizontal communication and compressibility onto vertical transmission. Raviv et al. agree that both pressures are necessary, but argue that **both are already present in real-world communication** (p. 152 [PDF 2], §1).
- **Two kinds of compressibility pressure.** In transmission it comes from biases and limits on learning a given input. In communication it comes from the need to converge on a shared, expressive, productive language with others, under limited memory. "It is simply too hard to memorize many unique and unrelated labels in a relatively short time" (p. 153 [PDF 3], §1).
- **Community size and input variability** (p. 153 [PDF 3], §1):
  - Each partner introduces their own variants, which loads memory.
  - Holistic labels must be **negotiated separately with each partner**.
  - So converging with many people favours transparent, predictable, systematic structure that can be shared without label-by-label negotiation.
  - The authors cite infant and adult learning studies showing that speaker variability aids categorisation, generalisation and pattern detection, and work suggesting communication eliminates unpredictable variation (Fehér et al. 2016).
  - They cite sociolinguistic models (Nettle 2012; Wray & Grace 2007) and agent models (De Beule & Bergen 2006; Gong et al. 2004, populations of 5).
  - Kirby et al. 2015 had only one partner, so input variability was low and convergence on a holistic lexicon was easy.
- **Expanding meaning space as a bottleneck analogue** (p. 153–154 [PDF 3–4], §1):
  - Kirby et al. 2015 used a small, fixed meaning space, so memorising every label was feasible given time.
  - An expanding space creates a pressure similar to the iterated-learning "learning bottleneck" (Kirby et al. 2008 trained on half the items and tested on all).
  - With holistic labels, each new item must be negotiated independently, and memory eventually saturates.
  - Repeated elements in a structured space let compositional systems express new meanings that are "immediately understood".
  - Supporting citation: Nölle et al. 2018 (gestures became more systematic when new meanings were introduced).
- **Communicative pressure**: comes through the game's discrimination task (8-alternative choice) and group scoring (p. 156 [PDF 6], §2.1.3). The authors treat expressivity as coming from communication (p. 152 [PDF 2], §1).
- **Predictions and wider claims** (p. 163 [PDF 13], §4):
  - Larger communities and more partners mean more input variability and therefore more structure. They tie this to typology (Lupyan & Dale 2010), Wray & Grace 2007, Dunbar 1993, and models (Dale & Lupyan 2012; Reali & Griffiths 2009).
  - At the time of writing, there was "no published experimental work on differences in linguistic structure between groups of different sizes".
  - The authors are studying population size and network configuration.
- **Emerging sign languages and creoles** (p. 162 [PDF 12], §4):
  - First-generation systems (Nicaraguan Sign Language cohort 1, homesign, pidgins) already show **sentence-level** compositionality.
  - What generations change is its regularity (e.g. word order) and finer word-level morphology.
  - In this paradigm, sentence-level and word-level compositionality cannot be told apart.

---

## 8. Limitations

### Stated by the authors
- **Adults, not children.** They argue this is a weak limitation (p. 162 [PDF 12], §4), because:
  - adults drive innovation and change;
  - the same principles (memory limits, the need to communicate) apply to children, whose working memory is even smaller;
  - Raviv & Arnon (2018) found no qualitatively different structural biases in children.
- **The metric cannot distinguish compositionality from structured ambiguity** (p. 158 [PDF 8], §2.2.4).
- **Mantel z-scores are inflated by a growing N**, hence raw r (p. 158 [PDF 8], §2.2.4).
- **Participants were never fully aligned**: final similarity ≈ 0.5 (p. 157 [PDF 7], §2.2.2). Convergence and stability effects were marginal (p. 157 [PDF 7], §§2.2.2–2.2.3).
- **Some known words leaked**, undetected during the session. Most referred to fill pattern (p. 155 [PDF 5], §2.1.3).
- **Technical error**: angles from the 10°-step set in the final test for two groups (p. 155 [PDF 5], fn. 1).
- **Segmentation power**: some affixes had MP = 1 but were not significant because few scenes carried them (p. 159 [PDF 9], fn. 2).
- **The meaning-space manipulation may have been too mild.** Future work should test the pressures one at a time, or model them computationally to find a lower bound for each (pp. 162–163 [PDF 12–13], §4).
- **The design maximised pressures rather than separating them** (p. 154 [PDF 4], §1; p. 160 [PDF 10], §2.2.5).
- **Pilot**: only 3 groups, with clear structure in perhaps only 2 (p. 154 [PDF 4], §1).

### My own
- **Small N at the unit of analysis.** Six groups in Study 1, and the claims rest on group-level random effects. Some group trajectories in Figs. 3–4 are flat or low (p. 157 [PDF 7], Figs. 3–4).
- **No controls within the paper** for one partner, a fixed meaning space, or transmission. The headline contrast relies on comparison with Kirby et al. 2015's different stimuli and metric.
- **Collinearity.** Round, Scenes and Partners all increase together, and the 8-person groups differ on several dimensions at once (§7 above).
- **Text/table inconsistencies** (Table 4 vs text; convergence t) and an unexplained minimum meaning distance of 0.18. These are minor, but worth noting if we reuse the numbers.
- **Unstated details**: the partner schedule, distractor selection, how round-0 structure was computed, and how repeated labels for the same scene enter the structure correlation.
- **Shape-favouring weights.** The meaning distance weights a shape change equal to a 180° angle change. This is an analyst's choice that could favour shape-coding languages.
- **Possible Dutch cues in the medium.** The alphabet excludes r/l, but participants could still use other Dutch cues; "hi" for *up*, for example, may be loosely evocative. The authors report no analysis of leakage beyond their monitoring (p. 155 [PDF 5], §2.1.3).
- **Questionnaire not reported**, so there is no data on whether participants noticed structure deliberately (p. 156 [PDF 6], §2.1.3).
- **Short timescale.** About 2 hours, 7 communication rounds. Holistic memorisation was presumably still feasible for 23 items given enough time. This is the authors' own argument about Kirby 2015, turned back on this design (p. 154 [PDF 4], §1).

---

## 9. Mechanisms we could borrow for the LLM experiment

Our setting: a fixed Claude model, inference only, bounded-text inheritance between generations, speaker replacement, and a meaning space that expands by generation. Raviv et al. is a **closed-group, no-replacement** study, so it is closest to our "no-transmission" control arm, not to our main condition.

1. **Additive expansion schedule with a constant trial budget.**
   - Start with 8 items. Add 3 per round until all 23 are in play. Keep **23 games per round** constant. Show familiar items at least once and new items at least twice. Then hold a full-space round (p. 156 [PDF 6], §2.1.3).
   - For us: expand by *generation* rather than by round, but keep the per-generation trial count fixed, so that "more meanings" is not confounded with "more data".
   - *Caveats:*
     - Raviv found no unique effect of expansion (p. 161–162 [PDF 11–12], §3.2), and expansion was never manipulated against a fixed-space control. We should add a **fixed-space control arm** (all 23 from the start) if expansion is the variable of interest.
     - The human rationale for expansion is **memory saturation**. A Claude agent with the full history in context does not have that limit. In our design, the analogous pressure only exists if **bounded-text inheritance** truncates the lexicon. So the bottleneck and the expansion interact, and both should be varied.

2. **Semi-structured meaning space with an idiosyncratic "holistic escape" feature.**
   - Two repeating dimensions, one categorical (shape) and one continuous (angle), plus a unique non-repeating feature (fill) per item. Holistic labelling stays possible, so structure is a choice rather than forced (p. 155 [PDF 5], §2.1.2).
   - The continuous dimension lets us see *how* agents categorise (e.g. 2 orthogonal axes vs 7 prototypes; p. 159 [PDF 9], §2.2.4).
   - *Caveat:* humans saw pictures. If we give Claude text descriptions ("shape 3 moving at 60°"), the feature decomposition arrives already done and labelled. That pushes trivially toward structure, and the model's own word for "60°" leaks in. Use images, or opaque but consistent feature tokens, and test whether the structure measure depends on the stimulus encoding.

3. **Constrained artificial medium, enforced automatically.**
   - Lower-case only; 5 vowels + 10 consonants (w t p s f g h k n m); hyphen allowed; no spaces; digits blocked. r/l were excluded to block left/right acronyms. Known words were forbidden and replaced on detection (pp. 155–156 [PDF 5–6], §2.1.3).
   - For us: a validator that rejects out-of-alphabet strings and dictionary or near-dictionary substrings in the agents' L1s (EN/ZH/PT, per our earlier runs), and that asks for a resample.
   - *Caveats:*
     - LLMs are much better than humans at covert encoding: transliteration, initialisms, mnemonic syllables, consonant-skeleton spelling. Human monitors already missed implicit leaks (p. 155 [PDF 5], §2.1.3). Expect more, and audit post hoc.
     - Excluding letters only blocks the obvious acronyms.

4. **Group naming phase as a shared seed.**
   - Round 0: each member names 2 of the 8 initial items, the whole group sees all labels, and the scene–label pairs are shown 2 more times (p. 156 [PDF 6], §2.1.3).
   - The finding that shape prefixes grew out of single naming-phase labels (p. 159 [PDF 9], §2.2.4) suggests logging the *origin* of each emerging morpheme.
   - *Caveat:* an LLM seeded with a few labels may copy them verbatim more rigidly than humans do. Track how much early labels get reanalysed vs frozen.

5. **Rotating dyads (the strongest effect in the paper).**
   - New partner every round, each pair at least twice, cumulative "partners so far" as a predictor (p. 156 [PDF 6], §2.1.3; p. 161 [PDF 11], §3.2).
   - For us: rotation within a generation, alongside speaker replacement across generations.
   - *Caveats:*
     - The mechanism the authors propose is **input variability from different people** (p. 153 [PDF 3], §1). Identical Claude instances with identical prompts produce little inter-speaker variability. It comes only from sampling and from different conversation histories. "More partners" may therefore apply much less pressure for LLM agents.
     - Possible fixes: give agents distinct persona or noise conditions, or per-agent private histories. Either changes the construct, so treat the human analogy cautiously.
     - Rotation is **not** speaker replacement. Raviv's partners keep their own memories. Our replacements inherit only bounded text.

6. **Shared feedback and group-level scoring.**
   - Both players see target + chosen after each game; per-round points; a cooperative group score with between-group competition (p. 156 [PDF 6], §2.1.3).
   - Framing: "not a memory game but a communication game"; agents may change labels (p. 156 [PDF 6], §2.1.3).
   - *Caveat:* LLMs have no intrinsic incentive, so the prompt does the work of the €20 prize. Framing effects on Claude may be large. Keep the instructions fixed across arms. Note that judge or guesser literalism was already a confound in our earlier runs (per project memory).

7. **Measures to replicate exactly**, so results are comparable to Raviv and Kirby (pp. 157–158 [PDF 7–8], §§2.2.2–2.2.4):
   - **Convergence**: mean 1 − nLD between different agents' labels for the same item in the same round.
   - **Stability**: mean 1 − nLD between all labels for an item in round n and in round n+1. Across a speaker replacement this becomes transmission fidelity, i.e. Kirby's "learnability", so report within-generation and across-generation values separately.
   - **Structure**: Pearson r between pairwise nLD and pairwise meaning distance, per producer per round, excluding same-item pairs. Report raw r (Raviv) **and** Mantel z or a permutation p (Kirby), because N grows.
   - **Model**: linear + quadratic round terms, plus Item Current Age.
   - **Entrance-round stability** (Fig. 5): a cheap diagnostic of whether new meanings are coined productively.
   - **Segmentation / mutual predictability per dimension**, to tell compositionality apart from systematic homonymy.
   - *Caveats:*
     - Our meaning-distance weighting (shape = 1 vs max angle = 1) should be stated and checked for sensitivity.
     - nLD penalises long, hyphenated labels differently. LLM labels may be longer than human ones.

8. **Add what Raviv lacked: a held-out generalisation test.**
   - Their only novel-item evidence was accidental: 10° angles in a test round, no statistics (p. 155 [PDF 5], fn. 1).
   - For us: reserve unseen combinations (shape × direction) and unseen angle values for an individual test at the end of each generation. Score guesser accuracy on them, and the structure of the new labels.
   - This is also the cleanest way to show what inheritance delivers beyond "structure".

9. **Interpretive caveats when comparing to humans (overall).**
   - **Memory**: human compressibility comes from memory limits over about 2 hours (p. 153 [PDF 3], §1). Claude's comes only from context limits and our bounded inheritance.
   - **Prior**: Claude has a strong prior toward natural-language morphology and toward compositional naming. Structure may appear from the first round, as with the Theisen et al. drawings the authors criticise (p. 153 [PDF 3], §1). So measure the **change** over rounds and generations, not the level.
   - **Model identity**: one fixed model means no individual differences in "biases". Raviv's group-to-group variation (e.g. Group 1 vs Group 6) came from different humans.
   - **Scale**: Study 1 had 7 communication rounds × 23 games × 2 pairs = **322 games per group** (my arithmetic). That is a useful order of magnitude for budgeting calls per run.
