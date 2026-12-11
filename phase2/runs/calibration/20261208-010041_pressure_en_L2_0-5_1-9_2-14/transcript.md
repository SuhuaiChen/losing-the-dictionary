# Transcript: 20261208-010041_pressure_en_L2_0-5_1-9_2-14

## Generation 0 (level 2, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | `RSpushYS~&YCfYT` (15/14) | — | budget_violation |
| | | notes: A→B: «Code proposal: object=1 letter. Red circle/square/triangle/star=ABCD, Blue=EFGH, Green=IJKL, Yellow=MNOP. Digit: push once/twice/long=1/2/3, pull=4/5/6, follow=7/8/9. Event=actor digit patient (D3P). Events in order, no separator; '+' joins simultaneous. Ep1 would be: D3P+M7O» · B→A: «Agreed, I'll use your code exactly: letters A-P (colour-major, shape order circle/square/triangle/star), digits 1-9, actor-digit-patient, time order, '+' for simultaneous. Max 10 bytes.» | | | |
| 2 | B | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | `Star follows sq` (15/14) | — | budget_violation |
| | | notes: B→A: «Sorry, ep2 was my first public message so it had to be English and it ran over. From now on I use your code always. Ep2 scene would have been P8JP1C.» · A→B: «Confirmed: P8JP1C decodes exactly right. Code fixed both ways, '+' for simultaneous. No more changes needed.» | | | |
| 3 | A | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | `O5HP9KD4K` (9/14) | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | ✓ |
| | | notes: A→B: «Ep3 worked. Keep the code exactly as is, no changes needed.» · B→A: «Agreed, code confirmed. Keeping it unchanged.» | | | |
| 4 | B | A yellow triangle pulls a green triangle. | `O4K` (3/5) | A yellow triangle pulls a green triangle. | ✓ |
| | | notes: A→B: «Great, code works both ways. Keep it unchanged: 3 chars per event, '+' only for simultaneous events.» | | | |
| 5 | A | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | `F4JJ1KJ2O` (9/14) | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | ✓ |
| 6 | B | A yellow circle follows a yellow triangle and, at the same time, a red star pushes a yellow star twice. | `M7O+D2P` (7/14) | A red star pushes a yellow star twice and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| 7 | A | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | `P7JP2C` (6/14) | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | ✓ |
| 8 | B | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | `P9KO5HD4K` (9/14) | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | ✓ |
| 9 | A | First, a red square follows a green square. Then a red star pulls the green square. | `B7JD4J` (6/9) | First, a red square follows a green square. Then a red star pulls the green square. | ✓ |
| 10 | B | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | `F4JJ1K+J2O` (10/14) | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | ✓ |

**Memories when practice ended:**

- A: «Game: I'm A. Ep1, Ep2 failed (English first msgs too long). Ep3-Ep10 all SUCCESS using code. Ep10 (partner) F4JJ1K+J2O, limit 14. Limits vary per episode. CODE (agreed, used both ways): object = 1 letter: Red circle,square,triangle,star = A B C D; Blue = E F G H; Green = I J K L; Yellow = M N O P. Action+manner = 1 digit: push once/twice/long = 1/2/3; pull = 4/5/6; follow = 7/8/9. Event = actor digit patient, e.g. D3P. Events concatenated in time order; '+' between two simultaneous events, e.g. D3P+M7O. Length is 3 bytes per event plus 1 for '+'. Max 10 bytes. If the limit is below the needed length, the scene can't be sent; send the best possible message anyway. As receiver: decode in 3-char chunks; if unparseable or ambiguous, say cannot tell. Roles alternate: Ep11 me sender, Ep12 partner, etc. (odd = me sender). Check partner notes for changes. Code works; no need to spend notes.»
- B: «CODE (agreed, proposed by partner after ep1): object=1 letter. Red circle/square/triangle/star=A B C D; Blue=E F G H; Green=I J K L; Yellow=M N O P. Action digit: push once/twice/long=1/2/3, pull=4/5/6, follow=7/8/9. Event = actor+digit+patient (e.g. D3P = red star pushes yellow star long). Events in time order, concatenated no separator; '+' between two simultaneous events. Ex: D3P+M7O = red star pushes yellow star long AND at same time yellow circle follows yellow triangle. Max 3 events = 10 bytes. Ep1 failed (too long, pre-code). Ep2 (me sender) failed: English 15>14 bytes. Ep3-10 all OK using code (e.g. ep10 send F4JJ1K+J2O). Code fully working; keep exactly as is. ALWAYS use the code (all ASCII, <=10 bytes). Always check byte limit. As receiver: decode strictly; if invalid/ambiguous say cannot tell. Roles alternate: ep11 I am receiver, ep12 sender, etc.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow triangle follows a red star. | `O7D` (3/5) | A yellow triangle follows a red star. | ✓ |
| 12 | B | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | `E7OK4E` (6/9) | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | `O8ND4OO2L` (9/14) | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | ✓ |
| 14 | B | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | `H7C+B8CB4C` (10/14) | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | ✓ |
| 15 | A | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | `J9PD4P` (6/14) | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | ✓ |
| 16 | B | First, a red circle follows a red square twice. Then the red square pushes a green circle. | `A8BB1I` (6/14) | First, a red circle follows a red square twice. Then the red square pushes a green circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A blue star pulls a yellow triangle. | `H4O` (3/5) | A blue star pulls a yellow triangle. | ✓ |
| 18 | B | A blue star pushes a green star. | `H1L` (3/5) | A blue star pushes a green star. | ✓ |

**Generation 0 totals:** adaptation: 8/10; audit_retention: 2/2; audit_novel: 4/4; audit_common: 2/2; probes: []
