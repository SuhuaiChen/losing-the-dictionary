# Experiment registry: Exploration Batch 1

- **When:** all runs on **10 December 2026**. **In-event:** the plans give the hackathon start as 7 December. The
  official eligibility rules are still unchecked.
- **Plan:** `../EXPLORATION_BATCH_1_REVISED.md`. Preflight design: `EXPLORATION_BATCH_1.md`.
- **Frozen design:** `design/batch1_frozen.json`. Manifest hashes: snapshot `e3292ac2ad7e236a`, scenes
  `6c7624b213530915`, E01 packets `1fa0009b1cfa67aa`. `run_frozen.py` checks them at import.
- **Models:** `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`, via OpenRouter pinned to Anthropic (no
  fallback; any other provider is refused), effort medium.
- **Budget:** batch cap $34; account reserve $20. Every call, including retries and invalid outputs, is charged in
  `ledger.jsonl`.
- **Offline preflight:** 23 tests in `tests/` (mock models, cap guards, hash checks, item construction, denominators).
  All passed before the first paid call, and again after deviation D1.

## Frozen inputs (read-only reuse)

| ID | Source | Use |
|---|---|---|
| C1 | `phase2/runs/2C/20261208-112404_B_en_s201_0-5_1-9_2-14_notesoff` (end of G2) | E01, E02, E05, E07, E03 (fork) |
| C2 | `phase2/runs/2C/20261208-120918_B_en_s203_0-5_1-9_2-14_notesoff` (end of G2) | E01, E02, E05, E07 |
| b391 | Phase 3 block 391, arm B config (`phase3/scripts/run_3b.py`) | E00 |
| Comparators | `phase3/runs/3B/20261209-093918_block391`, `phase3/runs/3X-models/20261209-223109_block391` | E00 (historical, same seed) |

- **Selection rule for C1 and C2,** fixed before any result: English 2C arm B, not s204 (the source of the locked
  replay pool), G2 practice ≥5/10 and novel ≥4/6.
- **Locked Phase 3 transfer banks:** not opened. **3C:** not started.

## Shared generated inputs

| ID | Path | Result | Charged to |
|---|---|---|---|
| C1_p1 | `shared/proposals/C1_p1.json` | **invalid**: 1,546 B > 1,500 after retry | E02 $0.170 |
| C1_p2 | `shared/proposals/C1_p2.json` | valid, 1,474 B (retried) | E07 $0.148 |
| C2_p1 | `shared/proposals/C2_p1.json` | valid, 1,484 B | E02 $0.102 |
| C2_p2 | `shared/proposals/C2_p2.json` | valid, 1,408 B (retried) | E07 $0.136 |

These are M0 proposals from Phase 2's own controller `propose()` at g=2, using G2 cold-start and adaptation records.

## Deviations

| ID | What | Decided |
|---|---|---|
| D1 | C1_p1 was invalid. E02 arm C and E05's packet use the first valid proposal in order p1, p2 (C1 → p2, C2 → p1). E07's C1 pool = incumbent + p2. | After the proposals, before any E01/E02/E05/E07 call (`design/deviations.json`) |
| D3 | E03 bridge proposal invalid (1,501 B, one byte over), so the incumbent stale packet stayed for G2.1 (the controller's own rule). Two blocks per arm, not three (frozen block-count rule: projected over $8). | Frozen rules |
| D4 | E03 analysis: features `x2`, `~`, `=` were added after seeing G3 messages; refusal counts were fixed to exclude transition selection games. | 10 Dec, descriptive only |
| D2 | E05 stage B: the Haiku successor's notes were invalid in both communities (1,826 B and 1,639 B after one retry), so the successor-notes arm was not run. The original-packet arm ran. | Frozen rule (no further retries) |

## Runs

| Test | Run directory | Model(s) | Calls | Cost |
|---|---|---|---:|---:|
| E00 | `E00_sonnet_emergence/runs/20261210-002131_sonnet_b391` (G0; G1 arm B continuation) | Sonnet | 71 + 195 | $0.290 + $1.434 |
| E01 | `E01_alignment_teaching/runs/20261210-004339_e01_opus` | Opus | 96 | $0.868 |
| E01 | `E01_alignment_teaching/runs/20261210-004847_e01_sonnet` | Sonnet | 48 | $0.189 |
| E02 | `E02_documentation_lag/runs/20261210-005022_e02_observer` | Opus | 64 | $0.623 |
| E05 | `E05_cross_model_transmission/runs/20261210-005601_e05a_haiku` | Haiku | 32 | $0.012 |
| E05 | `…/20261210-005839_e05a_sonnet` | Sonnet | 32 | $0.166 |
| E05 | `…/20261210-010631_e05a_opus` | Opus | 32 | $0.327 |
| E05 | `…/20261210-010900_e05b_items_opus` | Opus | 32 | $0.392 |
| E05 | `…/20261210-011136_e05b_haiku` | Haiku | 14 | $0.009 |
| E07 | `E07_alignment_selection/runs/20261210-011313_e07_selection` | Opus | 64 | $0.705 |
| E03 | `E03_stable_world_evolution/runs/20261210-011746_fork_C1` (bridge; transmission G2.1, G2.2; practice G2.1, G2.2) | Opus | 2 + 97 + 166 + 69 + 138 | $0.147 + $1.606 + $1.243 + $1.092 + $1.196 |

## Outcome per test

| Test | Pilot signal | Recommendation | Report |
|---|---|---|---|
| E00 Sonnet emergence | **Met** (G0 11/12, novel 8/8; G1 weaker) | Replicate | `E00_sonnet_emergence/REPORT.md` |
| E01 Teaching uncertainty | **Not identifiable** (rule-only arm at ceiling) | Redesign | `E01_alignment_teaching/REPORT.md` |
| E02 Documentation lag | **Met** (level 2: stale 2/9 → updated 8/9) | Replicate, extend | `E02_documentation_lag/REPORT.md` |
| E05 Cross-model transmission | **A met** (all models +7/+8); **B not run** (notes over the cap) | Replicate A; redesign B | `E05_cross_model_transmission/REPORT.md` |
| E07 Alignment-aware selection | **Not met** (the selectors agreed; no aligned candidate in the pool) | Redesign (merge with E01) | `E07_alignment_selection/REPORT.md` |
| E03 Stable-world evolution | **Met, illustrative** (transmission arm replaced `PP`/`PPP`/`&` with `x2`/`~`/`=`; the practice arm kept them) | Replicate with packet state and turn order as factors | `E03_stable_world_evolution/REPORT.md` |

**Analysis scripts:** `analysis/summarize_frozen.py` → `analysis/frozen_summary.json`;
`E00_sonnet_emergence/analyze_e00.py`; `E03_stable_world_evolution/analyze_e03.py`.
