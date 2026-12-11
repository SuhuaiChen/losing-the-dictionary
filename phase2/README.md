# Phase 2: recursive cultural evolution of AI language

The protocol is in `../phase_2.md`.

**Status (8 December 2026):** stages 2A–2E are run. The integrated report is `PHASE2_REPORT.md`; the stage reports are `PHASE2A_REPORT.md` to `PHASE2E_REPORT.md`; spend is in `ledger.jsonl` ($74.67 of $100).

## Layout

| Path | What |
|---|---|
| `LITERATURE_REVIEW.md` | Three papers plus GlossoGen §4.4; the design table; discrepancies with the plan |
| `literature/*_notes.md` | Notes on each paper, with page references for every claim |
| `design/2026-12-08-phase2-design.md` | Proposed design: decisions made, parameters to calibrate, cost model, open questions |
| `design/prompt_samples_{en,pt-BR}.md` | Every distinct prompt, rendered from a scripted lineage, for review |
| `environments/refgame2/` | Scenes (G0–G2), canonical semantics, datasets and splits, localized rendering, receiver form, scoring |
| `prompts/texts.py` | Player wrapper, episode texts, improver wrapper, initial improver M0 (EN, PT-BR) |
| `lineage/` | Client (Opus 5.5, plus a mock), episode play, the immutable generation controller |
| `scripts/ledger.py` | Stage caps 2A–2E plus a reserve; $100 phase cap |
| `scripts/calibrate_2a.py` | Gate 2A competence and pressure checks (`--mock` for an offline dry run) |
| `scripts/render_prompts.py` | Regenerates the prompt samples |
| `tests/` | Offline tests: environment and generation mechanism, using a scripted model |
| `runs/` | Run directories: `calibration/`, and later `<block>/<arm>/g*/` |

## Commands

Tests (no API calls):

    cd phase2 && VIRTUAL_ENV= uv run --project ../GlossoGen --no-sync python -m pytest tests -q

Prompt samples (no API calls):

    cd phase2 && VIRTUAL_ENV= uv run --project ../GlossoGen --no-sync python scripts/render_prompts.py

2A checks (paid, ledger stage 2A, run from `GlossoGen/` for the SDK and its `.env`):

    VIRTUAL_ENV= uv run --no-sync python ../phase2/scripts/calibrate_2a.py competence --lang en --n 6 --budget 600 --max-usd 1.5
    VIRTUAL_ENV= uv run --no-sync python ../phase2/scripts/calibrate_2a.py pressure --lang en --level 2 --budgets 0:12,1:24,2:36 --max-usd 1.5

## Rules carried over

- Historical runs, the Phase 0, 0.5 and 1 code, and upstream GlossoGen are never edited.
- The papers, our hypotheses and any suggested linguistic forms never enter an agent's context.
- No model translates or repairs agent messages.
- Every paid call goes into `ledger.jsonl`.
