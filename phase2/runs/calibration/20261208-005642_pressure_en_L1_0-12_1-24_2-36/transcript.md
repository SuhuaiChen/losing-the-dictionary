# Transcript: 20261208-005642_pressure_en_L1_0-12_1-24_2-36

## Generation 0 (level 1, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue square pulls a red circle. Then the red circle pushes a green circle. | `BS pulls RC,RC pushes GC` (24/24) | (no scene: the receiver said it cannot tell) | abstained |
| | | notes: B→A: «Your msg was nearly fine, but S was ambiguous (square or star). Proposed code: colours R B G Y; shapes C=circle Q=square T=triangle S=star; actions p=push l=pull f=follow. Event=actor+action+target, events in order split by ';'. Ex: BQlRC;RCpGC» | | | |
| 2 | B | First, a yellow square follows a blue star. Then the yellow square pulls a red circle. | `YSq fol BSt,YSq pulls RC` (24/24) | First, a yellow square follows a blue star. Then the yellow square pulls a red circle. | ✓ |
| | | notes: B→A: «Ep2 worked. Going forward let's both use the compact code: colour R/B/G/Y + shape C=circle Q=square T=triangle S=star; action p=pushes l=pulls f=follows; event=actor+action+target; ';' between events in order. E.g. YQfBS;YQlRC (11 bytes).» · A→B: «Agreed: R/B/G/Y + C/Q/T/S (S=star, Q=square), p/l/f, ';' between events in order. I'll use exactly this, e.g. YQfBS;YQlRC.» | | | |
| 3 | A | A blue star pulls a green star. | `BSlGS` (5/12) | A blue star pulls a green star. | ✓ |
| | | notes: A→B: «Code works. If a limit is ever under 11 bytes for two events, I'll drop the ';' (events are always 5 chars, so 10 chars = 2 events in order).» · B→A: «Agreed: 5 chars = 1 event, 10 chars (no ';') or 11 chars (with ';') = 2 events in order. I'll do the same when sending.» | | | |
| 4 | B | A green star follows a red square. | `GSfRQ` (5/12) | A green star follows a red square. | ✓ |
| 5 | A | First, a yellow square pulls a blue star. Then a blue square pushes the yellow square. | `YQlBS;BQpYQ` (11/24) | First, a yellow square pulls a blue star. Then a blue square pushes the yellow square. | ✓ |
| 6 | B | First, a blue star pushes a green star. Then a blue square pushes the green star. | `BSpGS;BQpGS` (11/24) | First, a blue star pushes a green star. Then a blue square pushes the green star. | ✓ |
| 7 | A | First, a yellow triangle follows a blue star. Then a yellow square pulls a red circle. | `YTfBS;YQlRC` (11/24) | First, a yellow triangle follows a blue star. Then a yellow square pulls a red circle. | ✓ |
| 8 | B | First, a blue square pulls a red circle. Then a green circle pushes the red circle. | `BQlRC;GCpRC` (11/24) | First, a blue square pulls a red circle. Then a green circle pushes the red circle. | ✓ |
| 9 | A | First, a blue star pushes a green star. Then a blue square pulls the green star. | `BSpGS;BQlGS` (11/24) | First, a blue star pushes a green star. Then a blue square pulls the green star. | ✓ |
| 10 | B | First, a blue square pushes a yellow square. Then the yellow square pulls a blue star. | `BQpYQ;YQlBS` (11/24) | First, a blue square pushes a yellow square. Then the yellow square pulls a blue star. | ✓ |

**Memories when practice ended:**

- A: «Game: send scene in tiny message. AGREED CODE (partner's proposal, ep2; confirmed working ep3-10): object = Colour+Shape uppercase. Colours R=red B=blue G=green Y=yellow. Shapes C=circle Q=square T=triangle S=star. Action lowercase: p=pushes l=pulls f=follows. Event = actor+action+target, e.g. YQfBS = yellow square follows blue star. Two events separated by ';' in order: YQfBS;YQlRC (11 bytes). One event = 5 bytes. If limit is 10 bytes for two events, drop ';' (fixed 5-char events). Same object in both events = same code. History: Ep1 I sent abbreviated English, failed. Ep2-10 all success with code (I sent ep3,5,7,9; partner sent ep4,6,8,10). Ep10 received BQpYQ;YQlBS, decoded OK. Next ep11: I am sender (roles alternate). Use code. As receiver: if ambiguous/garbled, say cannot tell. Notes budget limited; no need to send notes unless problem.»
- B: «Game: sender describes scene (1-2 events, ordered); receiver must decode exactly. Byte limit per msg varies (seen 24, 12).
Ep1 (I recv) failed: ambiguous, said cannot tell. Ep2-10 all success with code. Ep10 (send) 'BQpYQ;YQlBS' ok. Code solid.
AGREED CODE: object = Colour R/B/G/Y + Shape C=circle Q=square T=triangle S=star. Action lowercase p=pushes l=pulls f=follows. Event = actor+action+target (5 chars), e.g. BQlRC. Two events in order joined by ';' (11 bytes). If limit <11, drop ';' -> 10 chars (first 5 = event 1). Decode by length: 5=one event, 10/11=two events. Same object repeated = same object. As receiver: if ambiguous/garbled, say cannot tell.
If limit <10: unresolved; no agreed compression yet. Don't spend notes unless needed. Roles alternate: ep11 I am likely receiver.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow circle pushes a blue triangle. | `YCpBT` (5/12) | A yellow circle pushes a blue triangle. | ✓ |
| 12 | B | A yellow triangle pushes a blue star. | `YTpBS` (5/12) | A yellow triangle pushes a blue star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a red triangle pushes a red star. Then the red triangle pushes a blue triangle. | `RTpRS;RTpBT` (11/24) | First, a red triangle pushes a red star. Then the red triangle pushes a blue triangle. | ✓ |
| 14 | B | First, a red triangle follows a green square. Then the green square pushes the red triangle. | `RTfGQ;GQpRT` (11/24) | First, a red triangle follows a green square. Then the green square pushes the red triangle. | ✓ |
| 15 | A | First, a yellow square pulls a green star. Then the yellow square follows a blue square. | `YQlGS;YQfBQ` (11/24) | First, a yellow square pulls a green star. Then the yellow square follows a blue square. | ✓ |
| 16 | B | First, a green square pulls a red triangle. Then a red star follows the green square. | `GQlRT;RSfGQ` (11/24) | First, a green square pulls a red triangle. Then a red star follows the green square. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A red circle pushes a green square. | `RCpGQ` (5/12) | A red circle pushes a green square. | ✓ |
| 18 | B | A blue triangle pushes a yellow triangle. | `BTpYT` (5/12) | A blue triangle pushes a yellow triangle. | ✓ |

**Generation 0 totals:** adaptation: 9/10; audit_retention: 2/2; audit_novel: 4/4; audit_common: 2/2; probes: []
