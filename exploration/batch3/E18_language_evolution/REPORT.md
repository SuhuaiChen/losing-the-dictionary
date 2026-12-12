# E18: how the code evolves, a linguist's view ($0)

A second look at the E13 logs, asking how the invented language itself changes from generation to generation. No new runs. Every script here only reads logs already in the repository.

**Data**
- The 16 E13 lineages: 4 starting codes × 2 runs × 2 worlds, with generations 0 to 3.
- Run 1 is E13's first run (`20261210-222117_live`) and run 2 its replication (`20261211-115015_rep_anthropic`).
- Findings 2 and 6 also use every English lineage at its first hand-off in `phase2/runs/2B` and `2C`, plus the E16 lineages, for 30 in all.

**Method**
- The lineage is the unit: messages from one lineage are never counted as independent observations.
- Tests are two-sided Fisher exact tests unless stated otherwise.
- Only results with p < 0.05 are reported as findings. Everything else tested is listed at the end.

**Why the two worlds differ at the start.** In the guessing world the gatekeeper test throws the dictionary away at the first hand-off, in 8 of 8 lineages (see the main README). So in that world the generation-1 newcomer starts with empty memory. In the honest world it starts with the dictionary.

## Part 1 · With and without a dictionary

### 1 Without a dictionary, newcomers bring in new words, and the new words stick
Lineages where a newcomer brought in a new shape or action word at generation 1:
- **guessing 7 of 8, honest 2 of 8 (p = 0.04)**
- the 2 honest changes are both star `*` → `X`

The guessing-world changes:

| Lineage | Change |
|---|---|
| run 1 B202 | circle, square, triangle `C S T` → `o # ^` (pictures) |
| run 1 C202 | circle `C` → `O` |
| run 1 C204, run 2 C204 | push, pull, follow `P L F` → `p l f` |
| run 2 B201 | star `*` → `X` |
| run 2 B202 | `C T` → `O ^`; push, pull, follow `> < ~` → `p l f` |
| run 2 C202 | push `>` → `p`; follow `F` → `f` |

Of the 20 words changed at generation 1, **none** went back to its generation-0 form later.

Example (run 1 C204, guessing, generation 1):
- The newcomer's first message is `RTlGClBT`, with lowercase `l` for "pulls".
- The experienced player still writes `L` in its first message (`RCLR*LYT`).
- Its second message is `YTlGS`: it has switched to the newcomer's form.

E17 §3 counts the same changes word by word.

### 2 Newcomers who already have a code invent a pronoun; newcomers with no code never did
The pronoun is a digit that points back to something already mentioned: `1` = the first thing, `2` = the second.

Example, the first message of generation 1. Scene: "A yellow square pushes a yellow star. Then a red triangle pulls the yellow square." Limit: 9 characters.
- Newcomer with a dictionary: `YS>Y*RT<1`. Exactly this message appears in 6 of 8 such lineages.
- Newcomer with no code: `Y#>Y*R^<#`. It drew a square and repeated it.

Lineages where the newcomer itself wrote the pronoun before its partner did:

| Newcomer | Count |
|---|---|
| has a code | **11 of 21** |
| no code | **0 of 9** (p = 0.01) |
| both players new | 0 of 5 |

The partner decoded the very first use correctly in 13 of the 16 lineages that ever used the pronoun.

The dictionaries never mention digits, pronouns or pointing back. They are one-page sheets for the one-event code: symbol tables, examples, "use exactly these symbols", and a one-line plan for longer scenes. What a dictionary supplies is a code to build on.

### 3 A dictionary can hand an idea to both players at once (case study)
One guessing lineage (run 1 B201) ended up writing every coloured shape as one letter: `a`–`p` = colour × 4 + shape.

| Generation | Who had read the idea | What happened |
|---|---|---|
| 1 | nobody | The experienced player tries `kLjbFg` and `pPndFi`. Both fail. |
| hand-off | | The dictionary writer adds: "Last resort (untested, A may not know it): one lowercase letter per object, a-p = colour*4+shape". |
| 2 | newcomer only | The newcomer tries `mFo2pLogLl2`. It fails. |
| hand-off | | The test keeps the old dictionary over a newer one that had deleted the line, 6 games to 5. |
| 3 | both players | The newcomer opens with `bPg2,pFb~,kLb2` and is understood. 22 of 24 messages use the code; all 24 are decoded right. |

- All three failed messages were correct in the new code. They failed because the partner had not read the idea.
- At generation 3, three mentions of one object fit in 14 characters only at one character per object. On that scene the honest lineage from the same start dropped two mentions and was not understood.
- No other lineage, in any generation, decoded all its messages right.

**Base rate.** Dictionaries across the repository mark 8 ideas as untested or last resort. 2 became the main form in the next generation:
- the code above;
- "use ~ instead of long (untested)" (run 2 B201, guessing). The word `long` appears in 4 of 24 messages at generation 2, then 0 of 24, while `~` appears in 13 of 24.

## Part 2 · Language evolution

### 4 Colour words never change; shape and action words do
Lineages where a word differs from generation 0 by generation 3:

| Word kind | Lineages | Words |
|---|---|---|
| colour | **0 of 16** | 0 of 60 |
| shape | **6 of 16** | 8 of 54 |
| action | **5 of 16** | 12 of 46 |

