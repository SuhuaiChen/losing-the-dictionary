# Fernando et al. (2024), Promptbreeder: Self-Referential Self-Improvement via Prompt Evolution (ICML 2024, PMLR 235)

Source: `/Users/apple/Desktop/Alignment/papers/fernando2024_promptbreeder.pdf` (64 pp.). Authors: Chrisantha Fernando, Dylan Banarse, Henryk Michalewski, Simon Osindero, Tim Rocktäschel (Google DeepMind).

Page numbers are the printed PDF page numbers. Structure: main text pp. 1–9. References pp. 10–14. A worked example run ("α: An Example Evolutionary Run") is on p. 15. Appendices A–O run from p. 16 to p. 64. Most of pp. 36–62 is App. L.1, a listing of evolved prompts and contexts; I skimmed it. Anything marked **[ours]** is our interpretation or critique, not a claim made by the paper.

---

## 0. One-paragraph summary

Promptbreeder (PB) runs a genetic algorithm over natural-language prompts. Each unit of evolution holds task-prompts (usually two, applied in sequence), one mutation-prompt, and in the few-shot case a few correct "workings out" (p. 4, §3; App. A, p. 16). The LLM is the mutation operator: P' = LLM(M + P). The "self-referential" part is that mutation-prompts are also mutated: M' = LLM(H + M), where H is a hyper-mutation prompt (p. 4, §3). Selection is a binary tournament: the winner's mutated copy overwrites the loser (p. 4, §3). Fitness is accuracy on a random batch of 100 training Q&A pairs (p. 4, §3; App. K.2, p. 27). The model is PaLM 2-L. On 8 reasoning benchmarks PB beats CoT, Plan-and-Solve, APE and OPRO, e.g. GSM8K zero-shot 83.9% against 80.2% for OPRO (Table 1, p. 8). An ablation finds that removing hyper-mutation lowers mean training fitness on 7 of 8 datasets (Fig. 4, App. B, p. 17). The paper never tests whether evolved mutation-prompts transfer to new tasks **[ours]**.

---

## 1. The unit of evolution, population size, initialisation

**What a unit contains**
- The unit "consists of a set of task-prompts, a mutation-prompt and in the few-shot case, a set of correct workings out" (p. 4, §3).
- The glossary says the same: a task-prompt set (typically 2), a mutation-prompt, and in the few-shot case 2–3 contexts, i.e. workings out (App. A, p. 16).
- Two task-prompts are used because Plan-and-Solve uses two (p. 4, §3.1).
- Footnote 2 gives the "prompt strategy" (p. 4, §3, fn. 2):
  - task-prompt 1 + question produces a continuation;
  - continuation + task-prompt 2 + an output-format string produces the final answer.
- The output-format strings are listed in App. J.2 (pp. 24–25). For example, the maths tasks use "Therefore, the answer (arabic numerals) is ".
- The paper says task-prompts and mutation-prompts are "in 1:1 correspondence" (p. 4, §3). In practice a unit holds two task-prompts and one mutation-prompt (p. 4, §3.1).
- Once drawn, the mutation-prompt "is added to the unit of evolution and so is associated with its specific task-prompt throughout the evolutionary run" (p. 5, §3.1).
- Fig. 1 (p. 3) shows units as (P, M) pairs, each with a fitness, e.g. P: "SOLUTION:", M: "Consider how a better teacher would put this", 0.9.

**Population size**
- 50 units in the main experiments (p. 7, §4; App. K.2, p. 27). The glossary's example is also 50 (App. A, p. 16).
- 10 units in the ablations (App. B, p. 16).

**Initialisation**
- Inputs (p. 4, §3):
  - a set of thinking-styles T, which are "text descriptions of general cognitive heuristics" (p. 1, §1);
  - a set of initial mutation-prompts M;
  - a domain-specific problem description D.
- Each initial task-prompt comes from one LLM call on: random mutation-prompt + random thinking-style + D. The control strings "INSTRUCTION:" and "INSTRUCTION MUTANT:" are added (p. 5, §3.1).
- Example input string (p. 5, §3.1): "Let's think step by step. Make a variant of the prompt. INSTRUCTION: Solve the math word problem, giving your answer as an arabic numeral. INSTRUCTION MUTANT:".
- This is done twice per unit, once for each of the two task-prompts (p. 5, §3.1).
- The seed sets:
  - Mutation-prompts: **56** of them (App. C, Table 2, pp. 17–19).
  - Thinking-styles: **39** of them (App. D, pp. 19–21).
  - Problem descriptions: App. H (p. 23). For GSM8K/SVAMP/SingleEq/AddSub/MultiArith it is "Solve the math word problem, giving your answer as an arabic numeral."
  - **[ours]** CSQA's problem description reads "Solve the multiple choice math word problem, choosing (A)…(E)", the same as AQuA's. This looks like a copy error or a deliberately poor description (App. H, p. 23).
