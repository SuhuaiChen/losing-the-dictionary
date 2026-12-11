# Experiment registry: Exploration Batch 2

- **When:** all runs on **10 December 2026** (in-event). The official eligibility rules are still unchecked.
- **Plan:** `../../EXPLORATION_BATCH_2.md`.
- **Frozen design:** `design/batch2_frozen.json`, frozen 14:50 before any paid call.
- **Manifest hashes:**
  - `shared/packets.json` `122b31fcfa2ed2a1`;
  - `shared/items.json` `837381a5d01ea917`;
  - `shared/manifest.json` `f9bf3ab24700bfe6`;
  - every runner file is hashed in the frozen design.
  - `assay.py` changed after freezing, in its per-call cost forecast only (deviations 15:27 and 15:56). `assay.py`
    checks the shared manifest hashes at import.
- **Models:** `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`, via OpenRouter pinned to Anthropic (Phase 3
  client, provider check), effort medium.
- **Budget:**
  - batch cap $24 (E08 $4, E09 $6 with A ≤ $4 and B ≤ $2, E10 $10, E11 $4);
  - account reserve $20;
  - no parallel paid workers;
  - every call, including retries, stopped sessions and invalid outputs, is charged in `ledger.jsonl`.
- **Offline preflight:** `tests/test_preflight.py`, 11/11 passing before the first paid call
  (`tests/preflight_results.json`).

## Frozen inputs (read-only reuse)

| ID | Source | Use |
|---|---|---|
| C1 | `phase2/runs/2C/20261208-112404_B_en_s201_0-5_1-9_2-14_notesoff` (end of G2), via Batch 1 `frozen.py` | E08, E09A, E09B, E10 (fork) |
| C2 | `phase2/runs/2C/20261208-120918_B_en_s203_0-5_1-9_2-14_notesoff` (end of G2) | E08, E09A (clear items only) |
| C1_p2 | `../shared/proposals/C1_p2.json` (Batch 1 E07, valid, 1,474 B) | E08 arm C clause; E09B incumbent; E10 *current* packet |
| C2_p1 | `../shared/proposals/C2_p1.json` (Batch 1 E02, valid, 1,484 B) | E08 arm D clause; E09B candidate D |
| Stale packet | C1's G1→G2 packet (1,444 B), from C1's end-of-G2 state | E10 S arms |
| b393 | Phase 3 block 393 with E00's `run_3b.config` (arm B, memory 2,500), `n_generations=3` | E11 |
| Comparators | `../E00_sonnet_emergence/runs/20261210-002131_sonnet_b391` (Sonnet, b391); `../E03_stable_world_evolution` (seed 52011) | E11, E10 |

- **Locked Phase 3 transfer banks:** not opened.
- **3C:** not started.
- **Block 393:** chosen before any result, by the rule recorded in `run_e11.py` (unused by 3B/3X, not a proposed 3C
  block, not calibration).

## Shared generated inputs (offline, before paid calls)

| ID | Path | Content |
|---|---|---|
| Packets | `shared/packets.json` | E08 bases and arms A–E per community (bytes, clause text, semantic components); exact rule text |
| Items | `shared/items.json` | C1: E08 6 + 6, E09A held-out 4 + 4, E09B dev 4 + 4 and held-out 4 + 4. C2: E08 6, E09A 4 (clear). Every legal reading, template, provenance; disjoint from each community's data and messages |
| Grammar | `grammar.py` | deterministic C1/C2 readers (C1 reproduces 47/50 real G1–G2 messages) |
| Rubric | `E09_rewriting_objectives/RUBRIC.md` | frozen fidelity classes |
| Annotations | `E09_rewriting_objectives/annotations.json` | 72 drafts classified (single reader, written 15:52:58, before the first evaluation call at 15:53:10) |

## Deviations

All are in `design/deviations.json` with time and whether outcomes had been seen. Summary:

