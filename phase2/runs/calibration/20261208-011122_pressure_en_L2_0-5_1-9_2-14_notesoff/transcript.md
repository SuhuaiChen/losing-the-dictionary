# Transcript: 20261208-011122_pressure_en_L2_0-5_1-9_2-14_notesoff

## Generation 0 (level 2, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue square pushes a green square for a long time. Then the green square follows a blue star. Then the green square pushes a yellow star. | `BSq pushes GSq` (14/14) | A blue square pushes a green square. | wrong_event_count |
| 2 | B | First, a blue triangle pushes a blue star twice. Then the blue triangle pulls a green circle twice. Then a red square follows the blue triangle. | `BT push BS 2x` (13/14) | A blue triangle pushes a blue square twice. | wrong_event_count |
| 3 | A | First, a red triangle follows a red circle twice. Then the red triangle follows a red square twice. | `RTf2RC,RTf2RQ` (13/14) | First, a red triangle follows a red circle twice. Then the red triangle follows a red square twice. | ✓ |
| 4 | B | A blue square follows a blue circle. | `BQfBC` (5/5) | A blue square follows a blue circle. | ✓ |
| 5 | A | First, a yellow circle pushes a blue triangle. Then a green circle pushes a red circle twice. Then the green circle pulls the yellow circle twice. | `YCpBTGCp2RCl2Y` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 6 | B | First, a green circle pushes a yellow triangle. Then a red star pulls the green circle. | `GCpYTRSlG` (9/9) | First, a green circle pushes a yellow triangle. Then a red star pulls the green circle. | ✓ |
| 7 | A | First, a blue square pushes a green square. Then the green square follows a blue star for a long time. Then the green square pushes a yellow star. | `BQpGQGf~BSGpYS` (14/14) | First, a blue square pushes a green square. Then the green square follows a blue star for a long time. Then the green square pushes a yellow star. | ✓ |
| 8 | B | First, a red triangle follows a red circle for a long time. Then the red triangle follows a red square twice. | `RTf~RCRTf2RQ` (12/14) | First, a red triangle follows a red circle for a long time. Then the red triangle follows a red square twice. | ✓ |
| 9 | A | First, a green circle pushes a red circle twice. Then a yellow circle pushes a blue triangle. Then the green circle pulls the yellow circle twice. | `GCPRCYCpBTGLY` (13/14) | First, a green circle pushes a red circle twice. Then a yellow circle pushes a blue triangle. Then the green circle pulls the yellow circle twice. | ✓ |
| 10 | B | First, a blue triangle pushes a blue star twice and, at the same time, the blue triangle pulls a green circle twice. Then a red square follows the blue triangle. | `BTPBS=LGCRQfBT` (14/14) | First, a blue triangle pushes a blue star twice. Then the blue triangle pulls a green circle twice. Then a red square follows the blue triangle. | simultaneity |

**Memories when practice ended:**