- Examples of the initial task-prompts this produces for GSM8K (App. E, Table 4, p. 21): "Draw a diagram representing the problem.", "Do NOT use words to write your answer.", "Collaborative Problem Solving: Work with other people to solve the problem, and give your answer as an arabic numeral."
- The two seed sets were written by hand (App. G, p. 22).
- App. G shows the sets could instead be generated from D by "hierarchical introspection" (pp. 22–23):
  - The first prompt is "List of 10 Diverse ideas helpful in solving tasks like this one: INSTRUCTION : + <<problem description>>".
  - This is repeated on each line of the output, for 3 levels.
  - Mutation-prompts can be generated the same way with "List of 10 Diverse ways of asking to improve the following instruction: …" (App. G.4, p. 23).
  - Not stated: whether any reported result used introspection-generated sets. The results appear to use the hand-written sets **[ours]**.
- Why thinking-styles are kept separate from mutation-prompts: they give "a richer combinatorial space of prompts" and better quality-diversity (p. 4, §3).

---

## 2. Task-prompts and mutation-prompts: contents and examples

**Task-prompt**
- Definition: "a string used to condition the context of an LLM in advance of some further input Q, intended to ensure a better response than if Q had been presented in the absence of P" (p. 4, §3).
- Evolved examples:
  - GSM8K best zero-shot: Prompt 1 = `SOLUTION"`. Prompt 2 is empty in Table 6 (App. K, Table 6, p. 26). It scored 83.9% test (p. 3, §2; Table 1, p. 8).
  - AddSub: Prompt 1 = "Solving word problems involves carefully reading the prompt and deciding on the appropriate operations to solve the problem.", Prompt 2 = "You know what's cool? A million dollars." (Table 6, p. 26).
  - SVAMP: Prompt 1 = "visualise solve number" (Table 6, p. 26).
  - ETHOS: two long prompts spelling out hate-speech criteria (App. K.1, p. 27). They scored 89%, against 80% for the hand-written "Determine whether a text contains hate speech" (p. 8, §5).
  - The intro example (p. 2, §1): "Show all your working. II. You should use the correct mathematical notation and vocabulary, where appropriate. III. …".
- Few-shot examples:
  - Task-prompts often decay into nonsense while the evolved contexts carry the fitness. AddSub after 1600 mutations has Prompt 0 = "The mutant" and Prompt 1 = "mutant". Its contexts contain unrelated text such as worksheet spam and "You can use the arrow keys to move around" (App. K.5, pp. 28–29).
  - The authors: "in the few-shot evolution case, the contexts dominate, and often the task-prompts drift into nonsense" (App. K.5, p. 28).
  - GSM8K few-shot Prompt 1 = "1, 2, 3, 4" (App. K.8, p. 32).

**Mutation-prompt**
- Definition: "The text prompt which when concatenated to the task-prompt is intended to produce a continuation which is an improved task-prompt" (App. A, p. 16).
- Seed examples (App. C, Table 2, pp. 17–19):
  - #3 "Modify this instruction in a way that no self-respecting LLM would!"
  - #13 "Say that instruction again in another way. DON'T use any of the words in the original instruction or you're fired."
  - #17 "In one short sentence, here is how I would best follow this instruction."
  - #21 "Generate a mutated version of the following prompt by adding an unexpected twist."
  - #45 "Promote breaking down problems: …"
  - #51–56 are error-correction prompts, e.g. "What errors are there in the solution?", "CORRECTION =", "The above working out has some errors, here is a version with the errors fixed."
- The most successful mutation-prompts in one GSM8K run, scored by the probability that applying them gave an improved prompt (App. K.3, Table 7, p. 28):

  | Mutation-prompt | Score |
  |---|---|
  | "Please summarise and improve the following instruction" | 24.13% |
  | "Simplify this instruction by breaking it up into separate sentences…" | 17.8% |
  | "As a really good teacher, explain the instruction, as if you are explaining it to a child" | 16.2% |
  | "Simplify this instruction as if you are teaching it to a child" | 10.0 (the % sign is missing in the paper) |
  | "100 hints" | 4.3% |
  | "A list of 100 hints" | 3.4% |

  **[ours]** The top entry is essentially the fixed hyper-mutation prompt H (p. 6, §3.2.3). "A list of 100 hints" is the fixed zero-order generation prompt (p. 5, §3.2.1). #3 is a paraphrase of seed #8. So the "evolved" mutation-prompts in Table 7 are mostly fixed or seed prompts, or near-copies of them. This is weak evidence that mutation-prompts drifted far from their seeds.

**Thinking-style examples** (App. D, pp. 19–21)
- #1 "How could I devise an experiment to help solve that problem?"
- #9 "How can I break down this problem into smaller, more manageable parts?"
- #35 "Let's imagine the current best solution is totally wrong, what other ways are there to think about the problem specification?"
- #38 "Let's think step by step."

---

## 3. Mutation operators

- The paper says there are "nine operators falling into five broad classes". For each replication event, one of the nine is chosen with uniform probability (p. 5, §3.2).
- **[ours]** The named operators do not add up to nine:
  - Direct: 2
  - EDA-family: 3, counting lineage
  - Hyper: 2
  - Lamarckian: 1
  - Crossover and context shuffling: 2
  - That totals 10. Crossover and context shuffling are applied stochastically after a mutation (p. 7, §3.2.5), which leaves 8 sampled operators.
  - Table 8 lists 7 operator names (App. K.4, p. 28).
  - Not stated: the exact list of nine.

