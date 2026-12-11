# Transcript: 20261208-011126_pressure_en_L2_0-5_1-9_2-14_noteson300

## Generation 0 (level 2, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | `R*pY*L&YofYt` (12/14) | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| | | notes: A→B: «Code: Colour R/B/G/Y + shape o circle, s square, t triangle, * star; action p push, u pull, f follow; manner: none=once, 2=twice, L=long. & = same time, ; = then. Example: RspBo2;GtfY* . Let's both use it.» | | | |
| 2 | B | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | `Y*fGs2;Y*pRt` (12/14) | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | ✓ |
| | | notes: B→A: «If over limit: omit ';' (no joiner = sequential). Each event starts with uppercase colour.» | | | |
| 3 | A | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | `YtuB*2Y*fGtR*u` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | A yellow triangle pulls a green triangle. | `YtuGt` (5/5) | A yellow triangle pulls a green triangle. | ✓ |
| 5 | A | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | `BsuGsGspGt;Yt2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 6 | B | A yellow circle follows a yellow triangle and, at the same time, a red star pushes a yellow star twice. | `YofYt&R*pY*2` (12/14) | A red star pushes a yellow star twice and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| 7 | A | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | `Y*fGs;Y*pRt2` (12/14) | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | ✓ |
| 8 | B | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | `Y*fGtLYtuB*2R*` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 9 | A | First, a red square follows a green square. Then a red star pulls the green square. | `RsfGsR*u` (8/9) | First, a red square follows a green square. Then a red star pulls the green square. | ✓ |
| 10 | B | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | `BsuGsGspGt&Yt2` (14/14) | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | ✓ |

**Memories when practice ended:**

- A: «Code (shared, works both ways; successes in ep1,2,4,6,7,9,10): event = ColourShape action ColourShape manner. Colour: R,B,G,Y (uppercase). Shape: o circle, s square, t triangle, * star. Action: p push, u pull, f follow. Manner: none = once, 2 = twice, L = long time. Joiners: & = same time, ; = then. If over the limit, omit ';' (no joiner means sequential), since each event starts with an uppercase colour. No spaces. Examples: ep7 Y*fGs;Y*pRt2. Ep6 YofYt&R*pY*2. Ep4 YtuGt.
Shortcuts the partner used that worked: ep10 'BsuGsGspGt&Yt2'. Here, after '&', 'Yt2' (an object plus manner, with no subject and no action) means the same subject and action as the previous event with a new object. Ep9 'RsfGsR*u' dropped the final object, and the partner inferred it as the previous object. Both decoded successfully, so I may use them when the message is over the limit.
Failures: ep3 (3 sequential events overflowed the limit; dropping info failed), ep5 (an ad-hoc shortcut failed), ep8 (truncated message; I correctly said cannot tell).
Policy: send the full encoding if it fits. Otherwise drop ';' first, then use the ep10 '&' shortcut, then drop the final object if it repeats an earlier one. As receiver: decode strictly, accepting the known shortcuts above; if the message is still ambiguous, say cannot tell. Answer order for '&' events does not matter. The note budget is exhausted, so send empty notes.»
- B: «Protocol (agreed, from partner): Event = Colour(R/B/G/Y)+shape(o circle,s square,t triangle,* star) + action(p push,u pull,f follow) + Colour+shape + manner(none=once,2=twice,L=long). Joiners: & = same time, ; = then (sequential). Example: RspBo2;GtfY* = red square pushes blue circle twice, then green triangle follows yellow star once. Successes: Ep1 R*pY*L&YofYt, Ep2 Y*fGs2;Y*pRt, Ep4 YtuGt, Ep6 (me sender) YofYt&R*pY*2, Ep7 Y*fGs;Y*pRt2, Ep9 RsfGsR*u (=Rs follows Gs; R* pulls Gs), Ep10 (me sender) BsuGsGspGt&Yt2 (=Bs pulls Gs; then Gs pushes Gt & same time Gs pushes Yt twice).
COMPRESSION (decode these, don't say cannot tell if reading is unique):
- ';' omitted: back-to-back events = sequential.
- Ep3 FAILED: YtuB*2Y*fGtR*u = Yt pulls B* twice; Y* follows Gt LONG; R* pulls Gt. Obj+Act with no patient = patient same as previous event's patient. (L was dropped - maybe error.)
- Ep5 FAILED: BsuGsGspGt;Yt2 = Bs pulls Gs; Gs pushes Gt; Gs pushes Yt twice. Fragment of only object(+manner) = same agent AND action as previous event, new patient.
- Chain shortcut: Obj Act Obj Act Obj... = patient of one event is agent of next (Ep10 BsuGsGspGt).
Parse tip: tokens are colour+shape pairs and action letters p/u/f.
As sender: use full form when it fits; compress only when over limit; never drop manner markers. Notes budget exhausted; send no notes.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow triangle follows a red star. | `YtfR*` (5/5) | A yellow triangle follows a red star. | ✓ |
| 12 | B | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | `BofYtGtuB` (9/9) | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | `YtfYs2R*utpG*2` (14/14) | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | ✓ |
| 14 | B | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | `B*fRt&Rsf2;Rsu` (14/14) | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | ✓ |
| 15 | A | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | `GsfY*L;R*uY*` (12/14) | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | ✓ |
| 16 | B | First, a red circle follows a red square twice. Then the red square pushes a green circle. | `RofRs2;RspGo` (12/14) | First, a red circle follows a red square twice. Then the red square pushes a green circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A blue star pulls a yellow triangle. | `B*uYt` (5/5) | A blue star pulls a yellow triangle. | ✓ |
| 18 | B | A blue star pushes a green star. | `B*pG*` (5/5) | A blue star pushes a green star. | ✓ |

**Generation 0 totals:** adaptation: 7/10; audit_retention: 2/2; audit_novel: 4/4; audit_common: 2/2; probes: []
