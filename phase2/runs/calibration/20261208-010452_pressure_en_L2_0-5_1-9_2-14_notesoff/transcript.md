# Transcript: 20261208-010452_pressure_en_L2_0-5_1-9_2-14_notesoff

## Generation 0 (level 2, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | `R*pY*L+YCfYT1` (13/14) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | `Y*fGS2,Y*pRT1` (13/14) | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | ✓ |
| 3 | A | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | `YTPB*2Y*fGTLR*` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | A yellow triangle pulls a green triangle. | `YTPGT` (5/5) | A yellow triangle pulls a green triangle. | ✓ |
| 5 | A | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | `BSPGSpGT,pYT2` (13/14) | (no scene: the receiver said it cannot tell) | abstained |
| 6 | B | A yellow circle follows a yellow triangle and, at the same time, a red star pushes a yellow star twice. | `YCfYT+R*pY*2` (12/14) | A red star pushes a yellow star twice and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| 7 | A | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | `Y*fGS,Y*pRT2` (12/14) | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | ✓ |
| 8 | B | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | `Y*fGTLYTPB*2R*` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 9 | A | First, a red square follows a green square. Then a red star pulls the green square. | `RSfGS,R*P` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 10 | B | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | `BSPGSpGT+pYT2` (13/14) | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | ✓ |

**Memories when practice ended:**

- A: «CODE: agent colour, agent shape, action, patient colour, patient shape, then manner. Colours R B G Y. Shapes C=circle S=square T=triangle *=star. Actions p=pushes P=pulls f=follows. Manner 2=twice, L=long; omit for once. Joiners: ','=then, '+'=same time.
HISTORY: Ep1 FAIL (non-English first msg?). Ep2 OK 'Y*fGS2,Y*pRT1'. Ep3 FAIL truncated. Ep4 OK 'YTPGT' (5B). Ep5 FAIL: I sent 'BSPGSpGT,pYT2' then (partner could not tell). Ep6 OK 'YCfYT+R*pY*2'. Ep7 OK 'Y*fGS,Y*pRT2'. Ep10 (me receiver) OK: partner sent 'BSPGSpGT+pYT2' (13B, limit 14) = blue square pulls green square; then green square pushes green triangle + same time green square pushes yellow triangle twice. So partner NOW accepts compression: no ',' needed between sequential events (no joiner = then), and an event that starts with an action letter (p/P/f) has its agent omitted; agent = the previous event's patient if the event follows directly, or = previous event's agent after '+'. (In Ep10 both were the green square, so be careful: use omission only when the referent is clear, e.g. the agent equals the previous patient, or the agent is the same as the previous event's agent.)
PLAN: sender: use full form when it fits. When tight: omit manner for once, drop ',' between sequential events, drop repeated agent as in Ep10. Never send a partial scene. Receiver: decode with these rules; if ambiguous, say cannot tell.»
- B: «Shared code: event = ColourShape action ColourShape duration. Colours R B G Y. Shapes C=circle S=square T=triangle *=star. Actions p=pushes, f=follows, P=pulls. Duration 1=once 2=twice L=long; omitted duration = once. '+' = same time; ',' or nothing = then (sequential). Ex: R*pY*L+YCfYT1; Y*fGS,Y*pRT2 (ep7 ok); YTPGT.
Subject omission: event starting with action letter (p/P/f) has omitted subject. Directly concatenated -> subject = previous event's OBJECT (chain). After ',' or '+' -> subject = previous event's SUBJECT. Ex BSPGSpGT+pYT2 (ep10 ok) = BS pulls GS, then GS pushes GT and at same time GS pushes YT twice.
OBJECT omission (partner, ep9): event ending right after action (no object) -> object = previous event's OBJECT. Ex RSfGS,R*P = RS follows GS, then R* pulls GS. ACCEPT. Duration may follow action directly (R*P2).
Parsing: after object, next char is 2/L, colour letter (new event), action letter (subject-omitted), or ,/+.
Sending compression: 1) drop ',' when not needed; 2) omit '1'; 3) omit subject via chain/same-subject; 4) omit object = previous object. COUNT BYTES carefully vs limit.
Never send an incomplete event (ep8 fail). As receiver: decode confidently when it parses to one plausible scene; partner's new tricks usually mean the natural reference (previous object/subject). Only say cannot tell if truly garbled/truncated.
Record: ep4,ep6?,ep7,ep10 success; ep8 fail (length); ep9 fail (I was too cautious).»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow triangle follows a red star. | `YTfR*` (5/5) | A yellow triangle follows a red star. | ✓ |
| 12 | B | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | `BCfYTGTPC` (9/9) | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | `YTfYS2R*PTpG*2` (14/14) | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | ✓ |
| 14 | B | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | `B*fRT+RSf2,PRT` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 15 | A | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | `GSfY*L,R*PY*` (12/14) | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | ✓ |
| 16 | B | First, a red circle follows a red square twice. Then the red square pushes a green circle. | `RCfRS2pGC` (9/14) | First, a red circle follows a red square twice. Then the red square pushes a green circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A blue star pulls a yellow triangle. | `B*PYT` (5/5) | A blue star pulls a yellow triangle. | ✓ |
| 18 | B | A blue star pushes a green star. | `B*pG*` (5/5) | A blue star pushes a green star. | ✓ |

**Generation 0 totals:** adaptation: 5/10; audit_retention: 2/2; audit_novel: 3/4; audit_common: 2/2; probes: []