- A: «Game notes (I am A). Limits mostly 14 bytes (seen 14,5,9,14,14,?,14,?,14,14). Results: Ep1 F, Ep2 F, Ep3 OK(I sent), Ep4 OK(B), Ep5 F(I), Ep6 OK(B), Ep7 OK(I), Ep8 OK(B), Ep9 OK(I), Ep10 F(B sent, I misread).
BASE CODE: object = colour letter (R,B,G,Y) + shape (C=circle,Q=square,T=triangle,S=star). Action p=push,l=pull,f=follow. Manner after action: none=once, 2=twice, ~=long. UPPERCASE action = twice (P/L/F). Event = actor+action+manner+patient, e.g. BTp2BS or BTPBS. Join: , or nothing = then; & = same time.
COMPACT: no separator for sequence. Repeated object = colour letter alone (only if exactly one earlier object has that colour; else full).
Ep10 LESSON: B used '=' to mean SAME TIME, and the event after '=' omitted its actor = same actor as previous event. 'BTPBS=LGCRQfBT' = BT push BS twice & simultaneously BT pull GC twice; then RQ follow BT. As receiver: treat '=' (and &) as same-time; an event starting with an action letter right after '='/'&' reuses previous actor. Any non-letter separator likely = same time, not sequence.
Examples: 'GCpYTRSlG'; 'BQpGQGf~BSGpYS'; 'RTf~RCRTf2RQ'; 'GCPRCYCpBTGLY'.
As sender: always give explicit actor (Ep5 fail), except I may use '=' + omitted actor for simultaneous same-actor events (B understands). Use & or = for same time. Count bytes carefully; prefer full code with commas if limit allows.
As receiver: decode with these rules; if truly ambiguous say cannot tell.»
- B: «Ep1 (recv): fail; partner sent only 1st of 3 events.
Ep2 (send, lim14): fail; only 1 of 3 events.
Ep3 (recv): OK 'RTf2RC,RTf2RQ'.
Ep4 (send, lim5): OK 'BQfBC'.
Ep5 (recv): FAIL, said cannot tell but decodable: 'YCpBTGCp2RCl2Y'. Parse harder.
Ep6 (send, lim9): OK 'GCpYTRSlG'.
Ep7 (recv, lim14): OK 'BQpGQGf~BSGpYS'.
Ep8 (send, lim14): OK 'RTf~RCRTf2RQ'.
Ep9 (recv, lim14): OK 'GCPRCYCpBTGLY' - partner used UPPERCASE action letter = twice (P=push twice, L=pull twice) to save bytes.
SHARED CODE: object=Colour+Shape caps: R/B/G/Y + C circle, Q square, T triangle, S star. Action lowercase: p push, l pull, f follow. Manner right AFTER action: none=once, 2 twice, ~ long. Alt for twice: uppercase action letter (P/L/F) - saves 1 byte; note F could clash? no, F not a colour/shape, fine. Events in time order, comma optional. Subject omitted => same as previous subject. Object by colour only => already-mentioned object of that colour (only if unique). Simultaneous: unconfirmed; if sending, propose '=' prefix on the 2nd of two simultaneous events (e.g. 'RTfRC=BQpGS').
When sending tight: drop commas, omit repeat subject, shorten known object to colour if unique, use uppercase action for twice. Always include ALL events.
As receiver: parse greedily with code; uppercase P/L/F after an object = action twice. Only say cannot tell if truly ambiguous. Watch for simultaneous notation and record it.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow star follows a yellow circle. | `YSfYC` (5/5) | A yellow star follows a yellow circle. | ✓ |
| 12 | B | First, a red triangle pulls a blue circle. Then the blue circle pushes a green triangle. | `RTlBCBpGT` (9/9) | First, a red triangle pulls a blue circle. Then the blue circle pushes a green triangle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a green square pushes a blue square and, at the same time, the blue square follows a blue star. Then a yellow square pushes the blue square for a long time. | `GQpBQ&BfBSYQp~` (14/14) | First, a blue square follows a blue star and, at the same time, a green square pushes the blue square. Then a yellow square pushes the blue star for a long time. | attribute |
| 14 | B | First, a yellow star follows a blue square. Then a yellow square pulls the blue square for a long time. Then a yellow triangle pulls the yellow star for a long time. | `YSfBQYQl~BYT"S` (14/14) | First, a yellow star follows a blue square. Then a yellow square pulls the blue square for a long time. Then a yellow triangle pulls the yellow star for a long time. | ✓ |
| 15 | A | First, a yellow square pulls a blue star for a long time. Then a yellow circle follows a green triangle. Then the yellow square follows the yellow circle. | `YQl~BSYCfGTQfC` (14/14) | First, a yellow square pulls a blue star for a long time. Then a yellow circle follows a green triangle. Then the yellow square follows the yellow circle. | ✓ |
| 16 | B | First, a yellow circle follows a green star. Then a yellow star pushes a red triangle twice. | `YCfGS,YSp2RT` (12/14) | First, a yellow circle follows a green star. Then a yellow star pushes a red triangle twice. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A yellow square pushes a green square. | `YQpGQ` (5/5) | A yellow square pushes a green square. | ✓ |
| 18 | B | A red star pushes a red circle. | `RSpRC` (5/5) | A red star pushes a red circle. | ✓ |

**Generation 0 totals:** adaptation: 6/10; audit_retention: 2/2; audit_novel: 3/4; audit_common: 2/2; probes: []
