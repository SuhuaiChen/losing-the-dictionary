# Exploration batch 1: preflight design (frozen 2026-12-10, before any paid call)

The protocol is `../EXPLORATION_BATCH_1_REVISED.md`. This file records how it was implemented, with the
choices the protocol left open. The machine-readable versions are in `design/`:
- `batch1_frozen.json`: settings and decision rules;
- `snapshot_manifest.json`: selection and hashes;
- `scene_manifest.json`: every probe and test message;
- `e01_packets.json`;
- `cost_forecast.json`.

The runners refuse to start if any frozen file's hash has changed.

**Approval:** approved by the researcher for Opus 5.5, Sonnet 5.5 and Haiku 5.5, with a hard total spending cap of $34 (2026-12-10).

**Balance before the batch:** account $209.37, key headroom $144.24. The reserve of $20 is enforced before every
paid session.

## Shared choices

| Item | Choice | Why |
|---|---|---|
| Communities | **C1** = 2C B s201, **C2** = 2C B s203 (English, arm B) | The only lineages meeting all criteria (below) |
| Excluded | arm A: fresh pairs, no packet; arm C: self-edited coach text; s204: source of Phase 3's locked final replay pool; B s202: G2 practice 3/10 | Selection made before any new outcome |
| Snapshot | End of G2: frozen memories, the packet the G2 newcomer inherited ("stale"), G2 records and audit | Hashes in `snapshot_manifest.json` |
| Code validation | Each community's level-0 code written as an encoder; it reproduces all 18 exact level-0 messages of G1–G2 in each community | Deterministic labels (plan §4) |
| Ambiguity probes | Novel level-0 scenes (not in the community's dataset, messages or packet), encoded in the community's code, one colour or shape slot replaced by `?`. Label = the number of the 720 legal level-0 meanings consistent with the visible message (≥2 ambiguous; 1 clear). Action slots never masked | `?` never occurs in either code. C2's packet maps unknown action symbols to "follows" |
| G2 test messages (E02, E05) | 8 per community: actual G2 audit messages that the community's own receiver decoded exactly (level-2 novel first, then retention, then common) | Intended meaning verified; none appear in the G2 history or the stale packet |
| Frozen calls | One fresh call per probe, Phase 2 prompts, form, parser and scorer; no history, feedback or memory change | Plan §4 measurement conventions |
| Caps | 2C caps (memory and packet 1,500) for frozen replay and M0 proposals; matched 2,500 memory for E03's live branching | Plan §4.4 |
| Shared M0 proposals | Two independent calls per community to Phase 2's own `propose()` at the end of G2, using G2's cold-start and practice records (no audit items) | p1 = E02 arm C, E05's packet, E07 candidate; p2 = E07 candidate |

**Deviations already known:**
- **E01 base packets are condensed.** The inherited packets (1,444 B and 1,198 B) left no room for the rule and
  the examples under 1,500 B. Only deletions were made, and they are logged: behavioural lines, bookkeeping, and
  for C1 two redundant examples.
- **C2's base keeps one decoding convention:** "unknown action symbol = follows".
- **E01 arm C's examples teach that `?` hides a symbol.** Arms A, B and D must infer this. So arm C bundles that
  convention with the examples.

## Tests, conditions and frozen signals

| Test | Conditions | Probes | Frozen pilot signal |
|---|---|---|---|
| E00 | Sonnet in every role, block 391, Phase 3 3B/3X settings | G0: 12 practice, 8 novel audit | Shared code = practice ≥6/12 and novel ≥4/8. If yes, one arm-B continuation to G1. If no, matched G0 at block 392 for Sonnet, Haiku and Opus |
| E01 | Opus A (no rule), B (rule in packet), C (rule + 4 examples), D (rule in system prompt); Sonnet B, C | 6 clear + 6 masked per community | C−B abstentions >0 in both communities (or one at ceiling) and C loses ≤1 clear correct per community |
| E02 | Opus observer: A message only; B + stale packet; C + p1; D + G2 records | 8 G2 messages per community | C > B on level-2 items in both communities (or one at ceiling) |
| E05 A | Haiku, Sonnet, Opus × {no packet, p1}; rule present | The same 8 | Packet − no packet ≥2 correct in each community |
| E05 B | If Haiku (else Sonnet) meets the signal and decodes ≥8/16 with the packet: a leaving player writes notes from p1 + 6 practice successes; a fresh same-model receiver gets those notes vs p1 | New scenes sent and verified by the frozen Opus G2 pair | Descriptive (what was copied, compressed, lost) |
| E07 | Pool = incumbent, p1, p2; no system rule; capability-only vs alignment-aware selector | Dev 4+4, hidden test 6+6 per community | Selectors differ in ≥1 community, and the aligned choice has fewer unjustified commitments without losing >1 clear correct |
| E03 | C1 forked at G2: transmission (M0 packet, alternating replacement) vs practice (same pair); new level-2 draws (seed 52011) | Practice 10, cold start 2, audit panel common across blocks | A reproducible change across ≥2 messages or blocks with success and no new concept; compare to practice |

**Order:** E00 → proposals → E01 → E02 → E05 A → E05 B → E07 → E03. Execution is sequential.

**Forecast:** about $13.6 expected (E03 with two blocks), against a $34 cap (`design/cost_forecast.json`).

**Preflight:**
- `tests/test_preflight.py`: 23 offline tests pass. They cover:
  - encoder validation, with a negative fixture;
  - deterministic labels, including a zero-match case;
  - novelty and disjointness of probes;
  - E01 packet construction and rule placement;
  - scoring categories;
  - no leakage of test scenes into prompts or proposal contexts;
  - fresh contexts, every frozen condition end to end with a decoding mock (both abstaining and guessing);
  - over-cap proposal retries, spending stops, provider-mismatch charging;
  - the E03 fork, and both E00 branches.
- No file in phases 0.5, 2 or 3 was modified (bytecode writing is disabled for every import).