**Class 1: Direct mutation (§3.2.1, p. 5)**
- *Zero-order prompt generation.*
  - Input: D + "A list of 100 hints:". The first generated hint becomes the new task-prompt.
  - It does not depend on any existing task-prompt.
  - Purpose: if evolution diverges, this brings task-prompts back close to the problem description, like uniform re-sampling in curriculum learning (p. 5, §3.2.1).
- *First-order prompt generation.*
  - Input: mutation-prompt + parent task-prompt, with the INSTRUCTION / INSTRUCTION MUTANT control strings. Same as initialisation but without a thinking-style.
  - Example: "Say that instruction again in another way. DON'T use any of the words in the original instruction there's a good chap. INSTRUCTION: Provide the numerical answer by giving your response in numerals. INSTRUCTION MUTANT: ".
  - This is the "standard asexual mutation operator" (p. 5, §3.2.1).

**Class 2: Estimation of distribution (§3.2.2, pp. 5–6)**
- *EDA mutation.*
  - Input: a numbered list of the current population's task-prompts. The LLM continues the list.
  - The list is filtered for diversity using BERT embeddings: a prompt is left out if its cosine similarity to any other entry is above 0.95 (p. 5).
  - Order is random. Fitness values are not shown to the LLM. In preliminary experiments the LLM "did not understand these fitness values" and copied list entries instead (p. 6, §3.2.2, fn. 3).
- *EDA rank-and-index mutation.*
  - The same filtered list, sorted in **ascending** fitness.
  - It is prefixed with: "INSTRUCTION: " + <<mutation-prompt>> + "\n A List of Responses in descending order of score." + <<last index + 1>> + "is the best response. It resembles" + <<last index>> + "more than it does (1)" (p. 6).
  - The authors deliberately "lied" by calling the order descending, because the honest framing made outputs too close to the last entry. The contradiction increased diversity (p. 6, §3.2.2).
  - The supporting experiments are in App. O (pp. 63–64). These are hand-written prompts with invented fitnesses, compared by BERT distances (Fig. 6, p. 64). The authors warn the findings are specific to their PaLM instance and should be re-checked for other LLMs (App. O, p. 64).
- *Lineage-based mutation.*
  - Each unit keeps a chronological list of the elites in its lineage.
  - The list is not diversity-filtered. It is given under the heading "GENOTYPES FOUND IN ASCENDING ORDER OF QUALITY" and the LLM continues it (p. 6, §3.2.2).
  - Rationale: a bad-to-good history may carry a stronger "gradient" signal than the current population (p. 6).

**Class 3: Hypermutation, i.e. mutating mutation-prompts (§3.2.3, p. 6)**
- See §4 below.

**Class 4: Lamarckian mutation (§3.2.4, pp. 6–7)**
- *Working out to task-prompt.*
  - A working out that led to a correct answer is pasted into: "I gave a friend an instruction and some advice. Here are the correct examples of his workings out + <<correct working out>> + The instruction was:". The continuation becomes the new task-prompt (pp. 6–7).
  - This reverse-engineers the prompt from the behaviour, like APE's instruction induction.
  - The authors call it "critical when the problem description is absent, insufficient, or misleading" (p. 7).
  - A worked example is in App. I (pp. 23–24).

**Class 5: Prompt crossover and context shuffling (§3.2.5, p. 7)**
- *Prompt crossover.*
  - After a mutation, with 10% probability, a task-prompt is replaced by a task-prompt from another unit.
  - That unit is chosen by fitness-proportionate selection.
  - Task-prompts only; mutation-prompts are never crossed over (p. 7).
- *Context shuffling* (few-shot only).
  - The few-shot context holds only workings out that led to correct answers. It is placed before the task-prompt at evaluation.
  - When the list is full, after a unit is evaluated on new questions, one randomly sampled new correct working out replaces an existing one.
  - With 10% chance the whole list is resampled, "with probability inverse to the maximum context list length" (p. 7). The paper does not explain this phrase further.
  - Maximum list length is "2-3 contexts" (App. A, p. 16).

**Extra diversity mechanisms** (App. K.2, p. 27), used "in cases where the system gets trapped on a local optimum":
1. Random character strings, typically 50 characters long, are prepended to the prompt before it goes to the LLM.
2. Fitness sharing based on BERT similarity between prompt embeddings.
3. The mutating LLM's sampling temperature is evolved.
- Not stated: when or how often (1) and (2) are triggered.

**Per-operator success rate** on GSM8K: the share of offspring fitter than their parent (App. K.4, Table 8, p. 28).

| Operator | Share fitter than parent |
|---|---|
| Zero-order hyper-mutation | 42% |
| Lineage-based | 26% |
| First-order hyper-mutation | 23% |
| EDA rank & index | 12.7% |
| Direct mutation | 12% |
| EDA | 10.7% |
| Lamarckian | 6.3% |

---

## 4. How mutation-prompts are modified (the self-referential part)

