# Transcript: 20261208-011124_pressure_en_L1_0-5_1-9_2-14_notesoff

## Generation 0 (level 1, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue square pulls a red circle. Then the red circle pushes a green circle. | `BS<RC>GC` (8/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a yellow square follows a blue star. Then the yellow square pulls a red circle. | `YSfB*,<RC` (9/9) | First, a yellow square follows a blue star. Then the yellow square pulls a red circle. | ✓ |
| 3 | A | A blue star pulls a green star. | `B*<G*` (5/5) | A blue star pulls a green star. | ✓ |
| 4 | B | A green star follows a red square. | `G*fRS` (5/5) | A green star follows a red square. | ✓ |
| 5 | A | First, a yellow square pulls a blue star. Then a blue square pushes the yellow square. | `YS<B*,BS>` (9/9) | First, a yellow square pulls a blue star. Then a blue square pushes the blue star. | attribute |
| 6 | B | First, a blue star pushes a green star. Then a blue square pushes the green star. | `B*>,BS>G*` (9/9) | First, a blue star pushes a green star. Then a blue square pushes the green star. | ✓ |
| 7 | A | First, a yellow triangle follows a blue star. Then a yellow square pulls a red circle. | `YTfB*S<RC` (9/9) | First, a yellow triangle follows a blue star. Then a blue square pulls a red circle. | attribute |
| 8 | B | First, a blue square pulls a red circle. Then a green circle pushes the red circle. | `BS<,GC>RC` (9/9) | First, a blue square pulls a red circle. Then a green circle pushes the red circle. | ✓ |
| 9 | A | First, a blue star pushes a green star. Then a blue square pulls the green star. | `B*>,BS<G*` (9/9) | First, a blue star pushes a green star. Then a blue square pulls the green star. | ✓ |
| 10 | B | First, a blue square pushes a yellow square. Then the yellow square pulls a blue star. | `BS>YS<B*` (8/9) | First, a blue square pushes a yellow square. Then the blue square pulls a blue star. | attribute |

**Memories when practice ended:**

- A: «LOG. Ep1 (S, lim9): 'BS<RC>GC' chain FAILED. Ep2 (R): 'YSfB*,<RC' = YSfB*, YS<RC. OK. Ep3 (S, lim5) OK. Ep4 (R) OK. Ep5 (S): sent 'YS<B*,BS>' for YS<B*,BS>YS: FAILED, receiver read the missing end object as B*. Ep6 (R): 'B*>,BS>G*' = B*>G*, BS>G*. OK. Ep7 (S): 'YTfB*S<RC' FAILED, the bare S took colour B. Ep8 (R): 'BS<,GC>RC' = BS<RC, GC>RC. OK. Ep9 (S): 'B*>,BS<G*' for B*>G*, BS<G*. OK. Ep10 (R): 'BS>YS<B*' meant BS>YS, then YS<B*. I answered BS<B*: FAILED. The partner uses the CHAIN form.

SHARED CODE. Colours R B G Y. Shapes C=circle S=square T=triangle *=star. Actions, actor first: > pushes, < pulls, f follows. Event = 5 bytes. Events in order, separated by ','; the comma may be dropped when short. Missing actor in event 2 (',<RC') = event 1's actor. Missing end object in event 2 = event 1's object. Missing object in event 1 ('BS<,') = event 2's object. CHAIN (no comma): 'X>Y<Z' = X>Y, then Y<Z (the middle object acts in event 2). Use the chain as sender when event 1's object acts in event 2. A bare shape takes the colour of the object just before it (risky).
At lim9, 4 distinct objects need 10 bytes, so there is no exact way. If event 2 reverses roles (X<Y, Y>X), use the chain 'X<Y>X' (8 bytes). As receiver: apply these rules; say cannot tell if ambiguous. Adopt the partner's conventions after each result.»
- B: «Ep1 (recv) FAILED: 'BS<RC>GC' = BS pulls RC, then RC pushes GC. I wrongly said cannot tell. Ep2 (send) OK: 'YSfB*,<RC'. Ep3 (recv) OK: 'B*<G*'. Ep4 (send) OK: 'G*fRS'. Ep5 (recv) FAILED: 'YS<B*,BS>' = YS pulls B*, then BS pushes YS (blank = event1 ACTOR); I guessed B*. Ep6 (send) OK: 'B*>,BS>G*'. Ep7 (recv) FAILED: 'YTfB*S<RC' = YT follows B*, then YELLOW square pulls RC. Lone shape letter with no colour = same colour as event1 ACTOR. Ep8 (send) OK: 'BS<,GC>RC'. Ep9 (recv) OK: 'B*>,BS<G*'. Ep10 (send) FAILED: 'BS>YS<B*' meant BS pushes YS, YS pulls B*; partner read event2 actor as BS (event1 actor). So partner's chain reading is unreliable when 2nd op differs; chain with same structure as ep1 ('<' then '>') worked for them. If limit allows, write full: 'BS>YS,YS<B*' (11). At limit 9, chain is risky; still best guess, maybe try 'BS>YS,<B*'? NO, that means BS pulls B*. Consider repeating patient: 'BS>YSYS<B*'... too long. Watch partner's own messages for their chain convention.
SHARED CODE: object = Colour+Shape (R/B/G/Y + C circle, S square, T triangle, * star). '<' pulls, '>' pushes, 'f' follows. A<B = A pulls B. ',' separates events. Blank slot = shared object: 'A>B,<C' = A pushes B, A pulls C. 'A>B,C<' = C pulls A. 'A>,C<B' = A pushes B, C pulls B. Unrelated full: 'A>B,C<D' (11).
Compression for unrelated at 9-10: drop comma; drop colour letter repeating event1 actor colour.
As receiver: decode confidently; only say cannot tell if truly ambiguous.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow circle pushes a blue triangle. | `YC>BT` (5/5) | A yellow circle pushes a blue triangle. | ✓ |
| 12 | B | A yellow triangle pushes a blue star. | `YT>B*` (5/5) | A yellow triangle pushes a blue star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a red triangle pushes a red star. Then the red triangle pushes a blue triangle. | `RT>R*,>BT` (9/9) | First, a red triangle pushes a red star. Then the red triangle pushes a blue triangle. | ✓ |
| 14 | B | First, a red triangle follows a green square. Then the green square pushes the red triangle. | `RTfGS,GS>` (9/9) | First, a red triangle follows a green square. Then the green square pushes the red triangle. | ✓ |
| 15 | A | First, a yellow square pulls a green star. Then the yellow square follows a blue square. | `YS<G*,fBS` (9/9) | First, a yellow square pulls a green star. Then the yellow square follows a blue square. | ✓ |
| 16 | B | First, a green square pulls a red triangle. Then a red star follows the green square. | `GS<RT,R*f` (9/9) | First, a green square pulls a red triangle. Then a red star follows the red triangle. | attribute |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A red circle pushes a green square. | `RC>GS` (5/5) | A red circle pushes a green square. | ✓ |
| 18 | B | A blue triangle pushes a yellow triangle. | `BT>YT` (5/5) | A blue triangle pushes a yellow triangle. | ✓ |

**Generation 0 totals:** adaptation: 6/10; audit_retention: 2/2; audit_novel: 3/4; audit_common: 2/2; probes: []