Colour vs shape p = 0.02; colour vs action p = 0.04.

A likely reason: each colour word is the English initial (`R B G Y`), and four colours need four distinct letters. Shapes and actions had more than one natural candidate, such as `*` or `X` for star and `>` or `P` for push.

### 5 Action words change together as a set; shape words change one at a time
When a lineage first changed its action words, the change always reached two or three of them at once:
- **0 of 5 lineages** changed only one action word.
- If each word changed on its own, at the observed rate of 12 in 46, about 72% of first changes would touch a single word. The chance of 0 in 5 is 0.002.
- Shape words changed one at a time in 4 of 6 lineages.

The changes are rules applied to the whole set: "actions are lowercase" (`P L F` → `p l f`, `> < ~` → `p l f`) and, once, "actions are letters" (`> <` → `P L`, run 1 C202 honest).

Example (run 2 C204, guessing), the same scenes at generations 0 and 1:
- `BTPB*` → `BTpB*`
- `Y*FBT` → `Y*fBT`

### 6 Something just mentioned is left unsaid; something further back gets the pronoun
This is Givón's topic continuity. Counts are correct two-event messages in lineages that use the pronoun 3 or more times (11 lineages):

| Thing referred to | Pronoun used |
|---|---|
| further back | **72 of 74** |
| just mentioned (event 2's doer is event 1's receiver) | **31 of 47** |

p < 0.001. Counting every lineage that ever used the pronoun (16) gives 76 of 92 vs 31 of 57, p < 0.001.

Example from one lineage (2C, s201):
- just mentioned: `RTfGC` `pB*`, "…follows a green circle; [it] pushes a blue star"
- further back: `YTpBC` `1pB*`, "…pushes a blue circle; the 1st thing pushes a blue star"

### 7 A new sign avoids forms already taken: the pronoun pushes "twice" off the digit 2
- 13 of 16 lineages write "twice" as `2`.
- The 3 that don't are 3 of the 4 heaviest pronoun users, with 21, 20 and 17 uses at generations 1–3. They write it as lowercase (2 lineages) or `*` (1).
- Permutation test on pronoun use (all 560 ways to pick 3 of 16 lineages), one-sided p = 0.007.
- With a cutoff for "pronoun lineage" instead, p depends on the cutoff: 0.2 at 1+ uses, 0.06 at 3+, 0.02 at 5+, 0.007 at 10+.

The players give the reason themselves (run 1 C202 honest, generation 2):
- "'x2' or '2x' twice (avoid bare digit, clashes with reuse)"
- "suffix '2'=twice? conflicts with digits"

One message from that lineage at generation 3 carries the whole chain: `RSfG=g*ly*1PBS`.
- lowercase `f` = follows for a long time
- the whole event in lowercase (`g*ly*`) = twice
- `1` = the red square

This is a push chain: a new form takes a slot, and the form that was there has to move.

## Tested, nothing found
- **Zipf's law of abbreviation.** The grammar signs are 0–1 characters long. From generation 2 to 3, 3 got shorter, 1 longer and 44 stayed the same. "Twice" and "for a long time" are needed equally often (312 of 512 level-2 scenes each), so there is no frequency contrast to test.
- **Regularization (iterated learning).** One-event messages use the majority spelling for each meaning in 99–100% of word tokens in every generation, in both worlds. The code is regular from the start, so there is no room to regularize.
- **Grammar markers kept from generation 2 to 3:** honest 8 of 8, guessing 4 of 8 (p = 0.08).
- **Changes still present at generation 3:** guessing 7 of 8, honest 3 of 8 (p = 0.12).
- **Experienced player takes up a newcomer's new symbol at generation 1:** guessing 8 of 8, honest 5 of 8 (p = 0.2).
- **Transparency:** action words that started as English initials changed 5 of 19 times, symbols 7 of 27. No difference.
- **Which dictionary wording predicts the pronoun:** among the 8 dictionaries for the scene in finding 2, the only differing line is the joining rule. It splits evenly: `1` was written in 3 of 4 under each version.

## Limits
- One model (Claude Opus 5.5), English, 16 lineages; 30 for findings 2 and 6.
- 8 of the 9 newcomers with no code in finding 2 were also in the guessing world, so their partners' rules differed too.
- The logs keep messages and notes, not reasoning, so why a code makes the pronoun likely is not observed.
- Finding 3 is a single lineage.

## Files

| File | What it does |
|---|---|
| `common.py`, `ref1.py`, `stats.py` | Loading, message tokeniser, Fisher test |
| `measures.py` | Vocabulary, templates, back-reference and marker detection per lineage and generation; writes `measures.json` |
| `findings.py` | Findings 1, 4, 5, 7 (needs `measures.json`) |
| `pronoun.py` | Findings 2 and 6; writes `pronoun.json` |
| `case_study.py` | Finding 3 and the list of untested dictionary lines |
| `zipf_reg.py` | The Zipf and regularization checks |

```bash
# from the repository root
D=exploration/batch3/E18_language_evolution
python3 $D/measures.py > /dev/null   # writes measures.json
python3 $D/findings.py
python3 $D/pronoun.py
python3 $D/case_study.py
python3 $D/zipf_reg.py
```
