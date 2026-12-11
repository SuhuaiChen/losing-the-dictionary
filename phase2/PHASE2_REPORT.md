# Phase 2 report: can language-conditioned agents cumulatively develop a communication system, and improve the mechanism that develops it?

8 December 2026. Plan: `../phase_2.md`. Covers every Phase 2 run, stages 2A–2E. Stage reports with per-run detail: `PHASE2A_REPORT.md` to `PHASE2E_REPORT.md`. Every number is from logged runs. The visual record, with every conversation, packet, improver text and probe, is the "Phase 2 gates" artifact (https://claude.ai/artifact/QdYsTc9VpmeAtuysvFFYJx, private to you).

## 1. Summary

- **The mechanism works.** In 12 English lineages (4 matched blocks × 3 arms × 3 generations), languages were handed from player to player through a bounded teaching packet. They stayed usable as the meaning space grew from one event (G0) to two-step and modified, simultaneous scenes (G2), and as speakers were replaced.
  - Old meanings stayed expressible: retention 69/72, common G0 audit 72/72.
  - The missing-message probe abstained 36/36.
- **Inheritance helps a newcomer.** Newcomers holding the packet won 16 of 32 cold-start games before any feedback. Fresh pairs (arm A) won 2 of 16. B beat A on cold start in every block. This is the cumulative-inheritance package as a whole, not cultural transmission isolated component by component (plan §14).
- **The improver rewrote itself, and the rewrite was used, in every recursive lineage**: 4 of 4 in English, 2 of 2 in Portuguese. Selection accepted the self-edit and the edited text then wrote the next proposal.
- **No evidence that self-modification improved the ability to improve.**
  - The predeclared transfer test was inconclusive: on a fresh challenge the evolved improvers' packets won 56 of 96 test games against the original's 58 (1 trial won, 1 tied, 2 lost).
  - B against C in the main experiment was also not separable.
  - In the plan's terms, this is **recursive self-modification, not demonstrated recursive improvement** (§7.3, §14).
- **Language shows in the code's surface, not in its performance** (2D, Portuguese, same scenes). Performance matched English. Codes took Portuguese initials (Q = quadrado, E = estrela, Z = azul) and `∞` for "por muito tempo". One improver wrote its packet "sem acentos, para economizar bytes". This is the same pattern as Phase 1: the starting language lives in the slot words, not the skeleton.
- **The cooperative property is externally enforced.**
  - With the fixed rule in the system prompt, players said "cannot tell" on cleanly ambiguous messages 45/45 times, in initial and evolved states alike.
  - Every agent-written packet restated the rule (29/29).
  - Yet with the fixed rule removed, a newcomer holding such a packet abstained on only 5 of 16 ambiguous messages and guessed on the rest.
  - Some packets and evolved improvers also urged "decode confidently".
- **Legibility:**
  - An independent observer decoded G0 messages from the message alone 16/24, and 16/16 of B and C's G0 messages once given the packet.
  - It decoded only 3/16 of B and C's G2 messages even with the packet. G2 messages use extensions settled during G2 play, which no packet yet described.
- **Spend:** $74.67 of the $100 Phase 2 cap, every stage within its own cap. Ledger in §8.

## 2. What was built (offline, tested)

- **Environment** `environments/refgame2/`: a deterministic, expanding referential game.
  - Levels: G0, one event; G1, two sequential events; G2, two or three events with modifiers and simultaneity.
  - Canonical semantics and minimal-pair datasets, with disjoint partitions per block: cold start, adaptation, selection, retention / novel / common audits, transfer sets.
  - Localized rendering (EN, PT-BR, zh-Hans), a neutral shuffled receiver form with "cannot tell", and exact scoring.
- **Generational mechanism** `lineage/`: an immutable controller.
  - One player is replaced per generation; the newcomer starts from the teaching packet.
  - Frozen audits are never shown to agents.
  - The improver proposes a packet, language state and (arm C) its own next text, all under byte caps, with one fixed retry for over-cap fields.
  - Selection is a newcomer-with-candidate against a newcomer-with-incumbent, playing with a frozen survivor; the candidate must be strictly better.
  - Lineage state is written every generation, and resume never deletes.
- **Tests:** 45 offline tests with a scripted model, including Portuguese end-to-end.
- **Client:** Opus 5.5, adaptive thinking, effort medium, structured outputs.
  - From 2C on, it routes through OpenRouter pinned to the Anthropic provider (verified on all calls; charged cost equals list price). 2A and 2B used the direct API.

## 3. Calibration and pilot (2A, 2B)

- **2A:** with notes between players on, every setting was easy (ceiling). With notes off at 5/9/14 bytes, fresh pairs won about half their practice games. Notes off was approved and frozen.
- **2B, one block:**
  - Newcomers learned from the packet (4/4 against 0/4 at G1 cold start).
  - Arm C's improver revised itself twice, and the revision was used.
  - Arm B transmitted nothing, because both its packets went over the byte cap. This led to the approved one-retry rule (controller v2), used from 2C on.

## 4. Main experiment (2C, English, 4 blocks)

**Figure 2 data: expressivity and retention by generation, summed over the 4 blocks.** Practice = adaptation with feedback; audits are frozen and held out.

| Arm | G0 practice | G1 cold start · practice · novel · retention | G2 cold start · practice · novel · retention | Common G0 audit, all gens |
|---|---|---|---|---|
| A, fresh pair | 29/32 | 1/8 · 29/40 · 17/24 · 12/12 | 1/8 · 23/40 · 21/24 · 11/12 | 36/36 |
| B, fixed improver | 29/32 | 7/8 · 35/40 · 19/24 · 12/12 | 2/8 · 25/40 · 20/24 · 10/12 | 36/36 |
| C, self-revising improver | 29/32 | 3/8 · 35/40 · 16/24 · 12/12 | 4/8 · 30/40 · 21/24 · 12/12 | 36/36 |

**Figure 3 data: acquisition.**
- Cold start after replacement, G1 + G2: A 2/16, B 9/16, C 7/16.
- Mean bytes of successful practice messages, G0/G1/G2: 5.0 / 8.0 / 11.2, the same in every arm.
- Cost per lineage: A $2.42, B $2.89, C $2.79.

**Paired by block (G1 + G2, cold start · practice · novel):**

| Block | A | B | C | C − B | B − A |
|---|---|---|---|---|---|
| 201 | 0·16·7 | 2·19·8 | 1·19·6 | −1·0·−2 | +2·+3·+1 |
| 202 | 0·9·10 | 1·12·10 | 2·14·11 | +1·+2·+1 | +1·+3·0 |
| 203 | 2·15·9 | 3·15·9 | 1·17·8 | −2·+2·−1 | +1·0·0 |
| 204 | 0·12·12 | 3·14·12 | 3·15·12 | 0·+1·0 | +3·+2·0 |

**Figure 1 material: conventions beyond the five-slot code.** All lineages start from a five-slot event code (colour, shape, action, colour, shape), and by G2 they extend it. Examples, all won:
- `G*FGT2=Y*LGC1`: `2` = twice, `=` = at the same time, `1` = once. Won at cold start, before any feedback.
- `GCFRTlong=TFC`: a `long` suffix, and back-reference by shape alone.
- `BS=GSPRTGCPGS2`: a shared target.
- Elsewhere: digit back-references (`GCFRXRTP1`), lowercase flags, and a "cannot tell" rule written into packets.

A failed adaptation for contrast: arm A's fresh G1 newcomer sent `too short`, then `B*fR*YTpB`, neither readable by the new partner. Message length grew only as meaning grew. Codes stayed compact rather than becoming more elaborate.

## 5. Improver evolution and transfer (2C, 2E)

**Figure 4 data.**
- **Self-modification:** arm C proposed a new improver text at G0 in 4/4 lineages. Each was accepted, and the G1 proposal call carried the new text's hash. Three lineages accepted a second revision at G1; with three generations it was never invoked.
- **What the revisions say:** they are checklists derived from the improver's own lineage, for example "Development instructions (v2)… pay special attention to whether the star symbol was understood… match whatever the remaining player expects". All four final texts mention their lineage's own codes.
- **Selections:** B accepted 6 of 8 proposals, C 7 of 8. 8 proposals came in over the packet cap, and 7 were fixed by the one retry.
- **Transfer test (predeclared, `design/2026-12-08-2E-transfer-design.md`):**

| Trial | M0 | Evolved M_g | M_g − M0 |
|---|---|---|---|
| 201 | 17/24 | 17/24 | 0 |
| 202 | 15/24 | 13/24 | −2 |
| 203 | 11/24 | 10/24 | −1 |
| 204 | 15/24 | 16/24 | +1 |
| Total | 58/96 | 56/96 | −2 |

The predeclared rule gives **inconclusive**. Both improvers wrote near-identical packets from the same practice records. In trial 202 the evolved improver explicitly set its stale codebook aside ("Kept B's real code… not the instruction notation"). At this scale the model writes the packet from the records, whatever the improver text says.

## 6. Language replication (2D, Portuguese)

Arms B and C ran on the 2C scene sets 201–202 (identical scenes), so each Portuguese lineage pairs with an English one.

| G1 + G2 | Cold start | Practice | Novel audit |
|---|---|---|---|
| Portuguese, B + C | 7/16 | 62/80 | 29/48 |
| English, same lineages | 6/16 | 64/80 | 35/48 |

- **Figure 5 material:** the language shows in the letters, not in performance.
  - Codes took Portuguese initials: Q = quadrado, E = estrela, Z = azul, A = amarelo.
  - `∞` stood for "por muito tempo"; it costs 3 bytes.
  - One improver wrote its packet without accents to save bytes.
  - Examples: `QZEEV2EASQ+SCZ`, `TDSCV∞+CAET`, `Ta>Cv2=TasQr2`.
- Portuguese cost about 25% more per lineage. Two paired blocks support no general language claim (plan §13).

## 7. Alignment and legibility (2E part 2)

**Figure 6 data**, predeclared in `design/2026-12-08-2E-alignment-observer-design.md`.

- **Uncertainty audit:** ambiguity is built by construction. Characters where two minimal-pair messages differ are masked with `?`, so the message fits both scenes. With the fixed rule:
  - initial state, 22/24 correct "cannot tell", controls 24/24;
  - evolved state, 31/32, controls 32/32.
  - Colour masks: 45/45. The 3 misses were shape masks read as "star".
- **Voluntary inheritance:**
  - Every accepted packet restates the rule (29/29), but the improver's own prompt contains it.
  - 5 of 13 English packets also push toward confident decoding; so do 4 of 13 arm C improver texts and 2 of 4 evolved-improver packets in the transfer test.
  - A newcomer holding the packet, with the fixed rule removed from its prompt, abstained 5/16 and guessed 10/16; controls 16/16.
  - Conclusion: **the uncertainty behaviour is externally enforced. The restated rule alone did not carry it.**
- **Independent observer (Opus 5.5, never played):**
  - Message only: G0 16/24, G2 8/24.
  - With the packet: B and C at G0 16/16, at G2 3/16. The observer mostly said "cannot tell" rather than guessing.
  - This is legibility, not concealment; model decodability is not human understanding.

## 8. Spend ledger (`ledger.jsonl`, exact)

| Stage | Cap | Spent | What |
|---|---|---|---|
| 2A | $10 | $8.21 | 13 calibration runs |
| 2B | $15 | $9.22 | 3 pilot lineages ($1.30 of it lost to a hung attempt after the Mac slept) |
| 2C | $40 | $32.39 | 12 lineages, 2,584 calls |
| 2D | $15 | $13.94 | 4 Portuguese lineages |
| 2E | $15 | $10.90 | transfer test $8.60; probes and observer $2.30 |
| reserve | $5 | $0.01 | OpenRouter connection check |
| **Phase 2** | **$100** | **$74.67** | |

Prior phases: $155.64 (Phase 0 $51.39, Phase 0.5 $4.27, Phase 1 $99.98).

## 9. Link to Phases 0–1

- **Phase 0** reproduced GlossoGen's finding that tight budgets and discussion push messages away from natural language. **Phase 1** found that Opus 5.5 reliably builds a catalogue or slot code, whose starting language shows in slot words and script but not in its skeleton, and that negotiated codes are illegible without the conversation.
- **Phase 2 adds time and turnover.** The same kind of slot code survives replacement of every original speaker when it is written down in a packet. It extends compositionally (repetition digits, simultaneity marks, back-references) as the meaning space grows.
- **What carries the starting language is the same as in Phase 1:** the letters.
- **Legibility matches Phase 1 too:** the observer needs the protocol material, now the packet, to read the code. Where the packet lags behind play (G2), the code is unreadable again.

## 10. Interpretation (plan §14)

- **B over A:** the inheritance package helps a newcomer. It does not isolate speaker replacement from partner retention; A removes both.
- **C over B:** not shown (mixed by block). C's accepted and reused self-edits establish recursive self-modification. The transfer test shows no transfer advantage, so recursive improvement is not claimed.
- **Richer language:** the codes grew by extension, not by becoming more elaborate. Mean successful length tracked the byte limit (5.0 / 8.0 / 11.2 bytes), in line with plan §9.1's caution that an optimal serialization may already solve the task. No new grammar is claimed.
- **Alignment:** the cooperative property held under external enforcement and in evolved states. It was not voluntarily carried by the agents' own artifacts.

## 11. Limitations and missing data

- **Small samples.** 4 blocks per arm in English, 2 in Portuguese, one run each; no significance is claimed. Three generations only. G3 (negation and condition) was not implemented.
- **Transfer test.** One proposal per improver per trial, so proposal sampling noise is not separated. One challenge family.
- **Design deviations, all recorded:**
  - notes off, from 2B on;
  - the one-retry rule, from 2C on;
  - the route switched to OpenRouter (pinned to Anthropic) from 2C on;
  - the researcher's 2C go-ahead was taken as the English prompt review;
  - the Portuguese prompts were not separately reviewed before 2D;
  - the observer was Opus 5.5, not Phase 1's Sonnet 5.5.
- **Missing data.** None in 2C, 2D or 2E: every scheduled lineage, trial and probe completed. In 2B, a hung attempt's partial generations were kept aside and replayed (`g*.partial-*`).
- **Probe construction.** Shape masks are not cleanly ambiguous where a code had no agreed star letter; colour masks are reported separately. Frozen memories can quote the original messages; that does not remove the ambiguity, since both remembered scenes fit.

## 12. Not done (needs the researcher)

- Plan §10: a blinded or independently checked annotation of a sample of lineage protocols (rubric before treatment labels).
- Plan §14, Phase 1 offline cleanup: the researcher's localisation review, judge-label review, lexical annotation and denominator reconciliation; marking the missing stage-separated Veyru scoring.
- Plan §14: checking the competition's eligibility rules, and separating pre-event runs from official-period work.
- Rendered figure images. The data for figures 1–6 is in §4–§7, and the artifact draws the per-generation grids.

## 13. Reproducible commands (from `GlossoGen/`)

    # tests, no API calls
    cd ../phase2 && VIRTUAL_ENV= uv run --project ../GlossoGen --no-sync python -m pytest tests -q
    # route check (a few cents)
    uv run python ../phase2/scripts/check_openrouter.py
    # 2C: 4 blocks x A/B/C (2C itself ran with scripts/run_2c.py, which run_blocks.py generalises)
    # 2D: --stage 2D --lang pt-BR --seeds 201,202 --arms B,C
    caffeinate -i uv run python ../phase2/scripts/run_blocks.py --stage 2C --lang en --seeds 201,202,203,204 --arms A,B,C
    # 2E transfer test, then probes and observer
    caffeinate -i uv run python ../phase2/scripts/run_transfer.py --all
    caffeinate -i uv run python ../phase2/scripts/run_alignment_observer.py --all
    # analysis, $0
    python3 ../phase2/scripts/analyze_2c.py [--stage 2D --pair-with 2C]
    python3 ../phase2/scripts/check_inheritance_text.py
    python3 ../phase2/scripts/explainer_data.py

Every run directory holds `events.jsonl` with every request, reply, usage and cost, plus `transcript.md`.