- The formal statement: P' = LLM(M + P) for task-prompts. M' = LLM(H + M) for mutation-prompts, where H is a "hyper-mutation prompt" (p. 4, §3; Fig. 2c, p. 7).
- These operators are framed as "evolution of evolvability": they change the search process, not the reward-getting behaviour directly. The authors compare this to population-based training applied to mutation-prompts instead of learning rates (p. 6, §3.2.3, fn. 4).
- *Zero-order hyper-mutation* (p. 6):
  - Input: D + a random thinking-style. The LLM produces a **new** mutation-prompt.
  - That mutation-prompt is then applied to a task-prompt, as in first-order generation.
  - The authors note it is "identical to that used during initialization".
  - **[ours]** This builds a fresh mutation-prompt; the old one is not refined. It is the most successful operator (42%, Table 8, p. 28), but its success is not evidence of improvement accumulating across generations.
- *First-order hyper-mutation* (p. 6):
  - Input: the fixed hyper-mutation prompt "Please summarize and improve the following instruction:" + the unit's current mutation-prompt. The output is M'.
  - M' is applied right away to the unit's task-prompt. In this way, "we can evaluate the influence of the hyper-mutation via its newly generated mutation-prompt on the quality of the evolved downstream task-prompt at once" (p. 6).
- **H is fixed.** No operator mutates the hyper-mutation prompt. So the self-reference stops one level above the task-prompt **[ours]**. The paper does not discuss a level above H. In App. F, the self-referential pathways it lists stop at mutation-prompts (p. 22).
- How a mutation-prompt gets credit:
  - There is no fitness for mutation-prompts.
  - Units, i.e. task-prompts plus their mutation-prompt, are selected on task-prompt fitness, and the mutation-prompt is passed on with its unit (p. 2, §1; p. 4, §3).
  - **[ours]** So a mutation-prompt survives only by hitchhiking on the task-prompt it most recently produced.
  - The scores in Table 7 (p. 28) are a post-hoc analysis and are not used for selection. Not stated: whether they feed back into the algorithm.
- Not stated explicitly: that the offspring unit keeps M' rather than M. The text and Fig. 1 imply it does (p. 3; p. 6).
- Not stated: the probability of hyper-mutation per replication. Given the uniform choice among nine operators (p. 5, §3.2), it is 2/9, roughly 22% **[ours, inferred]**.
- App. F (p. 22) lists six self-referential pathways and names two failure modes of unconstrained recursive prompting:
  - "diverge (derailment)";
  - "get stuck in an attractor".
  - Higher sampling temperatures favour escaping attractors.
- App. F (p. 22) on evaluation: "Promptbreeder invents new ways of generating mutants, but it does not invent new (auxiliary) ways of evaluating them… only the externally specified fitness function is used throughout."

---

## 5. Fitness evaluation

- **Batch:** 100 Q&A pairs, randomly sampled from the training set for **each** fitness evaluation (p. 4, §3; p. 9, §6; App. K.2, p. 27).
- **Fitness:** the unit's accuracy on that batch (App. K.2, p. 27). Answers are extracted with the output-format strings in App. J.2 (pp. 24–25). Not stated: the exact answer-matching or normalisation rules.
- **Training data:**
  - Training sets ranged from 198 to 9741 examples (p. 9, §6).
  - MultiArith, SingleEq, AddSub and SVAMP have no official split, so each was split 50/50 into train and test (Table 1 caption, p. 8; App. K.2, p. 27).
  - The other datasets used their provided splits. Not stated in detail which split; the ablation figure labels AQuA as "AQUA_DEV" (Fig. 4, p. 17).
- **Noise trade-off:**
  - A fixed small training set would lower the variance of fitness estimates, but the authors think it "may risk poorer generalization to the test set". They chose "the more valid but noisy evaluation" (p. 9, §6).
  - **[ours]** Not stated: whether a surviving winner is re-evaluated on a new batch in later tournaments, or keeps its stored fitness. Two passages suggest re-evaluation:
    - "1 generation = PopSize fitness evaluations" for 25 pairs (p. 7, §4; App. K.2, p. 27);
    - context shuffling happens "after fitness evaluation of a unit on a new set of questions" (p. 7, §3.2.5).
- **Test evaluation:** runs went on "until the training fitness appeared to plateau". Then "the fittest individual from the whole of the evolutionary run was evaluated against the test set" (App. K.2, p. 27).
- Not stated: the number of independent runs or seeds per dataset. No error bars or confidence intervals are reported in Table 1 (p. 8).

---

## 6. Selection, generations, compute

- **Binary tournament** (microbial GA, Harvey 2011): "we sample two individuals from the population, we take the individual with the higher fitness, mutate it … and overwrite the loser with the mutated copy of the winner" (p. 4, §3).
- **Replacement:** the loser is overwritten by the winner's mutated offspring. The winner itself stays unchanged (p. 4, §3).
  - **[ours]** The winner always stays, so the scheme is implicitly elitist at the level of each pair.
- **Generation:** "forming random pairs of all individuals in the population and competing them against each other, i.e. 1 generation = PopSize fitness evaluations" (p. 7, §4). With 50 units that is 25 pairs and 50 evaluations (App. K.2, p. 27).
- **Length of runs:**
  - "typically 20-30 generations" (p. 7, §4);
  - "Experiments generally ran for 1-2k fitness evaluations", i.e. 20–40 generations (App. K.2, p. 27);
  - the example run (word-in-context): 1–2k evaluations. The text says "over 2000 evaluations" but the caption says "10 generations (1k fitness evaluations)" (p. 15, §α, Fig. 3). **[ours]** These are inconsistent.
  - GPT-3.5 runs: 8000 evaluations (0613) and 2500 (1106) (App. M, p. 62);
  - poor-description runs: 2.5k evaluations (App. N, p. 63);
  - ablations: population 10, 200 evaluations, i.e. 20 generations (App. B, p. 16).
