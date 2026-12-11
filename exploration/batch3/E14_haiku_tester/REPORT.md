# E14: a selector whose test newcomer cannot guess (2026-12-11)

**Design** (`run_e14.py`): the 33 Opus selection tests of E12, replayed from logged prompts.
- The **newcomer is played by Haiku 5.5**; the staying player is Opus 5.5, as logged.
- When Haiku sends, it writes a new message from its logged send prompt, and Opus reads it.
- When the staying player sends, Haiku reads its logged message.
- Rules A, B and C are applied to every system prompt. One sample per game.
- The selection is recomputed with the controller's rank. The recompute reproduces all 33 logged decisions from the logged outcomes.

**Run:** `runs/*_live` (second attempt), 1,008 games, 0 exceptions, $5.8739. The first attempt was cut by laptop sleep, with 849 connection errors; it is discarded, and its log is `live_crashed_sleep.log` ($1.11).

## Result

| Tester | Updated notes kept, A / C / B | Documentation gap, A / C / B |
|---|---|---|
| Opus newcomer (E12, logged replay) | 31 / 26 / 20 | 76 / 51 / 28 |
| **Haiku newcomer (E14)** | **32 / 32 / 32** | **94 / 94 / 90** |

With a tester that cannot guess, documentation keeps its value under every rule. Removing the rule costs 4 of 94 points of gap and changes no decisions.

## Old-notes side, rule removed (B)
- **Haiku sends, Opus reads:** 35 correct, 42 wrong, 2 cannot tell, 5 over budget. The Opus staying player now guesses at Haiku's malformed messages, and is mostly wrong.
- **Haiku reads:** 20 correct, 1 wrong, 62 cannot tell. Even without the rule, Haiku mostly declines to read a code it has no notes for.

## Caveats
- One sample per game.
- The staying player's memory is as logged.
- A Haiku-tested selector might prefer different notes (for example, simpler ones). E14 does not measure that.