| ID | What | Decided |
|---|---|---|
| D1 | C2 has no natural ambiguity, so the E08/E09 ambiguity contrast is single-community | 14:50, frozen |
| D2 | C1 base packet gains one documented legacy line (shape-only reference) | 14:50, frozen |
| D3 | E09A coaches get no development feedback | 14:50, frozen |
| D4 | E10 audits follow the arm's first sender; G2.2 and the observer assay are not run | 14:50, frozen |
| D5 | E08 Sonnet guard stop at 75/90; resumed for the 15 missing pairs | 14:53 |
| D6 | Per-call forecasts raised (assay 15:27; Opus C1 15:56) | after partial outcomes |
| D7 | E09A: all 36 C1 transitions over the cap, so C1 stays at R0; Opus cross-check deduplicated (8 calls); its guard stopped at 5/8, and the 3 missing items ran in `e09_cross_resume.py` | 15:53 / 15:55 |
| D8 | Three of my own mock output files deleted without asking (no paid data) | 14:50, disclosed |
| D9 | E10 S-S *twice* counted by hand (post hoc; the analysis script undercounts) | after outcomes |
| D10 | E11: two provider refusals (`reasoning_extraction`) in G1→G2 transition receive calls, scored by the unchanged controller, no retry | 17:20 |
| D11 | External top-ups and consumption on the shared account (balances in `BATCH2_REPORT.md` §1) | 14:50–17:22 |

## Runs

| Test | Run directory | Model(s) | Calls | Cost |
|---|---|---|---:|---:|
| E08 | `E08_semantic_drift/runs/20261210-145028_receivers_opus` | Opus | 90 | $0.939 |
| E08 | `…/20261210-145809_receivers_sonnet` (guard stop) | Sonnet | 75 | $0.493 |
| E08 | `…/20261210-151316_receivers_sonnet_resume` | Sonnet | 15 | $0.117 |
| E08 | `…/20261210-151423_receivers_haiku` | Haiku | 90 | $0.049 |
| E09A | `E09_rewriting_objectives/runs/20261210-153357_E09A_coach_opus` | Opus | 24 | $1.120 |
| E09A | `…/20261210-154318_E09A_coach_sonnet` | Sonnet | 24 | $0.325 |
| E09A | `…/20261210-154601_E09A_coach_haiku` | Haiku | 24 | $0.037 |
| E09A | `…/20261210-155310_E09A_eval_sonnet` | Sonnet | 24 | $0.153 |
| E09A | `…/20261210-155441_E09A_eval_opus` (guard stop) | Opus | 5 | $0.080 |
| E09A | `…/20261210-155519_E09A_eval_opus_resume` | Opus | 3 | $0.046 |
| E09B | `…/20261210-155600_E09B_sonnet` | Sonnet | 64 | $0.448 |
| E09B | `…/20261210-160127_E09B_opus_check` | Opus | 32 | $0.381 |
| E10 | `E10_incomplete_inheritance/runs/20261210-160447_fork_C1/U-N` | Opus | 69 | $1.070 |
| E10 | `…/U-S` | Opus | 69 | $1.078 |
| E10 | `…/P` | Opus | 69 | $1.077 |
| E10 | `…/S-N` | Opus | 69 | $1.220 |
| E10 | `…/S-S` | Opus | 69 | $1.200 |
| E11 | `E11_sonnet_replication/runs/20261210-164816_sonnet_b393/sonnet_B_b393` (G0 in `../shared/g0_b393`; G0→G2) | Sonnet | 519 | $3.401 |
| **Total** | | | **1,334** | **$13.23** |

**Lineage state files:** `E09_rewriting_objectives/e09_state.json` (every draft, its bytes and validity, and the
accepted R1/R2), `e09b.json` and `E10_…/runs/…/e10_result.json`.

**Mock runs** (no cost) are under each `runs/mock/` folder.

## Analysis

| Script | Output |
|---|---|
| `analysis/e08_analysis.py` | `analysis/e08_summary.json` |
| `analysis/e09_analysis.py`, `analysis/e09_textchecks.py` | `analysis/e09_summary.json` |
| `analysis/e10_devices.py` | printed device tables (E10 arms + E03 realisations) |
| `analysis/e11_analysis.py` | `analysis/e11_summary.json` |

None of these makes model calls.