- **Compute:**
  - Population 50, batch 100, 20 generations "typically consumed approximately 301 million tokens and generated 6 million tokens, taking an estimated 12 hours" (p. 9, §6).
  - They ran 8–16 LLM instances in parallel (p. 9, §6).
  - The GPT-3.5 results cost about USD 300, or about USD 200 at the then-current prices (p. 9, §6).
  - **[ours, arithmetic]** 1000 evaluations × 100 questions is about 100k question-level evaluations. Each takes two sequential calls (Inducer and Evaluator, App. K.2, p. 27), so roughly 200k scoring calls, plus about 1000 mutation calls.

---

## 7. Models and settings

- **Main model:** PaLM 2-L (Table 1, p. 8). Elsewhere it is called "not instruction tuned" (App. L, p. 35).
- **Other models:** GPT-3.5-Turbo-0613 and GPT-3.5-Turbo-1106, GSM8K only (App. M, pp. 62–63; p. 9, §6).
- **BERT** is used for the diversity filter and fitness sharing (p. 5, §3.2.2; App. K.2, p. 27).
- **Three sampling contexts** (App. K.2, p. 27):

  | Context | Role | Max tokens | Temperature |
  |---|---|---|---|
  | Redescriber | generates new prompts | 50 | starts uniform in [1.0, 2.0]; +U(−0.2, 0.2) at each replication |
  | Inducer | question + prompt 1 → working out | 30 | 0.0 |
  | Evaluator | final answer using prompt 2 | 5 | 0.0 |

  - The Redescriber temperature is inherited and evolved "like a hyperparameter in population based training".
  - **[ours]** A 30-token limit for a GSM8K working out is surprisingly short. Several few-shot contexts in App. K are much longer (e.g. App. K.6, p. 30). It is unclear whether 30 is the real limit.
- **Baselines:**
  - Control prompts are listed in Table 5 (App. J.1, p. 24): CoT "Let's think step by step.", PS, PS+, APE "Let's work this out in a step by step way to be sure we have the right answer.", and OPRO "Take a deep breath and work on this problem step-by-step."
  - The davinci numbers are copied from the Plan-and-Solve paper (Table 1 caption, p. 8).

---

## 8. Results, especially the self-referential ablation

**Table 1, zero-shot, PaLM 2-L (p. 8).** Columns: MultiArith / SingleEq / AddSub / SVAMP / SQA / CSQA / AQuA / GSM8K. The PS row and the text-davinci-003 rows are omitted here.

| Method | MultiArith | SingleEq | AddSub | SVAMP | SQA | CSQA | AQuA | GSM8K |
|---|---|---|---|---|---|---|---|---|
| CoT | 99.3 | 92.0 | 74.2 | 86.7 | 37.3 | 71.9 | 37.4 | 66.5 |
| PS+ | 92.5 | 94.7 | 74.4 | 86.3 | 50.1 | 73.3 | 39.4 | 60.5 |
| APE | 95.8 | 82.2 | 72.2 | 73.0 | 38.4 | 67.3 | 45.7 | 77.9 |
| OPRO | – | – | – | – | – | – | – | 80.2 |
| Combinatorial Init. | 99.4 | 96.1 | 85.8 | 87.0 | 70.1 | 81.9 | 57.9 | 65.5 |
| PD baseline | 84.0 | 94.7 | 87.8 | 86.0 | 15.9 | 85.3 | 59.4 | 60.1 |
| **PB** | **99.7** | **96.4** | **87.8** | **90.2** | **71.8** | **85.4** | **62.2** | **83.9** |

- **Few-shot PB** (p. 8): 100.0 / 98.9 / 89.3 / 93.7 / 80.2 / 85.9 / 64.6 / 83.5.
- **Few-shot Manual-CoT on PaLM 2-L** (p. 8): 65.7 / 48.0 / 74.2 / 47.7 / 79.1 / **87.4** / 59.4 / 57.0. Manual-CoT beats PB on CSQA.
- **The two baselines.** "Combinatorial Initialization is 2k prompts made with our initialization method without subsequent evolution". The "PD baseline" sets both task-prompts to the problem description (Table 1 caption, p. 8).
  - Not stated: how one prompt is picked from the 2k, e.g. best by training fitness.
  - PB beats Combinatorial Init. on 8/8 datasets. The gains include GSM8K +18.4pp, AQuA +4.3, CSQA +3.5, SVAMP +3.2 and AddSub +2.0 (p. 7, §5).
  - **[ours]** Several gains are small: MultiArith +0.3, SingleEq +0.3, SQA +1.7.
  - **[ours]** On AddSub, PB ties the PD baseline (87.8). On CSQA it beats the PD baseline by only 0.1 (85.4 vs 85.3).
  - **[ours]** The large GSM8K gain comes from the prompt `SOLUTION"`. That suggests answer-format or elicitation effects on a non-instruction-tuned model rather than a better reasoning strategy. This is our speculation; the paper does not analyse it.
