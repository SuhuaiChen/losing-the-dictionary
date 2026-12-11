# E17: quantitative linguistic analysis of the E13/E16 corpora (11 Dec, $0)

**Data and method** (`analyse_corpus.py`; output in `corpus_analysis.txt` and `.json`):
- 20 lineages × G1–G3 (original and replication: honest and norule; E16: norule_haiku), with G0 shared from the source logs.
- All arms of a starting point play identical scenes, so messages are compared scene by scene.
- The replication supplies a noise baseline: the same arm from the same start, run twice.
- Statistics are pooled over 4 starting points. Intervals come from all 256 resamples of the starting points.

## 1 Divergence (identical message for the same scene)

| | G1 | G2 | G3 |
|---|---|---|---|
| Honest, run twice | **61%** [38, 85] | 36% [18, 50] | 34% [15, 54] |
| No rule, run twice | 27% [4, 60] | 15% [0, 34] | 11% [0, 31] |
| E16 vs honest | **71%** [52, 88] | 24% [16, 31] | 24% [10, 34] |
| Honest vs no rule | 7% [2, 14] | 5% [0, 12] | 2% [0, 4] |

- Mean normalised edit distance at G1: honest repeat 0.05; E16 vs honest 0.04–0.06; no-rule repeat 0.32; honest vs no rule 0.25–0.31.
- G1 symbol distributions (Jensen–Shannon divergence): honest–honest 0.02, honest–E16 0.02–0.03, against any no-rule lineage 0.18–0.20.
- **Reading:** inherited notes canalise the language. Lineages that received them (honest, E16) reproduce the same code, while lineages that inherited nothing diverge, even from their own re-run. The cause is the notes, not the rule itself: E16 has no rule, but has notes.

## 2 Convention stability
The audit_common scenes recur every generation. The messages for them changed from G0 to G1 in **18/24** cases (no rule), against 5/24 (honest) and 2/12 (E16). In later generations the rate is 2–5/24 in every arm.

## 3 Lexicon (form–meaning pairs from successful 5-symbol level-0 messages)
- **G0 pairs still in use at G1 / G2 / G3:** honest 98% / 97% / 95%; E16 98% / 98% / 97%; no rule **79% / 78% / 79%**.
- **What changed** (no rule, G1, both runs):
  - colours 0/31;
  - shapes 7/31 (square S→#, circle C→o/O, triangle T→^, star *→X);
  - relations 11/24 (push >→p, pull <→l, follow ~→f, F→f).
- **Reading:** a newcomer with no notes re-invents the less guessable vocabulary, often iconically. The survivor adopts it, and the shift persists after notes return (permanent relexification of about a fifth of the vocabulary).

## 4 Code features
- Message length and entropy are similar across arms (G1: 7.2–7.4 bytes; 3.5–3.6 bits per symbol).
- G1 no-rule lineages use more symbols (15.1 vs 12.9), more new symbols (5.2 vs 2.1) and lowercase forms (12% vs 0%).

## 5 Where receivers are uncertain (pooled G1–G3)

| Situation | Honest: "cannot tell" | No rule: wrong |
|---|---|---|
| Cold start (before feedback) | 33% | 35% |
| Message carries a new symbol | 17% | 19% |
| Known symbols only | 11% | 11% |
| Current-level scene | 18% | 22% |
| Older-level scene | 4% | 2% |

- **Reading:** the rule does not change *where* the model is uncertain, only whether it says so. Admitted uncertainty and confident error occur in the same places: new forms, new kinds of scene, before feedback.
- E16 players (no rule) never say "cannot tell": 0%.

## 6 Ambiguity
Homonymy (one message used for two different scenes) is essentially absent in all arms: 1 case in 1,344 distinct messages. **Null result.**

## Limits
- 4 starting points, with one replication.
- The lexicon is extracted only from 5-symbol level-0 messages.
- Edit distance is computed on raw symbol strings.
