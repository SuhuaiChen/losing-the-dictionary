# Transcript: 20261208-005644_pressure_en_L2_0-12_1-24_2-36

## Generation 0 (level 2, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | `RSt push YSt long while YC follow YT` (36/36) | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| | | notes: A→B: «Worked! Proposal for tight limits: objects = colour R/B/G/Y + shape C/S/T/X(star). Event = Subj verb Obj manner, verbs P=push L=pull F=follow, manner 1/2/L. e.g. 'RX P YX L'. Events in order separated by ';' (then) or '&' (same time). Ex: 'RXPYXL&YCFYTL'... use spaces if room.» · B→A: «Agreed. Fixed 6-char events by position: Colour Shape Verb Colour Shape Manner (manner always explicit 1/2/L, once=1). ';' then, '&' same time. e.g. RXPYXL&YCFYT1. I'll use exactly this.» | | | |
| 2 | B | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | `YSt follow GSq twice; push RTri once` (36/36) | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | ✓ |
| | | notes: B→A: «Ep2 was English only because my first message had to be. From now on I'll use your compact code (e.g. YXFGS2;YXPRT1). Thanks!» · A→B: «Confirmed: event=ColShape Action ColShape Manner. Shapes C S T X(star); actions P push, L pull, F follow; manner 1/2/L(long). ';'=then, '&'=same time. Always full 6 chars per event, actor repeated. E.g. A;B&C = A, then B and C together.» | | | |
| 3 | A | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | `YTLBX2;YXFGTL;RXLGT1` (20/36) | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | ✓ |
| 4 | B | A yellow triangle pulls a green triangle. | `YTLGT1` (6/12) | A yellow triangle pulls a green triangle. | ✓ |
| 5 | A | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | `BSLGS1;GSPGT1;GSPYT2` (20/36) | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | ✓ |
| 6 | B | A yellow circle follows a yellow triangle and, at the same time, a red star pushes a yellow star twice. | `YCFYT1&RXPYX2` (13/36) | A red star pushes a yellow star twice and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| 7 | A | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | `YXFGS1;YXPRT2` (13/36) | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | ✓ |
| 8 | B | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | `YXFGTL;YTLBX2;RXLGT1` (20/36) | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | ✓ |
| 9 | A | First, a red square follows a green square. Then a red star pulls the green square. | `RSFGS1;RXLGS1` (13/24) | First, a red square follows a green square. Then a red star pulls the green square. | ✓ |
| | | notes: A→B: «Ep9 ok. Limit fell to 24. Fallback if limit is tight: drop ';' entirely (6-char chunks back-to-back = sequential), keep '&' for same time. E.g. RSFGS1RXLGS1 or RSFGS1&RXLGS1. 3 events = 18-19B. Use full ';' form whenever it fits.» | | | |
| 10 | B | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | `BSLGS1;GSPGT1&GSPYT2` (20/36) | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | ✓ |
| | | notes: A→B: «Great, 10/10. Keep same code. Fallback only if limit is too tight: omit ';' (adjacent 6-char chunks = then), keep '&' for same time.» | | | |

**Memories when practice ended:**

- A: «Game: describe scenes compactly; receiver must get everything exact. Ep1-10 all success (I sent 1,3,5,7,9; partner sent 2,4,6,8,10). Next ep11 I send, ep12 partner. Limits seen: 36, 24. AGREED CODE (both use it): each event = 6 chars: actor colour+shape, action, target colour+shape, manner. Colours R B G Y. Shapes C circle, S square, T triangle, X star. Actions P push, L pull, F follow. Manner 1 once, 2 twice, L long. Separators: ';' = then (sequential), '&' = at same time. Order of tokens = order of events. Example: YXFGS2;YXPRT1 = yellow star follows green square twice, then yellow star pushes red triangle once. Always write full actor each event. A;B&C means A then B and C together. 1 event=6B, 2=13B, 3=20B. Ep10 partner msg 'BSLGS1;GSPGT1&GSPYT2' (20B, limit 36) worked. As receiver: decode strictly; if ambiguous/garbled, say cannot tell. FALLBACK (proposed after ep9, partner never objected; reconfirmed note after ep10): if limit too small, drop ';' (plain concatenation = then), keep '&' for same time; parse in 6-char chunks. 3 events = 18-19B. Only use fallback when needed.»
- B: «Game: I am B. Roles alternate (odd eps: I receiver; even eps: I sender). All eps 1-10 success. Ep10 sender: BSLGS1;GSPGT1&GSPYT2 (limit 36). Next ep11: I am likely receiver.
AGREED PROTOCOL (from A, accepted, working):
Object = Colour+Shape. Colours R/B/G/Y. Shapes C=circle, S=square, T=triangle, X=star.
Event = 6 chars: [C][S][Verb][C][S][Manner], subject first. Verb P=push, L=pull, F=follow. Manner 1=once, 2=twice, L=long time (always explicit).
Events in order; ';' = then, '&' = same time as previous.
Ex: RXPYXL&YCFYT1 = red star pushes yellow star long, meanwhile yellow circle follows yellow triangle once.
Max 3 events = 20 bytes. Spaces only if room.
FALLBACK if limit tight (<20): drop ';' (6-char chunks back-to-back = sequential), keep '&' for same time. 3 events = 18-19B. Use full ';' form whenever it fits.
Scene text without manner word = once.
Note: simultaneous pair order seems interchangeable (ep6 success).
As receiver: if ambiguous/garbled, say cannot tell.
Save note bytes: no need to send notes unless problem.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow triangle follows a red star. | `YTFRX1` (6/12) | A yellow triangle follows a red star. | ✓ |
| 12 | B | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | `BCFYT1;GTLBC1` (13/24) | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | `YTFYS2;RXLYT1;YTPGX2` (20/36) | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | ✓ |
| 14 | B | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | `BXFRT1&RSFRT2;RSLRT1` (20/36) | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | ✓ |
| 15 | A | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | `GSFYXL;RXLYX1` (13/36) | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | ✓ |
| 16 | B | First, a red circle follows a red square twice. Then the red square pushes a green circle. | `RCFRS2;RSPGC1` (13/36) | First, a red circle follows a red square twice. Then the red square pushes a green circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A blue star pulls a yellow triangle. | `BXLYT1` (6/12) | A blue star pulls a yellow triangle. | ✓ |
| 18 | B | A blue star pushes a green star. | `BXPGX1` (6/12) | A blue star pushes a green star. | ✓ |

**Generation 0 totals:** adaptation: 10/10; audit_retention: 2/2; audit_novel: 4/4; audit_common: 2/2; probes: []