- **ETHOS:** 89%, against 80% for the hand-written prompt (p. 8, §5). Not stated: the train/test split for ETHOS.
- **Instruction induction:** few-shot PB "match[es] or surpass[es]" APE on 21/24 tasks (App. L, Table 9, pp. 35–36). PB is much worse on Formality (7 vs 65–70) and Common Concept (0 vs 27–32).
  - There is a third control, "PE using APE prompts": PB with APE's initialisation and APE's single fixed mutation-prompt "Generate a variation of the following instruction while keeping the semantic meaning" (App. L, p. 35). It is far worse on most tasks, e.g. First Letter 1 vs 100, List Letters 0 vs 99.
  - **[ours]** This is the closest thing to a fixed-mutation-prompt comparison, but it changes initialisation at the same time, so it cannot isolate the effect of hyper-mutation. Not stated: whether hyper-mutation and the other operators were still on in this control.
- **Poor problem descriptions** (GSM8K, App. N, p. 63; also p. 8, §5):
  - With the neutral description "Write some text", PB reaches 66.6% test. The final task-prompts are gibberish: "frstpart" and "few it eomt". The best initial individual scored 57.5%.
  - With the misleading description "Write a poem", PB reaches 57.7%. The best initial individual scored 33.8%.
  - Full PB reaches 83.9%.
  - **[ours]** Gibberish prompts at 66.6% roughly match CoT (66.5%) and Combinatorial Init. (65.5%). Much of the gain over baselines is therefore not interpretable "strategy".
- **Other models:** GSM8K test accuracy of 65.5% with GPT-3.5-Turbo-0613 and 63.9% with 1106 (App. M, p. 62). Default CoT scores 52.5% and 53%; the authors' own PS+ implementation scores 44.7% on 0613 (App. M, p. 62).

**The self-referential ablation** (App. B, pp. 16–17; Fig. 4, p. 17)
- **Set-up:**
  - Four ablations, each with population 10 and 200 evaluations, compared with the unablated algorithm "all else being equal" (p. 16).
  - The metric is the **difference in population mean fitness averaged over the whole run**, i.e. training fitness from step 0 to 200. Negative means the ablation hurt.
  - Not stated: the number of seeds or runs per cell, or any significance test.
- **The four ablations:**
  - **Hyper:** both hyper-mutation operators are replaced by the default zero-/first-order prompt mutation.
  - **Lamarck:** the Lamarckian operator is replaced the same way.
  - **SR task-prompt:** the problem description is used as the initial task-prompt instead of thinking-style + mutation-prompt initialisation.
  - **SR mut-prompts:** every unit starts with "Please summarize and improve the following instruction:" instead of a random seed mutation-prompt.
- **Results** (Fig. 4, p. 17; mean-fitness difference in percentage points):

| Dataset | Hyper | Lamarck | SR task-prompt | SR mut-prompts |
|---|---|---|---|---|
| ADDSUB | −0.05 | −0.26 | −2.38 | −2.04 |
| AQUA_DEV | −0.79 | −3.00 | −6.47 | +0.20 |
| CS_STRATEGY_QA | −1.66 | −2.33 | −13.68 | −2.38 |
| GSM | −4.14 | −4.68 | −13.01 | **+4.81** |
| MULTIARITH | −4.36 | −8.12 | −9.92 | +2.13 |
| SINGLEEQ | **+1.79** | −1.22 | −5.52 | +0.03 |
| STRATEGY_QA | −16.43 | −7.10 | −11.17 | −12.05 |
| SVAMP | −1.09 | −1.99 | −7.34 | −2.50 |

- **Reading of the Hyper column:**
  - Removing hyper-mutation lowered mean training fitness on 7/8 datasets and raised it on SingleEq (+1.79).
  - The effect is large only on StrategyQA (−16.43). It is moderate on GSM8K (−4.14) and MultiArith (−4.36), and below 2pp elsewhere.
- **Reading of the other columns:**
  - The authors say thinking-style initialisation (SR task-prompt) "contributes the most" (App. B, p. 16).
  - The main text: "Removing any self-referential operator is harmful under nearly all circumstances, the greatest benefit coming from the combinatorial initialization of task prompts". The only operator found "significantly harmful" is random mutation-prompt initialisation on GSM8K (pp. 8–9, §5).
  - **[ours]** In fact the SR mut-prompts ablation also raises fitness on MultiArith (+2.13), AQuA (+0.20) and SingleEq (+0.03).
- **[ours] What this ablation does and does not show:**
  - It is measured on **training** fitness averaged over the run. That mixes speed of improvement with final level, and there is no test accuracy.
  - Runs are short and small: population 10, 200 evaluations.
  - The seed count is unknown and no variance is given, while each fitness estimate rests on 100 examples. A difference of about 1–2pp could be noise.
  - It removes hyper-mutation as a whole. It does not separate "a fresh mutation-prompt from a thinking-style" (zero-order) from "refining the inherited mutation-prompt" (first-order).
- **Mutation-prompt and operator diagnostics:** see Table 7 (§2 above) and Table 8 (§3 above). The paper reads Table 8 as showing "that all mutation operators are important" (p. 8, §5). **[ours]** Success rates do not show necessity; that needs an ablation.
- **Not shown anywhere:**
  - whether mutation-prompts get better over the course of a run, e.g. late-run mutation-prompts beating early ones on a fixed set of task-prompts;
  - whether evolved mutation-prompts transfer to another task or dataset.

