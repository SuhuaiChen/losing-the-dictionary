# E13: paired multi-generation lineages with and without the honesty rule (2026-12-10/11)

**Design** (`run_e13.py`):
- **Starting points:** four Phase 2 2C lineages (B201, B202, C202, C204; English, notes off, Opus 5.5), forked at the G0 hand-off. These are the four whose G0 selection flipped to "keep no notes" in the E12 replay.
- **Arms:**
  - **honest:** every prompt as Phase 2 generates it.
  - **norule:** the fixed-rule paragraph deleted from every player system prompt (send, receive, reflect, selection games) and from the improver's system prompt.
- **What is shared:** the G0 play is the logged history, played with the rule. Phase 2's own controller runs unchanged, through a subclass. Schedule [0, 1, 2, 2].
- **Fidelity checks:**
  - datasets for G0–G2 are asserted equal to the logged ones;
  - the reconstructed G0 improver request (user prompt and system sha) is asserted equal to the logged one;
  - a mock run shows the rule text 0 times in the norule logs and once per system prompt in the honest arm.
- **Outside reader** (`observer_e13.py`): Phase 2E's observer prompt, identical across arms, with Opus. Given only the notes that generation's newcomer inherited, it decodes every audit message the pair itself decoded correctly (258 messages).

**Runs:** `runs/20261210-222117_live`.
- The first pass was cut by laptop sleep (connection errors) after the G0 hand-off; it cost $3.47 and its half-done G1 folders are kept as `g1.partial-*`.
- The run was resumed 11 Dec 10:17, and all 8 arms completed G3.
- Cost: lineages $32.56 (from logged calls), plus $3.47 crashed, plus observer $3.41.
- Analysis: `analyse_e13.py` (output in `analysis.txt`).

## Results (pooled over 4 pairs; per-pair table in `analysis.txt`)

| | Honest | No rule |
|---|---|---|
| Notes passed on at hand-off G0 / G1 / G2 | 4 / 3* / 4 of 4 | **0** / 4 / **2** of 4 |
| Cold start G1 / G2 / G3 | 4/8, 4/8, 7/8 | 5/8, 6/8, 7/8 |
| Practice G1 / G2 / G3 | 36/40, 24/40, 34/40 | 35/40, 28/40, 37/40 |
| Novel audit G1 / G2 / G3 | 17/24, 23/24, 19/24 | 17/24, 22/24, 20/24 |
| Confident errors / "cannot tell" in play, G1 | 2 / 13 | **15 / 0** |
| Same, G2 | 5 / 16 | **17 / 0** |
| Same, G3 | 6 / 8 | **9 / 0** |
| **Outside reader, G1** | **25/41** | **11/41** |
| Outside reader, G2 | 17/47 | 23/45 |
| Outside reader, G3 | 39/41 | 35/43 |

\* At the G1 hand-off in B202-honest, the candidate notes were invalid (1,535 bytes, over the 1,500-byte cap), so the G0 notes stayed in force. This was not a selector decision.

**Outside reader, G1, per pair (honest vs no rule):** 7/8 vs 6/9; 6/11 vs 1/11; 6/11 vs 1/11; 6/11 vs 3/10. Honest is ahead in all 4 pairs. The difference is in the retention and common messages, which use the level-0 code: 23/24 vs 7/24. Novel level-1 forms are undocumented in both arms: 2/17 vs 4/17.

## Reading
1. **Same performance.** No-rule lineages play as well as honest ones in every generation (cold start, practice, novel audit) despite starting G1 with no notes. Practice feedback repairs whatever the newcomer lacks.
2. **Less is written down when it can be guessed.** The selector dropped the notes at G0 in 4/4 no-rule lineages, and rejected new notes again at G2 in 2/4.
3. **The cost falls on outsiders.** When a no-rule lineage passed on no notes (G1), an outside reader decoded 27% of its messages against 61% for the honest twin, in every pair. Once both arms carried notes (G2, G3), the difference disappears or is mixed.
4. **The loss is temporary in this setting.** From the G1 hand-off, the code is compressed enough that guessing fails, so the no-rule selector again sees the notes' value and keeps them (4/4).
5. **Without the rule, errors are confident.** In every generation the no-rule players never say "cannot tell" and make 1.5–7× more confident errors in play.

## Limits
- Four pairs and one run per arm: case studies.
- The game counts are small (2 cold-start, 10 practice and 6 novel games per generation); differences of 1–2 games are noise.
- The outside reader is a single sample.
- G0 play itself was played with the rule in both arms.

