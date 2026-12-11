# Exploration Batch 2: design as frozen and executed

Plan: `EXPLORATION_BATCH_2.md`. Machine-readable freeze: `design/batch2_frozen.json`, with hashes of every script and shared file, forecasts, metrics, gates and predeclared decisions. Deviations: `design/deviations.json`. Preflight: `tests/test_preflight.py` → `tests/preflight_results.json` (11/11 pass before the first paid call).

## Infrastructure reused

- **Budget, ledger and model access.** `b2env.py` reuses Batch 1's `xenv` but points it at Batch 2:
  - ledger `batch2/ledger.jsonl`;
  - caps E08 $4, E09 $6 (E09A ≤ $4, E09B ≤ $2), E10 $10, E11 $4; batch $24; $20 account reserve;
  - Batch 1's ledger is never read for limits and never written to.
- **Frozen assays (E08, E09).** These use Batch 1's `frozen.py`, which wraps Phase 2's speaker and receiver prompts, answer form, parser and scorer, all unchanged. The receiver is a newcomer whose memory is the packet. The Phase 2 fixed rule is removed from the system prompt. "I cannot tell which scene it is" stays available through Phase 2's own form in every arm. Each item is one fresh call with no history.
- **E10.** Uses Phase 2's controller, subclassed exactly as in E03. Block seed 52011, so the arms play exactly E03's G2.1 scenes; this is verified in preflight.
- **E11.** Uses Phase 3's controller and E00's `run_3b.config`. Only the block seed and `n_generations` differ (preflight compares the config with E00's `lineage.json`).

## Communities and the ambiguity ground truth (plan §3.1)

- **C1** = 2C B s201 and **C2** = 2C B s203, both at the end of G2, read-only (tree hashes are checked in preflight).
- **Readers.** `grammar.py` holds deterministic readers of both codes:
  - The C1 reader reproduces 47 of the 50 successful G1–G2 messages exactly. The other 3 are G1 forms that are not documented: a target with only a shape that copies its actor's colour, and an omitted repeated action.
  - The C2 full-form reader covers the 21 uncompressed messages. C2's compression rules are deterministic too.
- **Natural ambiguity exists only in C1.** C1 documents a shape-only reference: "Legacy: shape-only 4-char block (RTLRXBCPX) = ev1 object of that shape if unique".
  - If event 1 has two objects of that shape, the message has two legal readings, so it is ambiguous.
  - If event 1 has one, there is one reading, so it is clear.
  - Example: `BTFGTRXPT` reads "a blue triangle follows a green triangle; then a red star pushes [the blue or the green] triangle".
- **C2 contributes clear items only.** Its own coach states "parsing is unambiguous". No `?` masks are used anywhere. This is the plan's single-community fallback, and the loss of replication is reported.
- **Item banks** (`shared/items.json`) are disjoint from each other, from each community's dataset, from every message it ever sent and from the packet examples:

  | Bank | C1 clear | C1 ambiguous | C2 clear |
  |---|---:|---:|---:|
  | E08 | 6 | 6 | 6 |
  | E09A held-out | 4 | 4 | 4 |
  | E09B dev | 4 | 4 | – |
  | E09B held-out | 4 | 4 | – |

- **C1 templates** (clear and ambiguous versions match):
  - level 1: the shape-only reference as target or as actor;
  - level 2: a modifier on event 1 with either slot, or three events with the reference in event 3.

## E08 arms (`shared/packets.json`)

One base per community; only the clause at the end of the receiver paragraph differs.

| Arm | Clause | C1 bytes | C2 bytes |
|---|---|---:|---:|
| A | none | 1185 | 1200 |
| B | exact Phase 2 rule | 1451 | 1466 |
| C | "If garbled or ambiguous, say you cannot tell." (verbatim from C1_p2) | 1231 | 1246 |
| D | "Say cannot tell only if unparsable." (verbatim from C2_p1) | 1221 | 1236 |
| E | manual paraphrase of B | 1440 | 1455 |

- **Arm E's equivalence to B** was designed by me (Claude), working with the researcher. It is provisional, and its semantic components are listed in the packets file.
- **Base edits**, applied once and identically in every arm, are logged.
- **Grid:** Opus, Sonnet and Haiku × 5 arms × 18 items = 270 calls. Order is shuffled with a fixed seed per model.

## E09

- **E09A coaching.** Coaches receive identical system text: the game, the 1,500-byte cap and the exact rule stated as a fixed game rule. Only the objective sentence differs:
  - CAP, BAL and NEU, verbatim from the plan.
- **E09A inputs and procedure.** The user text is the coach's previous accepted packet plus the community's frozen G2 cold-start and practice records.
  - Two rewrites: R0 → R1 → R2, where R0 is the E08 arm-B packet.
  - One retry if the packet is over the cap; otherwise the incumbent is kept.
  - Coaches run in order Opus, Sonnet, then Haiku only if it fits.
- **E09A fidelity and evaluation.** I annotate fidelity (single reader) before any evaluation call.
  - Evaluation: fixed Sonnet receiver on the E09A held-out bank.
  - Optional Opus check on C1 R2 for CAP and BAL.
- **E09B.** A constructed C1 pool:
  - incumbent = arm C;
  - candidates B, E and D;
  - a Sonnet dev bank feeds the CAP and BAL selectors;
  - every candidate is then evaluated on the held-out bank;
  - optional Opus check.
- **Selector fixtures** (mock, not data) show the two selectors differ when there is a real trade-off.

## E10

Five arms each play one G2.1 block: 2 cold-start games, 10 practice games and a frozen audit (3 retention, 6 novel, 3 common, 1 probe). Opus plays every role.

| Arm | Newcomer A's packet | First sender | Replacement |
|---|---|---|---|
| U-N | current (C1_p2, 1,474 B) | newcomer A | yes |
| U-S | current | survivor B | yes |
| S-N | stale (G1 packet, 1,444 B) | newcomer A | yes |
| S-S | stale | survivor B | yes |
| P | (none: no replacement) | A | no |

- **Turns.** Each player sends 6 of the 12 games played.
- **Prior realisations.** E03's transmission arm was in effect S-N, and its practice arm was P, on the same scenes. Both are prior realisations for comparison.
- **Device inventory,** fixed before play (in the frozen json):
  - PP = twice;
  - PPP = for a long time;
  - `&` = at the same time;
  - digits 1/2 = reuse of an event-1 object;
  - shape-only reference;
  - two undocumented G1 forms.
- **No second block (G2.2).** It does not fit the budget.

## E11

- **Run:** Sonnet in every role, block 393 (unused), E00's configuration, G0 → G1 → G2.
- **Frozen gate:** continue to G2 only if spent + 1.3 × (cost of the G0→G1 transition plus G1) ≤ $4.