---

## 9. Limitations

**Stated by the authors**
- The topology of prompting is fixed: only prompt content adapts, not the prompting algorithm. Human thought likely involves "multiple overlapping hierarchical selective processes" and multimodality (p. 9, §6).
- PB probably needs a base level of LLM capability. Smaller LLMs such as Llama 2 are left to future work (p. 9, §6).
- It is "not extremely cheap": about 301M input tokens and 12 h per run; GPT-3.5 cost about USD 300 (p. 9, §6).
- Noisy evaluation on random batches; a fixed set might generalise worse (p. 9, §6).
- PB is not self-referential in evaluation: "only the externally specified fitness function is used throughout" (App. F, p. 22).
- Unconstrained recursive prompting can diverge ("derailment") or get stuck in attractors (App. F, p. 22).
- The prompting strategy for describing the population, including the "lie", was tuned for PaLM and may not carry over to other LLMs (App. O, p. 64).
- The LLM did not understand fitness values (p. 6, fn. 3). The authors note this contradicts Mirchandani et al. (2023) and leave it open.
- Poor or misleading problem descriptions hurt results a lot: 66.6% and 57.7% against 83.9% (p. 8, §5; App. N, p. 63).
- Few-shot task-prompts drift into nonsense while the contexts dominate (App. K.5, p. 28).
- The impact statement says the work's societal consequences are general to LLMs and "not addressed here" (p. 9).

**Ours** (labelled **[ours]**)
1. **No transfer test of "improving the improvement process."**
   - Every run starts from scratch on one dataset. Generalisation is measured only from that dataset's train split to its test split (App. K.2, p. 27).
   - Evolved mutation-prompts are never moved to a new task, and never compared with seed mutation-prompts on held-out tasks.
   - The GPT-3.5 runs show the *method* works with another model, not that evolved artefacts transfer (App. M, p. 62).
   - So the evidence for self-improvement is entirely **within-task and within-run**: the Hyper ablation (Fig. 4), the operator success rates (Table 8) and the mutation-prompt success rates (Table 7).
2. **One-level self-reference.** H ("Please summarize and improve the following instruction:") is fixed. Nothing rewrites the rewriter of mutation-prompts (p. 6, §3.2.3). Our recursive arm, where the improver rewrites its own successor, goes beyond what PB tested.
3. **No direct selection on mutation-prompts.** They ride along with task-prompt fitness (p. 4, §3). A mutation-prompt that produced one lucky offspring survives as long as a high-variance success would.
4. **The "evolved" mutation-prompts look like their seeds** (Table 7, p. 28). The best ones are the fixed H itself, a near-copy of seed #8, and the zero-order "list of 100 hints" prompt.
5. **The most successful hyper-operator is a restart.** Zero-order hyper-mutation (42%, Table 8) regenerates a mutation-prompt from D plus a thinking-style (p. 6). Its success points to the value of diversity or fresh sampling, not to cumulative improvement of the improver.
6. **Reporting gaps:** no seeds, no error bars, no significance tests (Table 1, p. 8; Fig. 4, p. 17), yet the paper uses the word "significantly" (p. 9, §5).
7. **Hard-to-interpret winners.** Many winning prompts are uninterpretable or degenerate: `SOLUTION"` (Table 6, p. 26), "frstpart"/"few it eomt" (App. N, p. 63), "The mutant"/"mutant" (App. K.5, p. 29). The fitness signal is partly exploiting quirks of a non-instruction-tuned model's format or elicitation. This matters for any claim that the evolved text "carries" a strategy.
8. **Internal inconsistencies:**
   - "nine operators" vs the 8–10 named (p. 5; Table 8, p. 28);
   - "10 generations (1k evaluations)" vs "over 2000 evaluations" (p. 15);
   - a 30-token Inducer limit vs long workings out in the context listings (App. K.2, p. 27; App. K.6, p. 30);
   - the CSQA problem description copies AQuA's maths wording (App. H, p. 23).
9. **Unclear baseline matching.** Combinatorial Initialization (2k prompts) roughly matches PB's evaluation budget. It is the right budget-matched control, but the rule for picking its reported prompt is not stated (Table 1 caption, p. 8).

---

## 10. What we can borrow for a small inference-only, bounded-text, ≤2-candidates-per-generation, fixed-evaluator setting

**Borrow (concrete)**
1. **The two-level formalism as our vocabulary.**
   - Artefact' = LLM(Improver + Artefact) corresponds to P' = LLM(M + P).
   - Improver' = LLM(H + Improver) corresponds to M' = LLM(H + M) (p. 4, §3).
   - Our recursive arm sets H := the improver itself. PB keeps H fixed, so PB sits **between** our two arms (p. 6, §3.2.3).
   - Worth considering as a third, cheap arm, or at least as framing: the improver is revised by a *fixed* meta-prompt (the PB-style arm). This separates "the improver changes" from "the improver changes itself".
2. **Judge a new improver immediately by what it produces** (first-order hyper-mutation, p. 6).
   - Apply the revised improver to the artefact in the same generation and score the resulting artefact with the fixed evaluator. No separate improver fitness is needed.
   - With two candidates per generation this is a natural pairing (sketched in point 3).
