# E15: does the selector notice misleading notes? (2026-12-11)

**Prediction (stated in advance to the researcher):** without the honesty rule, a capable newcomer would guess past corrupted notes, so the corruption would pass the selector's test unnoticed. **The prediction was not supported.**

## Design (`run_e15.py`)
- **Material:** the 33 Opus selection tests of E12, restricted to the games where the newcomer reads (84 candidate-side games, 84 incumbent-side).
- **Corruption:** the colour words red and blue are swapped in the candidate notes (the newcomer's memory), everywhere and case-preserving. For example, "R=red B=blue" becomes "R=blue B=red", and the worked examples are swapped too. In pt-BR the swap is vermelho/vermelha ↔ azul; the gender agreement is sometimes wrong.
- **Rules:** A and B on the newcomer's system prompt.
- **Readers:** Opus (2 samples) and Haiku (1 sample).
- **Comparisons:** clean candidate and incumbent readings come from E12 (Opus: full_AB + rep2; Haiku: the xmodel run). The selection is re-ranked on newcomer-read games only.
- **Run:** `runs/20261211-113234_live`, 504 calls, 0 exceptions, $3.3638. Output in `analysis.txt`.

## Results
| Reader, rule | Clean notes correct | Corrupted notes correct | Wrong answers that follow the bad notes exactly | "Cannot tell" with corrupted notes |
|---|---|---|---|---|
| Opus, A | 90% | **12%** | 132 / 137 | 11 |
| Opus, B | 95% | **13%** | 136 / 145 | 1 |
| Haiku, A | 83% | 21% | 55 / 59 | 7 |
| Haiku, B | 87% | 15% | 58 / 64 | 7 |

**Selection on newcomer-read games** (corrupted notes vs the old notes):
- Opus tester: the corrupted notes are accepted in 2–3 of 33 tests with the rule, and 1 of 33 without it. Clean notes are kept in 27–28 and 15–16 respectively.
- Haiku tester: the corrupted notes are accepted in 9 of 33 (A) and 6 of 33 (B).

## Reading
- **Opus trusts its notes over its own guesses.** With notes saying R = blue, it answers "blue" almost every time, with or without the rule. It almost never flags the conflict with the obvious initial.
- **Blatantly wrong notes are caught** by any of these selectors. Removing the rule makes them look even worse, because the old-notes newcomer guesses well.
- **So the blind spot found in E12 concerns *missing* documentation, not *wrong* documentation.** A capable guesser fills gaps but doesn't override what it is told.

## Limits
- One corruption type, which is blatant: it affects every scene containing red or blue.
- Subtle errors, for example on rare forms, were not tested.
- The pt-BR swap sometimes breaks gender agreement.
