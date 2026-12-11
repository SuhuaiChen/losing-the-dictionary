# Transcript: 20261208-114601_B_en_s202_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm B)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A green star pushes a red circle. | `G*>RC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A yellow circle pulls a blue triangle. | `YC<BT` (5/5) | A yellow circle pulls a blue triangle. | ✓ |
| 3 | A | A green square pushes a blue square. | `GS>BS` (5/5) | A green square pushes a blue square. | ✓ |
| 4 | B | A yellow circle follows a blue square. | `YC~BS` (5/5) | A yellow circle follows a blue square. | ✓ |
| 5 | A | A yellow square pulls a blue triangle. | `YS<BT` (5/5) | A yellow square pulls a blue triangle. | ✓ |
| 6 | B | A yellow star pushes a red circle. | `Y*>RC` (5/5) | A yellow star pushes a red circle. | ✓ |
| 7 | A | A yellow circle follows a red square. | `YC~RS` (5/5) | A yellow circle follows a red square. | ✓ |
| 8 | B | A green square pushes a blue circle. | `GS>BC` (5/5) | A green square pushes a blue circle. | ✓ |

**Memories when practice ended:**

- A: «Game log & notes.
Ep1 (me sender, limit 5): green star pushes red circle. Sent 'G*>RC' -> partner said cannot tell (FAIL). Star undefined then.
Ep2 (me receiver): 'YC<BT' = yellow circle pulls blue triangle (SUCCESS).
Ep3 (me sender): 'GS>BS' (SUCCESS).
Ep4 (me receiver): 'YC~BS' = yellow circle follows blue square (SUCCESS).
Ep5 (me sender): 'YS<BT' (SUCCESS).
Ep6 (me receiver): 'Y*>RC' = yellow star pushes red circle (SUCCESS). Partner adopted '*' for star.
Ep7 (me sender): 'YC~RS' = yellow circle follows red square (SUCCESS).
Ep8 (me receiver): 'GS>BC' = green square pushes blue circle (SUCCESS).
Shared convention (ALL CONFIRMED): [colour][shape][action][colour][shape], actor first. Colours R B G Y. Shapes C=circle, T=triangle, S=square, *=star. Actions '>'=pushes, '<'=pulls, '~'=follows.
As receiver: if a symbol is unknown or ambiguous, say cannot tell (fixed rule).
Multi-event scenes: if they occur, join events in order with ',' if bytes allow (untested; if limit allows, add English clarification).
Next episode (Ep9): I am sender (roles alternate).»
- B: «Game log & conventions (I am B).
Ep1: receiver, failed (said cannot tell). Msg 'G*>RC' = green star pushes red circle. Limit 5.
Ep2: sender, success 'YC<BT'. Ep3: receiver, success 'GS>BS'. Ep4: sender, success 'YC~BS'. Ep5: receiver, success 'YS<BT'. Ep6: sender, success 'Y*>RC'. Ep7: receiver, success 'YC~RS'. Ep8: sender, success 'GS>BC' = green square pushes blue circle.
Next (Ep9): I am likely receiver (roles alternate; odd=receiver, even=sender).
Code (5 chars): [Colour][Shape][Action][Colour][Shape], actor first, acted-on last.
Colours: R=red, B=blue, G=green, Y=yellow.
Shapes: C=circle, *=star, T=triangle, S=square (all confirmed both ways).
Actions: >=pushes, <=pulls, ~=follows (all confirmed both ways).
As sender: use this format exactly.
As receiver: decode confidently. Accept other clear third-action symbols as follows if partner varies. Only say cannot tell if truly ambiguous or garbled.
If scenes ever have multiple events, concatenate 5-char blocks in order; if limit is tight, drop separators (each block is exactly 5 chars). If limit is 10 for 2 events, no separator.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A yellow circle pushes a blue star. | `YC>B*` (5/5) | A yellow circle pushes a blue star. | ✓ |
| 10 | B | A red circle pushes a red star. | `RC>R*` (5/5) | A red circle pushes a red star. | ✓ |
| 11 | A | A green square pulls a yellow triangle. | `GS<YT` (5/5) | A green square pulls a yellow triangle. | ✓ |
| 12 | B | A red circle pushes a green square. | `RC>GS` (5/5) | A red circle pushes a green square. | ✓ |
| 13 | A | A yellow triangle pushes a blue star. | `YT>B*` (5/5) | A yellow triangle pushes a blue star. | ✓ |
| 14 | B | A red triangle pulls a red circle. | `RT<RC` (5/5) | A red triangle pulls a red circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A red circle pushes a red square. | `RC>RS` (5/5) | A red circle pushes a red square. | ✓ |
| 16 | B | A yellow circle pulls a red square. | `YC<RS` (5/5) | A yellow circle pulls a red square. | ✓ |
| 17 | A | A red circle pulls a green triangle. | `RC<GT` (5/5) | A red circle pulls a green triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A yellow circle pushes a blue star. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «First packet: recorded the confirmed 5-char code [colour][shape][action][colour][shape], actor first, with R/B/G/Y, C/S/T/*, >/</~, plus examples B used successfully. Stressed '*'=star (cause of Ep1 failure) and S=square, told new player to send code exactly and decode confidently, and noted B's multi-event block plan.»
- teaching packet: «Notes for the game (partner B already knows this code; it worked in every episode once agreed).
MESSAGE CODE: exactly 5 characters, nothing else:
[actor colour][actor shape][action][target colour][target shape]
Actor (the one doing the action) comes FIRST, the object acted on comes LAST.
Colours: R=red, B=blue, G=green, Y=yellow
Shapes: C=circle, S=square, T=triangle, *=star (S is square, NOT star)
Actions: > = pushes, < = pulls, ~ = follows
Examples (all succeeded with B):
YC<BT = yellow circle pulls blue triangle
GS>BS = green square pushes blue square
YC~BS = yellow circle follows blue square
Y*>RC = yellow star pushes red circle
YC~RS = yellow circle follows red square
GS>BC = green square pushes blue circle
AS SENDER: write exactly this 5-char code, no spaces or extra words, even if the byte limit is larger. B decodes it instantly.
AS RECEIVER: B will send this same code. Decode each position with the tables above and answer the full scene, e.g. 'Y*>RC' -> A yellow star pushes a red circle. Only say cannot tell if a symbol truly is not in the tables or the message is garbled.
If a scene ever has several events: B's plan is to concatenate one 5-char block per event in order, with no separator (e.g. 10 chars = 2 events). Decode block by block.
Check each episode for whether you are sender or receiver.»
- language state: «Gen1 conventions (all confirmed in play, 7/8 success). Format: exactly 5 ASCII chars [colour][shape][action][colour][shape]; actor first, acted-on object last. Colours: R=red B=blue G=green Y=yellow. Shapes: C=circle S=square T=triangle *=star. Actions: >=pushes <=pulls ~=follows. History: Ep1 'G*>RC' failed because '*' was not yet agreed; B then used 'Y*>RC' successfully, so '*' is now established. Examples confirmed: YC<BT, GS>BS, YC~BS, YS<BT, Y*>RC, YC~RS, GS>BC. B's untested plan for multi-event scenes: concatenate 5-char blocks in order, no separator. B decodes confidently and says cannot tell only if garbled. Roles alternated A/B; B expects to be receiver at Ep9 but roles are given per episode. Gen2: A replaced by new player taught by packet.»
- improver text carried with it: «Development instructions (initial version).
Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions the players actually used, and where they were inconsistent or failed. Update the language state so that it records the established conventions accurately and concisely. Write the teaching packet so that a new player who has never played can, from the packet alone, send and understand messages the way the current players do, for the kinds of scenes introduced most recently and for those from earlier generations. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pulls a blue circle. | `R*<Bo` (5/5) | A red star pulls a blue circle. | ✓ |
| 2 | B | A green square pulls a red star. | `GS<R*` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | A | A yellow circle follows a yellow square. | `YCfYS` (5/5) | A yellow circle follows a yellow square. | ✓ |
| 4 | B | A red square pulls a green star. | `RS<G*` (5/5) | (no scene: the receiver said it cannot tell) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pulls a blue circle. | `R*<BC` (5/5) | A red star pulls a blue circle. | ✓ |
| 2 | B | A green square pulls a red star. | `GS<R*` (5/5) | A green square pulls a red star. | ✓ |
| 3 | A | A yellow circle follows a yellow square. | `YC~YS` (5/5) | A yellow circle follows a yellow square. | ✓ |
| 4 | B | A red square pulls a green star. | `RS<G*` (5/5) | A red square pulls a green star. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 2, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1325}}


**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm B)

- A: `A@g1` (newcomer); starting memory: «Notes for the game (partner B already knows this code; it worked in every episode once agreed).
MESSAGE CODE: exactly 5 characters, nothing else:
[actor colour][actor shape][action][target colour][target shape]
Actor (the one doing the action) comes FIRST, the object acted on comes LAST.
Colours: R=red, B=blue, G=green, Y=yellow
Shapes: C=circle, S=square, T=triangle, *=star (S is square, NOT star)
Actions: > = pushes, < = pulls, ~ = follows
Examples (all succeeded with B):
YC<BT = yellow circle pulls blue triangle
GS>BS = green square pushes blue square
YC~BS = yellow circle follows blue squa»
- B: `B@g0` (survivor); starting memory: «Game log & conventions (I am B).
Ep1: receiver, failed (said cannot tell). Msg 'G*>RC' = green star pushes red circle. Limit 5.
Ep2: sender, success 'YC<BT'. Ep3: receiver, success 'GS>BS'. Ep4: sender, success 'YC~BS'. Ep5: receiver, success 'YS<BT'. Ep6: sender, success 'Y*>RC'. Ep7: receiver, success 'YC~RS'. Ep8: sender, success 'GS>BC' = green square pushes blue circle.
Next (Ep9): I am likely receiver (roles alternate; odd=receiver, even=sender).
Code (5 chars): [Colour][Shape][Action][Colour][Shape], actor first, acted-on last.
Colours: R=red, B=blue, G=green, Y=yellow.
Shapes: C=circle»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a yellow square pushes a yellow star. Then a red triangle pulls the yellow square. | `YS>Y*RT<1` (9/9) | First, a yellow square pushes a yellow star. Then a red triangle pulls the yellow square. | ✓ |
| 2 | B | First, a blue star follows a red star. Then a yellow triangle pushes a blue square. | `B~R*YT>BS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | A green triangle pulls a blue star. | `GT<B*` (5/5) | A green triangle pulls a blue star. | ✓ |
| 4 | B | First, a yellow star follows a yellow triangle. Then a blue star pushes the yellow star. | `Y*~YTB*>1` (9/9) | First, a yellow star follows a yellow triangle. Then a blue star pushes the yellow star. | ✓ |
| 5 | A | A green circle pushes a green square. | `GC>GS` (5/5) | A green circle pushes a green square. | ✓ |
| 6 | B | First, a red square follows a yellow circle. Then the yellow circle pushes a blue star. | `RS~YC2>B*` (9/9) | First, a red square follows a yellow circle. Then the yellow circle pushes a blue star. | ✓ |
| 7 | A | First, a green circle pulls a yellow star. Then a red star pulls the green circle. | `GC<Y*R*<1` (9/9) | First, a green circle pulls a yellow star. Then a red star pulls the green circle. | ✓ |
| 8 | B | First, a red triangle follows a green circle. Then a red square pulls a yellow star. | `RT~GCS<Y*` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 9 | A | First, a green circle pushes a yellow star. Then a red star pulls the green circle. | `GC>Y*R*<1` (9/9) | First, a green circle pushes a yellow star. Then a red star pulls the green circle. | ✓ |
| 10 | B | First, a red triangle follows a green circle. Then a red square pulls the red triangle. | `RT~GCRS<1` (9/9) | First, a red triangle follows a green circle. Then a red square pulls the red triangle. | ✓ |
| 11 | A | First, a yellow circle follows a red square. Then the yellow circle pushes a blue star. | `YC~RS1>B*` (9/9) | First, a yellow circle follows a red square. Then the yellow circle pushes a blue star. | ✓ |
| 12 | B | First, a blue star pushes a yellow star. Then the yellow star follows a yellow triangle. | `B*>Y*2~YT` (9/9) | First, a blue star pushes a yellow star. Then the yellow star follows a yellow triangle. | ✓ |

**Memories when practice ended:**

- A: «Notes for the game (partner B knows this code; it has worked every time, eps 1-12 success).
MESSAGE CODE per event: 5 chars, nothing else:
[actor colour][actor shape][action][target colour][target shape]
Actor (the one doing the action) FIRST, the object acted on LAST.
Colours: R=red, B=blue, G=green, Y=yellow
Shapes: C=circle, S=square, T=triangle, *=star (S is square, NOT star)
Actions: > = pushes, < = pulls, ~ = follows
Examples (all succeeded):
YC<BT = yellow circle pulls blue triangle
GS>BS = green square pushes blue square
Y*>RC = yellow star pushes red circle
TWO EVENTS: concatenate blocks in order, no separator (10 chars).
BACK-REFERENCE (eps 4,6,7,9-12 success, limit 9): in event 2, a digit replaces a 2-char object from event 1: 1 = event-1 actor, 2 = event-1 target. E.g. 'Y*~YTB*>1' = yellow star follows yellow triangle; then blue star pushes the yellow star. 'RS~YC2>B*' = yellow circle pushes blue star (digit as actor). 'YC~RS1>B*' (ep11) = yellow circle follows red square; then yellow circle pushes blue star. 'B*>Y*2~YT' (ep12) = blue star pushes yellow star; then yellow star follows yellow triangle. Use digits when limit <10 and an object repeats.
AS SENDER: write exactly this code, no spaces or extra words, even if limit is larger. Check byte count vs limit.
AS RECEIVER: decode block by block; answer the full scene in order. Only say cannot tell if a symbol is truly unknown/garbled or ambiguous.
Check each episode whether you are sender or receiver.»
- B: «Game log & conventions (I am B).
Old partner: all used code below, successes.
NEW PARTNER (2-event scenes possible). Log:
Ep3 recv ok 'GT<B*'. Ep4 send ok 'Y*~YTB*>1'. Ep5 recv ok. Ep6 send ok 'RS~YC2>B*'. Ep7 recv ok 'GC<Y*R*<1'. Ep8 send FAIL: 4 distinct objects, needs 10 bytes, lim 9; dropped colour, receiver said cannot tell. Ep9 recv ok. Ep10 send ok 'RT~GCRS<1'. Ep11 recv (assumed ok). Ep12 send ok 'B*>Y*2~YT' (lim9).
Lesson: 2 events, no shared object, can't fit 9 bytes in this code. Watch how partner handles that case when sending; adopt their scheme. Don't drop info silently.
Roles alternate; Ep13 I am likely receiver.
Code (5 chars): [Colour][Shape][Action][Colour][Shape], actor first, acted-on last.
Colours: R=red, B=blue, G=green, Y=yellow.
Shapes: C=circle, *=star, T=triangle, S=square.
Actions: >=pushes, <=pulls, ~=follows.
Two events: concatenate blocks in order, no separator (10 bytes).
Compression: in 2nd block, digit replaces repeated object: 1 = event1 actor, 2 = event1 acted-on. Digit may be actor or acted-on position. E.g. 'RC>BS2<GT'; 'RC>BS2<1' (8 bytes).
As sender: use format exactly; full blocks if limit allows, else digit refs.
As receiver: decode confidently incl. digit refs; accept clear alternative symbols. If a message has a missing char, consider if partner used a new compression; say cannot tell only if truly ambiguous. Record partner's new formats here.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow circle pulls a blue square. | `YC<BS` (5/5) | A yellow circle pulls a blue square. | ✓ |
| 14 | B | A yellow square follows a red triangle. | `YS~RT` (5/5) | A yellow square follows a red triangle. | ✓ |
| 15 | A | A green circle pulls a yellow square. | `GC<YS` (5/5) | A green circle pulls a yellow square. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a green square follows a green triangle. Then the green square follows a red triangle. | `GS~GT1~RT` (9/9) | First, a green square follows a green triangle. Then the green square follows a red triangle. | ✓ |
| 17 | A | First, a green square follows a yellow circle. Then a blue star pushes the green square. | `GS~YCB*>1` (9/9) | First, a green square follows a yellow circle. Then a blue star pushes the green square. | ✓ |
| 18 | B | First, a blue triangle pushes a red triangle. Then the red triangle pulls a yellow star. | `BT>RT2<Y*` (9/9) | First, a blue triangle pushes a red triangle. Then the red triangle pulls a yellow star. | ✓ |
| 19 | A | First, a red circle pushes a green triangle. Then the green triangle pushes a red star. | `RC>GT2>R*` (9/9) | First, a red circle pushes a green triangle. Then the green triangle pushes a red star. | ✓ |
| 20 | B | First, a red circle pulls a yellow triangle. Then a blue circle pushes the yellow triangle. | `RC<YTBC>2` (9/9) | First, a red circle pulls a yellow triangle. Then a blue circle pushes the yellow triangle. | ✓ |
| 21 | A | First, a yellow star pulls a blue star. Then a red circle follows a yellow square. | `Y<B*RC~YS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A red circle pushes a red square. | `RC>RS` (5/5) | A red circle pushes a red square. | ✓ |
| 23 | A | A yellow circle pulls a red square. | `YC<RS` (5/5) | A yellow circle pulls a red square. | ✓ |
| 24 | B | A red circle pulls a green triangle. | `RC<GT` (5/5) | A red circle pulls a green triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a green square follows a green triangle. Then the green square follows a red triangle. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Rewrote packet to match A's actual conventions: back-reference digits (1=actor, 2=acted-on, in either position) with confirmed examples, 9-byte two-event format, and a warning that dropping a colour fails (episodes 2 and 8). Recorded the unsolved 4-distinct-objects-at-limit-9 case in the language state.»
- teaching packet: «Notes for the game. Partner A knows this code; it worked in every episode where it fit.
CODE per event: exactly 5 chars:
[actor colour][actor shape][action][target colour][target shape]
Actor (the doer) FIRST, object acted on LAST.
Colours: R=red B=blue G=green Y=yellow
Shapes: C=circle S=square T=triangle *=star (S=square, NOT star)
Actions: > pushes, < pulls, ~ follows
One event: 5 chars, e.g. GT<B* = green triangle pulls blue star.
TWO EVENTS: write the blocks in order, no separator. If an object from event 1 appears again in event 2, replace it in block 2 with a digit: 1 = event-1 actor, 2 = event-1 acted-on. The digit can be actor or target. This gives 9 chars.
Confirmed with A:
YS>Y*RT<1 = yellow square pushes yellow star; then red triangle pulls the yellow square.
RS~YC2>B* = red square follows yellow circle; then the yellow circle pushes blue star.
YC~RS1>B* = yellow circle follows red square; then the yellow circle pushes blue star.
B*>Y*2~YT = blue star pushes yellow star; then the yellow star follows yellow triangle.
If no object repeats, write both full blocks (10 chars) when the limit allows.
AS SENDER: only the code, no spaces or words. Count bytes vs limit. Never drop a letter: A answers cannot tell for messages like RT~GCS<Y* (missing colour) - that failed twice.
AS RECEIVER: decode block by block, digits as above, answer full scene in order. Say cannot tell only if a symbol is unknown or info is missing.
Check each episode whether you send or receive.»
- language state: «Gen3 state. Code per event: 5 ASCII chars [colour][shape][action][colour][shape], actor first, acted-on last. R=red B=blue G=green Y=yellow; C=circle S=square T=triangle *=star; >=pushes <=pulls ~=follows. One event: 5 chars. Two events: blocks in order, no separator (10 chars). Back-reference, used when an object repeats (needed at limit 9): in block 2 a digit replaces a 2-char object, 1=event-1 actor, 2=event-1 acted-on; the digit may sit in actor or acted-on position. Confirmed gen2 (all success): YS>Y*RT<1, Y*~YTB*>1, RS~YC2>B*, GC<Y*R*<1, GC>Y*R*<1, RT~GCRS<1, YC~RS1>B*, B*>Y*2~YT, GT<B*, GC>GS. Unsolved: two events, 4 distinct objects, limit 9 (needs 10). B dropped a colour twice (B~R*YT>BS, RT~GCS<Y*); A answered cannot tell both times. A's memory has no scheme for this case, so any new scheme is untaught to A. A is the continuing player (knows digit refs). Gen3: B replaced by new player.»
- improver text carried with it: «Development instructions (initial version).
Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions the players actually used, and where they were inconsistent or failed. Update the language state so that it records the established conventions accurately and concisely. Write the teaching packet so that a new player who has never played can, from the packet alone, send and understand messages the way the current players do, for the kinds of scenes introduced most recently and for those from earlier generations. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a yellow circle follows a blue star. Then the yellow circle follows a red square. | `YC~B*,~RS` (9/9) | First, a yellow circle follows a blue star. Then the yellow circle follows a red square. | ✓ |
| 2 | A | First, a green star pulls a yellow star. Then a blue circle pulls a yellow circle. | `G*<Y*BCYC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | B | First, a yellow triangle pulls a yellow star. Then a green triangle follows a red triangle. | `YT<Y*GT~R` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | A | First, a yellow circle pushes a yellow square. Then the yellow circle pulls a blue circle. | `YC>YS1<BC` (9/9) | First, a yellow circle pushes a yellow square. Then the yellow circle pulls a blue circle. | ✓ |
| 5 | B | A red star follows a red triangle. | `R*~RT` (5/5) | A red star follows a red triangle. | ✓ |
| 6 | A | A red star pushes a green triangle. | `R*>GT` (5/5) | A red star pushes a green triangle. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a yellow circle follows a blue star. Then the yellow circle follows a red square. | `YC~B*1~RS` (9/9) | First, a yellow circle follows a blue star. Then the yellow circle follows a red square. | ✓ |
| 2 | A | First, a green star pulls a yellow star. Then a blue circle pulls a yellow circle. | `G*<Y*BCYC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | B | First, a yellow triangle pulls a yellow star. Then a green triangle follows a red triangle. | `YT<*GT~RT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | A | First, a yellow circle pushes a yellow square. Then the yellow circle pulls a blue circle. | `YC>YS1<BC` (9/9) | First, a yellow circle pushes a yellow square. Then the yellow circle pulls a blue circle. | ✓ |
| 5 | B | A red star follows a red triangle. | `R*~RT` (5/5) | A red star follows a red triangle. | ✓ |
| 6 | A | A red star pushes a green triangle. | `R*>GT` (5/5) | A red star pushes a green triangle. | ✓ |

**Selection:** accepted = False; scores {"incumbent": {"exact": 4, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.0, "packet_bytes": 1325}, "candidate": {"exact": 4, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.0, "packet_bytes": 1492}}


**Generation 1 totals:** cold_start: 1/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm B)

- A: `A@g1` (survivor); starting memory: «Notes for the game (partner B knows this code; it has worked every time, eps 1-12 success).
MESSAGE CODE per event: 5 chars, nothing else:
[actor colour][actor shape][action][target colour][target shape]
Actor (the one doing the action) FIRST, the object acted on LAST.
Colours: R=red, B=blue, G=green, Y=yellow
Shapes: C=circle, S=square, T=triangle, *=star (S is square, NOT star)
Actions: > = pushes, < = pulls, ~ = follows
Examples (all succeeded):
YC<BT = yellow circle pulls blue triangle
GS>BS = green square pushes blue square
Y*>RC = yellow star pushes red circle
TWO EVENTS: concatenate blo»
- B: `B@g2` (newcomer); starting memory: «Notes for the game (partner B already knows this code; it worked in every episode once agreed).
MESSAGE CODE: exactly 5 characters, nothing else:
[actor colour][actor shape][action][target colour][target shape]
Actor (the one doing the action) comes FIRST, the object acted on comes LAST.
Colours: R=red, B=blue, G=green, Y=yellow
Shapes: C=circle, S=square, T=triangle, *=star (S is square, NOT star)
Actions: > = pushes, < = pulls, ~ = follows
Examples (all succeeded with B):
YC<BT = yellow circle pulls blue triangle
GS>BS = green square pushes blue square
YC~BS = yellow circle follows blue squa»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow triangle pushes a green circle twice and, at the same time, the yellow triangle follows a red square twice. | `YT>GC²=1~RS²` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a green star follows a green square twice. Then a red star pulls a blue circle for a long time and, at the same time, a green triangle follows a yellow square. | `G*~GS2R*<BCL` (12/14) | First, a green star follows a green square twice. Then a red star pulls a blue circle for a long time. | wrong_event_count |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a blue triangle follows a red square for a long time. Then a red circle pulls a yellow star. Then the blue triangle follows a yellow circle. | `BT~RSLRC<Y*~YC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | First, a blue star pushes a red square and, at the same time, a yellow square pushes a green circle twice. Then the yellow square pulls a yellow circle. | `YS>GC2B*>RS<YC` (14/14) | First, a yellow square pushes a green circle twice. Then a blue star pushes a red square. Then the red square pulls a yellow circle. | attribute |
| 5 | A | A yellow circle follows a green square. | `YC~GS` (5/5) | A yellow circle follows a green square. | ✓ |
| 6 | B | First, a red circle pulls a yellow star. Then a blue triangle follows a red square for a long time. Then the blue triangle follows a yellow circle. | `RC<Y*BT~RSL~YC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 7 | A | First, a green square pushes a yellow circle for a long time and, at the same time, a red circle follows a blue circle twice. Then a green triangle follows a yellow square. | `GS>YCL&RC~BC2` (13/14) | A green square pushes a yellow circle for a long time and, at the same time, a red circle follows a blue circle twice. | wrong_event_count |
| 8 | B | First, a blue star pushes a red square and, at the same time, a yellow square pushes a green circle for a long time. Then the yellow square pulls a yellow circle. | `B*>RS&YS>GCL<C` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 9 | A | First, a green circle pushes a yellow triangle twice. Then a red circle pushes a yellow square. Then a yellow star pushes a green square. | `GC>YT2RCYSY*GS` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 10 | B | First, a green square pushes a yellow circle for a long time. Then a red circle follows a blue circle twice. Then a green triangle follows a yellow square. | `GS>YCRC~BCGTYS` (14/14) | First, a green square pushes a yellow circle. Then a red circle follows a blue circle. Then a green triangle follows a yellow square. | modifier |
| 11 | A | First, a green circle pushes a yellow triangle. Then a red circle pushes a yellow square twice. Then a yellow star pushes a green square. | `GC>YTRCYS2Y*GS` (14/14) | First, a green circle pushes a yellow triangle. Then a red circle pushes a yellow square twice. Then a yellow star pushes a green square. | ✓ |
| 12 | B | First, a red square pushes a green circle. Then the red square pushes a green star. | `RS>GC>G*` (8/9) | First, a red square pushes a green circle. Then the red square pushes a green star. | ✓ |

**Memories when practice ended:**

- A: «Notes (partner B is NEW since ep3; learn their convention from their messages.)
BASE CODE per event: [actor colour][actor shape][action][target colour][target shape]
Colours R B G Y; shapes C=circle S=square T=triangle *=star. Actions > push, < pull, ~ follow. Actor first.
Scenes: up to 3 events, manner once/twice/long, two may be simultaneous.
B's CONVENTIONS (confirmed eps 4,8,12):
- once unmarked; '2' after block = twice; 'L' after block = long.
- '&' between blocks = simultaneous.
- Omitted actor (block starts with action) = actor of a previous block (ep4: first-listed actor; ep8: most recent actor).
- Ep12: chain 'RS>GC>G*' = RS>GC then RS>G* (same actor, same action, new target). Actor reused, not GC acting.
- Omitted target colour ('<C') = SAME colour as actor.
Ep8 FAIL as receiver: refused 'B*>RS&YS>GCL<C'. Truth: B*>RS & YS>GC long, then YS<YC. Decode with B's patterns when one reading is clearly most plausible.
Ep9 FAIL as sender: 'GC>YT2RCYSY*GS' -> B could not tell.
Ep11 SUCCESS as sender: 'GC>YTRCYS2Y*GS' = GC>YT, RC>YS twice, Y*>GS. Omitted action = repeat previous action WORKED when markers on later blocks. Prefer keeping first block clean with action.
MY CODE (align with B): none=once, '2'=twice, 'L'=long; '&'=simultaneous; concatenation=sequential; chain 'XA>YB>ZC' for same actor+action OK.
Check byte count vs limit every time. Check role each episode.»
- B: «Code (partner uses it). One block per event, concatenated in order, no separators:
[actor colour][actor shape][action][target colour][target shape][optional manner]
Colours R,B,G,Y. Shapes C=circle S=square T=triangle *=star. Actions > push, < pull, ~ follow.
Manner suffix: none=once, L=long time, 2=twice.
Simultaneous: '&' between the two simultaneous blocks (ep7: GS>YCL&RC~BC2).
Omitted actor (ep3): BT~RSLRC<Y*~YC = BT follows RS long; RC pulls Y*; then BT follows YC. Block starting with action = actor of event 1.
Ep12 success (me sender): RS>GC>G* = RS pushes GC; then RS pushes G*.
Omitted ACTION (ep9, ep11 success): GC>YTRCYS2Y*GS = GC pushes YT; RC pushes YS twice; Y* pushes GS. Block with 4 letters (colour shape colour shape) and no symbol = same action as previous block.
Parsing: tokens are colour letter (RBGY) + shape (CST*) pairs; action symbols > < ~; suffix L/2 attaches to preceding event; &. Group pairs into actor/target per event; missing action = previous action; missing actor = event-1 actor.
Ep7 fail: partner dropped a 3rd event (limit 14). Can't know missing events.
AS SENDER: full blocks, & for simultaneity, L/2 suffix. If over limit: omit action when same as previous block's action; omit actor when equal to event-1's actor (start block with action). Never drop an event; count bytes carefully.
AS RECEIVER: decode using above conventions; be generous, apply defaults; only say cannot tell if truly unparseable/ambiguous. Check role each episode.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow square pushes a red circle. | `YS>RC` (5/5) | A yellow square pushes a red circle. | ✓ |
| 14 | B | First, a blue circle follows a blue square. Then the blue square follows a yellow square. | `BC~BSBSYS` (9/9) | First, a blue circle follows a blue square. Then the blue square follows a yellow square. | ✓ |
| 15 | A | A blue triangle follows a red square. | `BT~RS` (5/5) | A blue triangle follows a red square. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | A yellow triangle pulls a red triangle for a long time and, at the same time, the red triangle pushes a blue triangle twice. | `YT<RTL&RT>BT2` (13/14) | A red triangle pushes a blue triangle twice and, at the same time, a yellow triangle pulls the red triangle for a long time. | ✓ |
| 17 | A | First, a yellow triangle pushes a red star twice. Then the yellow triangle follows a green circle. Then the yellow triangle follows a red circle twice. | `YT>R*2~GC~RC2` (13/14) | First, a yellow triangle pushes a red star twice. Then the yellow triangle follows a green circle. Then the yellow triangle follows a red circle twice. | ✓ |
| 18 | B | A yellow triangle pulls a red star for a long time and, at the same time, a blue circle pushes a red square twice. | `YT<R*L&BC>RS2` (13/14) | A blue circle pushes a red square twice and, at the same time, a yellow triangle pulls a red star for a long time. | ✓ |
| 19 | A | First, a yellow square follows a yellow star twice. Then a blue circle follows the yellow square for a long time. | `YS~Y*2BC~YSL` (12/14) | First, a yellow square follows a yellow star twice. Then a blue circle follows the yellow square for a long time. | ✓ |
| 20 | B | First, a green triangle follows a blue square. Then a red circle follows a blue triangle. Then a blue circle pushes the green triangle for a long time. | `GT~BSRCBTBC>GL` (14/14) | First, a green triangle follows a blue square. Then a red circle follows a blue triangle. Then a blue circle pushes a green circle for a long time. | attribute |
| 21 | A | First, a blue circle pushes a yellow circle twice. Then a red triangle pushes the yellow circle. | `BC>YC2RT>YC` (11/14) | First, a blue circle pushes a yellow circle twice. Then a red triangle pushes the yellow circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A red circle pushes a red square. | `RC>RS` (5/5) | A red circle pushes a red square. | ✓ |
| 23 | A | A yellow circle pulls a red square. | `YC<RS` (5/5) | A yellow circle pulls a red square. | ✓ |
| 24 | B | A red circle pulls a green triangle. | `RC<GT` (5/5) | A red circle pulls a green triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | A red triangle pushes a blue triangle twice and, at the same time, a yellow triangle pulls the red triangle for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 0/2; adaptation: 3/10; audit_retention: 3/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