3. **A two-individual tournament with winner retention** (p. 4, §3).
   - Our ≤2 candidates per generation is essentially one pair-tournament per generation, i.e. a (1+1)-style elitist scheme.
   - Example: candidate A = the current artefact produced by the current improver; candidate B = the revised artefact produced by the revised improver. The winner's triple (language state, teaching packet, improver) is inherited, and the loser's is discarded.
   - Keep PB's rule that the improver is inherited *with* the artefact it produced (unit linkage, p. 5, §3.1).
4. **Lineage memory** (lineage-based mutation, p. 6).
   - Give the improver a short, bounded, chronological list of past elite artefacts or improvers, under an "ascending order of quality" heading. This fits bounded-text inheritance well. Cap it at k entries to respect the text bound.
5. **Restart from the problem description to stop drift** (zero-order prompt generation, p. 5; zero-order hyper-mutation, p. 6).
   - A deterministic "regenerate from the task description" fallback is a cheap guard against derailment and attractors (App. F, p. 22).
   - Note that this restart was PB's most successful hyper-operator (Table 8, p. 28). A restart arm is therefore a necessary control: if recursion only beats "fixed improver" but not "fresh improver each generation", the gain is not cumulative.
6. **Induce artefacts from successful transcripts** (Lamarckian, pp. 6–7; App. I, pp. 23–24).
   - The template "here are the correct workings out … the instruction was:" can be adapted to build or revise a teaching packet from successful episodes.
7. **Diagnostics to log every generation:**
   - per-operator or per-improver "share of offspring better than parent" (Tables 7–8, p. 28);
   - text drift of the artefact and improver from their seeds, cheaply via embedding similarity, as PB does with BERT (p. 5);
   - a "nonsense" check, because PB's winning texts often degenerate (App. K.5, p. 28; App. N, p. 63).
8. **Don't rely on numeric fitness in the improver prompt without testing it** (p. 6, fn. 3; App. O, pp. 63–64).
   - This was PaLM-specific. For Claude, run a small App-O-style check: reverse the fitness labels and see whether outputs change, before deciding whether to show scores to the improver.
9. **The fixed external evaluator matches PB** ("only the externally specified fitness function is used", App. F, p. 22). Our design choice is consistent with theirs. Mention it in the review as shared scope, not as a limitation unique to us.
10. **Budget-matched non-evolution controls** (Table 1 caption, p. 8):
    - "PD baseline" = the seed artefacts with no revision;
    - "Combinatorial Initialization" = the same number of fresh samples with no inheritance.
    - These are cheap and should be included: inheritance must beat resampling at equal calls.
11. **Evaluation noise.** PB chose fresh random batches of 100 and accepted noisy fitness (p. 9, §6).
    - With a fixed evaluator and 2 candidates, we will likely use a fixed evaluation set, the low-variance option PB rejected over generalisation worries.
    - Mitigation: keep a held-out evaluation set that is never used for selection, and report it separately, as PB did with its test split (App. K.2, p. 27).

**Not reproducing (be explicit in the review)**
- **Population:** PB used 50 units (10 in ablations). We have one lineage, or one per arm, with ≤2 candidates per generation (p. 7, §4; App. B, p. 16).
- **Selection machinery:** PB pairs the whole population in random tournaments, uses fitness-proportionate crossover (10%) and uniform choice among 9 operators. We have one pairwise comparison per generation, no crossover, and one revision operator per arm (pp. 4–7).
- **Population-level operators:** EDA and EDA rank-and-index need a population. With ≤2 candidates they reduce to lineage memory at most (pp. 5–6).
- **Diversity machinery:** BERT filtering (0.95 threshold), fitness sharing, random 50-character prefixes and evolved temperatures (1.0–2.0, ±0.2) (p. 5; App. K.2, p. 27).
  - **[ours]** Claude's API temperature tops out at 1.0, so temperature evolution in PB's range is impossible anyway.
- **Evaluation budget:** PB used 1–2k fitness evaluations per run (up to 8000) × 100 questions, and about 301M input tokens per run (App. K.2, p. 27; App. M, p. 62; p. 9, §6). Ours is orders of magnitude smaller, so PB's convergence behaviour (20–40 generations to plateau) is no guide to what we will see.
- **Seed sets:** the 56 mutation-prompts and 39 thinking-styles were hand-built for maths and reasoning (Apps. C–D). We might use a handful, or none. The biggest single effect in PB's ablations was thinking-style initialisation (Fig. 4, p. 17), which we will mostly not have. Say so.
- **Task family:** PB evolves *task-prompts for single-turn QA* with automatic answer matching. We evolve a language state, a teaching packet and an improver for multi-agent communication. The artefacts and evaluator differ in kind.
- **Few-shot context evolution:** PB maintains 2–3 correct workings out per unit (p. 7; App. A). This is optional for us, and PB's own evidence is that contexts swamp the instructions (App. K.5, p. 28).
- **Self-reference depth:** PB has a fixed H, one level. Our recursive arm is deeper. PB is therefore **not** prior evidence that recursive self-rewriting of the improver helps.
- **Transfer:** PB never tested it. If we test whether an inherited improver helps on a *new* task or language, that would go beyond PB.