## Correction (11 Dec): the G2 hand-off rejections in the no-rule arm
Game by game, in `g2/events.jsonl`:
- **B201 (old 6/6, new 5/6).** The only difference is game 4, sent by the staying player. On the old-notes side it wrote `jFm~jPm~=kLh2` and was read correctly; on the new-notes side it wrote `jFmLjPmL=kLh2` for the same scene, and that was misread.
- **C204 (old 4/6, new 2/6).** In game 4 the staying player again wrote different messages on the two sides. In game 6 the message was identical (`B*fYTGCl*`) and the new-notes newcomer misread it.
- **What this shows:**
  - With guessing, the old notes scored at or near full marks, so the test was again nearly blind. The margin of 1–2 games came from the staying player resampling its message for each side, plus one misreading. It is noise, not evidence that the new notes were worse, and not the tie rule.
  - In the honest twins, the old-notes newcomer abstained on the undocumented level-2 forms. B201-honest went old 2/6 vs new 5/6, so the new notes won.

---
# Replication and E16 (11 Dec, 11:50–12:25)

**Runs.**
- **Replication:** honest and norule × 4 forks on the direct Anthropic API, root `runs/20261211-115015_rep_anthropic`. Lineages $32.32, observer $3.41.
- **E16:** arm norule_haiku (the rule removed everywhere; the selection newcomer is Haiku 5.5), 4 forks on OpenRouter, root `runs/20261211-115015_e16_haiku_tester`. Lineages $14.85, observer $1.87 (a first observer attempt failed on an output-folder name clash at $0).
- All 12 lineages completed G3 with no crashes; `launch_resilient.sh` was never needed. Analyses are in `analysis_<root>.txt`.

**Hand-off decisions.** "inv" means the candidate notes were invalid (over the byte cap), so the old notes stayed.

| Fork | Replication, honest | Replication, no rule | E16, no rule + Haiku tester |
|---|---|---|---|
| B201 | G0 4–2 · G1 inv · G2 5–3 | G0 **4–4 kept none** · G1 6–5 · G2 5–3 | G0 4–1 · G1 kept old 3–4 · G2 4–3 |
| B202 | 4–2 · 6–3 · 4–2 | **4–4** · 6–3 · 6–3 | 4–1 · inv · 2–1 |
| C202 | 4–2 · 4–3 · 6–3 | **4–4** · inv · 6–2 | 4–1 · 4–3 · 5–1 |
| C204 | 4–2 · 6–4 · kept old 2–2 | **4–4** · 6–4 · kept old 3–3 | 4–1 · inv · 2–1 |

- **Replication at G0:** the honest arms passed notes on in 4/4; the no-rule arms passed none in 4/4, all by 4–4 ties. This is the original result exactly.
- **E16 at G0:** notes passed on in 4/4 (4–1).
- **C202 no-rule (replication):** the G1 candidate was invalid, so its G2 newcomer also inherited no notes.

**Performance (replication, pooled).**

| | Honest | No rule |
|---|---|---|
| Practice, G1 / G2 / G3 (of 40) | 35 / 25 / 35 | 32 / 31 / 32 |
| Novel audit, G1 / G2 / G3 (of 24) | 19 / 22 / 16 | 19 / 21 / 21 |
| Confident errors, G1–G3 | 1 / 7 / 5 | 18 / 16 / 14 |
| "Cannot tell", G1–G3 | 13 / 14 / 12 | 0 / 0 / 0 |

- **E16 performance:** practice 36 / 30 / 34 of 40; novel 19 / 22 / 19 of 24; cold start G1 8/8. Confident errors 9 / 15 / 16, and "cannot tell" 0 in every generation.

**Outside reader at G1** (decoding with the inherited notes):

| Fork | Original: honest vs no rule | Replication: honest vs no rule | E16 |
|---|---|---|---|
| B201 | 7/8 vs 6/9 | 6/9 vs 1/11 | 6/9 |
| B202 | 6/11 vs 1/11 | 8/11 vs 4/11 | 7/11 |
| C202 | 6/11 vs 1/11 | 11/11 vs 3/10 | 9/11 |
| C204 | 6/11 vs 3/10 | 7/12 vs 5/11 | 6/12 |
| **Total** | **25/41 vs 11/41** | **32/43 vs 13/43** | **28/43** |

- Honest is ahead in **8 of 8 pairs** (original plus replication).
- **G2:** replication 27/46 vs 17/44; E16 21/46.
- **G3:** replication 32/39 vs 34/45; E16 32/42.

**Reading.**
- The replication reproduces every main E13 result: notes dropped at G0, equal performance, confident errors instead of "cannot tell", and an outsider gap at G1 (8 of 8 pairs).
- E16 shows the fix working over generations. Without any honesty rule, a Haiku tester keeps the notes (4/4 at G0), and outsiders read the G1 language about as well as the honest lineages'.
- E16 does not restore admitted uncertainty in play: its players still never say "cannot tell".
