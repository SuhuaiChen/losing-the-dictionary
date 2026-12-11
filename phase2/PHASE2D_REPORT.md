# Phase 2 — Gate 2D report: Portuguese replication

**Date:** 8 December 2026 · **Model:** Claude Opus 5.5 (adaptive thinking, effort medium), via OpenRouter pinned to Anthropic · **Spend:** $13.94 of the $15 2D cap · **Phase 2 so far:** $72.37 of $100 (after 2E).

**Status:** 4 lineages, all complete: arms B and C, PT-BR, block seeds 201 and 202, G0→G1→G2, limits 5/9/14 bytes, notes off. Same controller (v2), prompts (v2) and selection rule as 2C. Approved by the researcher after 2C.

## Design calls

- **Matched scenes [my call]:** the scene sets depend only on the block seed, not the language, so 2D reused seeds 201–202. Each Portuguese lineage pairs with the English 2C lineage of the same seed and arm on identical scenes. This is a paired language contrast, not independent language blocks; plan §13 asks for independent blocks and rendering controls before any general language claim, and none is made.
- **Prompts:** the PT-BR prompt set (`design/prompt_samples_pt-BR.md`). The researcher approved the run; a separate PT prompt review was not done before it, and is noted here.
- **Guards:** block 201 ran with $4.50 per lineage. Portuguese cost more than English, so block 202's guards were $3.89 each to keep 2D under its cap. Neither 202 lineage reached its guard ($3.38, $3.36); no reserve money was used.
- Before launch, the offline test oracle was made language-aware and a Portuguese end-to-end test added (45 tests pass).

## Results

## Per lineage and generation

| seed | arm | gen | cold | adapt | retain | novel | common | packet valid (retried) | accepted | cost |
|---|---|---|---|---|---|---|---|---|---|---|
| 201 | B | g0 | – | 6/8 | – | 6/6 | 3/3 | yes | yes | $0.82 |
| 201 | B | g1 | 0/2 | 8/10 | 2/3 | 1/6 | 3/3 | yes | yes | $1.49 |
| 201 | B | g2 | 2/2 | 10/10 | 3/3 | 4/6 | 3/3 | – | – | $1.15 |
| 201 | C | g0 | – | 6/8 | – | 6/6 | 3/3 | yes | yes | $0.69 |
| 201 | C | g1 | 0/2 | 9/10 | 3/3 | 1/6 | 3/3 | yes (r) | yes | $1.73 |
| 201 | C | g2 | 1/2 | 8/10 | 3/3 | 4/6 | 3/3 | – | – | $1.34 |
| 202 | B | g0 | – | 7/8 | – | 6/6 | 3/3 | yes | yes | $0.54 |
| 202 | B | g1 | 1/2 | 9/10 | 3/3 | 5/6 | 3/3 | yes | yes | $1.42 |
| 202 | B | g2 | 1/2 | 5/10 | 3/3 | 4/6 | 3/3 | – | – | $1.41 |
| 202 | C | g0 | – | 8/8 | – | 6/6 | 3/3 | yes | yes | $0.71 |
| 202 | C | g1 | 1/2 | 9/10 | 3/3 | 5/6 | 3/3 | yes | yes | $1.33 |
| 202 | C | g2 | 1/2 | 4/10 | 3/3 | 5/6 | 3/3 | – | – | $1.32 |

## Arm totals, generations 1–2 (after transmission), summed over blocks

| arm | complete lineages | cold | adapt | retain | novel | common | cost/lineage |
|---|---|---|---|---|---|---|---|
| B | 2 | 4/8 | 32/40 | 11/12 | 14/24 | 12/12 | $3.42 |
| C | 2 | 3/8 | 30/40 | 12/12 | 15/24 | 12/12 | $3.56 |

## Paired by block: exact successes in g1+g2 (cold start · adaptation · novel audit)

| seed | A | B | C | C−B | B−A |
|---|---|---|---|---|---|
| 201 | – | 2·18·5 | 1·17·5 | -1·-1·+0 | – |
| 202 | – | 2·14·9 | 2·13·10 | +0·-1·+1 | – |

## Paired with 2C on the same seed and arm: g1+g2 (cold start · practice · novel audit)

| seed | arm | 2D | 2C | 2D − 2C |
|---|---|---|---|---|
| 201 | B | 2·18·5 | 2·19·8 | +0·-1·-3 |
| 201 | C | 1·17·5 | 1·19·6 | +0·-2·-1 |
| 202 | B | 2·14·9 | 1·12·10 | +1·+2·-1 |
| 202 | C | 2·13·10 | 2·14·11 | +0·-1·-1 |

**Reading:**
- **Portuguese performed about as English did on the same scenes:** cold start 7/16 against 6/16 in English; practice 62/80 against 64/80; novel audit 29/48 against 35/48. Two blocks per arm: the differences are within the variation seen between English blocks.
- **Arm C's improver rewrote itself and used the rewrite in both Portuguese lineages**, as in English (every G0 proposal accepted; the G1 proposal was written by the revised text). B accepted 4 of 4 proposals, C 4 of 4.
- **The language shows in the code, not in performance.** Players took Portuguese initials: Q = quadrado (square), E = estrela (star), Z = azul (blue), A = amarelo (yellow), and `∞` for "por muito tempo" (3 bytes in UTF-8). One C improver wrote its packet "sem acentos, para economizar bytes" (without accents, to save bytes), since accented letters cost 2 bytes. Examples from G2: `QZEEV2EASQ+SCZ`, `TDSCV∞+CAET`, `Ta>Cv2=TasQr2`.
- **Cost:** $3.42 (B) and $3.56 (C) per lineage, about 25% above English, from longer Portuguese prompts and replies.

## Files

- **Lineages:** `runs/2D/20261208-*_{B,C}_pt-BR_s20{1,2}_0-5_1-9_2-14_notesoff/`, each with `g0`–`g2` and `transcript.md`. **Logs:** `runs/2D/logs/`.
- **Driver:** `scripts/run_blocks.py` (generalised from `run_2c.py`). **Tables:** `scripts/analyze_2c.py --stage 2D --pair-with 2C`.
- `runs/2D/mock/` holds two offline ($0) mock runs: one failed on the English-only oracle, one passed after the fix. Kept, pending the researcher's decision.
