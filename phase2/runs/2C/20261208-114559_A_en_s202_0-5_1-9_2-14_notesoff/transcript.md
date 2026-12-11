# Transcript: 20261208-114559_A_en_s202_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A green star pushes a red circle. | `G*PRO` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A yellow circle pulls a blue triangle. | `YOLB^` (5/5) | A yellow circle pulls a blue triangle. | ✓ |
| 3 | A | A green square pushes a blue square. | `G#PB#` (5/5) | A green square pushes a blue square. | ✓ |
| 4 | B | A yellow circle follows a blue square. | `YOFB#` (5/5) | A yellow circle follows a blue square. | ✓ |
| 5 | A | A yellow square pulls a blue triangle. | `Y#LB^` (5/5) | A yellow square pulls a blue triangle. | ✓ |
| 6 | B | A yellow star pushes a red circle. | `Y*PRO` (5/5) | A yellow star pushes a red circle. | ✓ |
| 7 | A | A yellow circle follows a red square. | `YOFR#` (5/5) | A yellow circle follows a red square. | ✓ |
| 8 | B | A green square pushes a blue circle. | `G#PBO` (5/5) | A green square pushes a blue circle. | ✓ |

**Memories when practice ended:**

- A: «Game notes (A). Ep1: sent 'G*PRO' (5B) for green star pushes red circle; partner could not tell (first msg should have been English). Ep2 (recv): 'YOLB^'=yellow circle pulls blue triangle; OK. Ep3 (send): 'G#PB#'; OK. Ep4 (recv): 'YOFB#'; OK. Ep5 (send): 'Y#LB^'; OK. Ep6 (recv): 'Y*PRO'; OK. Ep7 (send): 'YOFR#'=yellow circle follows red square; OK. Ep8 (recv): 'G#PBO'=green square pushes blue circle; OK. Every code part confirmed by use; the code works reliably. SHARED CODE (use exactly): 5 bytes [Colour][Shape][Action][Colour][Shape], actor first then target. Colours uppercase: R=red B=blue G=green Y=yellow. Shapes: O=circle ^=triangle *=star #=square. Actions uppercase: P=pushes L=pulls F=follows. Example: green star pushes red circle = 'G*PRO'. Keep identical every time. If a scene has multiple events, concatenate 5-byte blocks in order (untested; if limit allows, maybe separate with space). As receiver: decode with this scheme; if truly ambiguous, say cannot tell. Roles alternate: odd eps I send, even eps I receive. Next episode (9) I am likely sender. Update partner conventions here after each episode.»
- B: «Game: scenes = one event, actor acts on target. 5-byte limit so far.
Code format (shared, confirmed): [actor colour][actor shape][action][target colour][target shape].
Colours: R red, B blue, G green, Y yellow.
Shapes: * star, O circle, ^ triangle, # square (all confirmed).
Actions: P pushes, L pulls, F follows (all confirmed).
As sender: keep this exact format, e.g. Y^LB# = yellow triangle pulls blue square.
As receiver: decode with this format. If a symbol is new but only one meaning is left by elimination, accept it. Say cannot tell only if truly ambiguous (missing/garbled).
If limit grows or multiple events appear: likely concatenate 5-char codes in order (maybe separated by space or ;).
Log: ep1 receiver, failed by saying cannot tell on G*PRO. ep2 sender YOLB^ ok. ep3 recv G#PB# ok. ep4 send YOFB# ok. ep5 recv Y#LB^ ok. ep6 send Y*PRO ok. ep7 recv YOFR# ok. ep8 send G#PBO ok.
Roles alternate: next ep9 I am likely receiver.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A yellow circle pushes a blue star. | `YOPB*` (5/5) | A yellow circle pushes a blue star. | ✓ |
| 10 | B | A red circle pushes a red star. | `ROPR*` (5/5) | A red circle pushes a red star. | ✓ |
| 11 | A | A green square pulls a yellow triangle. | `G#LY^` (5/5) | A green square pulls a yellow triangle. | ✓ |
| 12 | B | A red circle pushes a green square. | `ROPG#` (5/5) | A red circle pushes a green square. | ✓ |
| 13 | A | A yellow triangle pushes a blue star. | `Y^PB*` (5/5) | A yellow triangle pushes a blue star. | ✓ |
| 14 | B | A red triangle pulls a red circle. | `R^LRO` (5/5) | A red triangle pulls a red circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A red circle pushes a red square. | `ROPR#` (5/5) | A red circle pushes a red square. | ✓ |
| 16 | B | A yellow circle pulls a red square. | `YOLR#` (5/5) | A yellow circle pulls a red square. | ✓ |
| 17 | A | A red circle pulls a green triangle. | `ROLG^` (5/5) | A red circle pulls a green triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A yellow circle pushes a blue star. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm A)

- A: `A@g1` (fresh); starting memory: «»
- B: `B@g1` (fresh); starting memory: «»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a yellow square pushes a yellow star. Then a red triangle pulls the yellow square. | `too short` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a blue star follows a red star. Then a yellow triangle pushes a blue square. | `B*fR*YTpB` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | A green triangle pulls a blue star. | `GTpB*` (5/5) | A green triangle pushes a blue star. | relation |
| 4 | B | First, a yellow star follows a yellow triangle. Then a blue star pushes the yellow star. | `Y*fYT<B*` (8/9) | First, a yellow star follows a yellow triangle. Then the yellow triangle pulls a blue star. | attribute |
| 5 | A | A green circle pushes a green square. | `GCpGS` (5/5) | A green circle pulls a green square. | relation |
| 6 | B | First, a red square follows a yellow circle. Then the yellow circle pushes a blue star. | `RSfYCPB*` (8/9) | (no scene: the receiver said it cannot tell) | abstained |
| 7 | A | First, a green circle pulls a yellow star. Then a red star pulls the green circle. | `GCLY*R*LG` (9/9) | First, a green circle pulls a yellow star. Then a red star pulls the green circle. | ✓ |
| 8 | B | First, a red triangle follows a green circle. Then a red square pulls a yellow star. | `RTfGCSLY*` (9/9) | First, a red triangle follows a green circle. Then a green square pulls a yellow star. | attribute |
| 9 | A | First, a green circle pushes a yellow star. Then a red star pulls the green circle. | `GCPY*R*LG` (9/9) | First, a green circle pushes a yellow star. Then a red star pulls the green circle. | ✓ |
| 10 | B | First, a red triangle follows a green circle. Then a red square pulls the red triangle. | `RTfGCRSLR` (9/9) | First, a red triangle follows a green circle. Then a red square pulls the red triangle. | ✓ |
| 11 | A | First, a yellow circle follows a red square. Then the yellow circle pushes a blue star. | `YCfRSYPB*` (9/9) | First, a yellow circle follows a red square. Then the yellow circle pushes a blue star. | ✓ |
| 12 | B | First, a blue star pushes a yellow star. Then the yellow star follows a yellow triangle. | `B*PY*YfYT` (9/9) | First, a blue star pushes a yellow star. Then the yellow star follows a yellow triangle. | ✓ |

**Memories when practice ended:**

- A: «Game log & code notes.
Ep3 (me send): 'GTpB*' for pulls -> read pushes, fail.
Ep4 (recv): 'Y*fYT<B*' = Y* follows YT; then B* PUSHES Y*. '<B*' = B* pushes first-mentioned obj.
Ep5 (send): 'GCpGS' pushes -> read pulls, fail. LOWERCASE 'p' AMBIGUOUS: NEVER USE.
Ep6 (recv, lim9): 'RSfYCPB*' = RS f YC; then YC PUSHES B*. Chain: event2 with one new obj = last-mentioned obj (event1 patient) acts on new obj.
Ep7 (send, lim9): 'GCLY*R*LG' -> SUCCESS.
Ep8 (recv, lim9): 'RTfGCSLY*' = RT f GC, then RED square pulls Y*. Bare shape letter = colour of event1 AGENT.
Ep9 (send): 'GCPY*R*LG' -> SUCCESS.
Ep10 (recv): 'RTfGCRSLR' = RT f GC; then RS pulls RT (colour-only = event1 obj of that colour) -> SUCCESS.
Ep11 (send): 'YCfRSYPB*' = YC f RS; then YC pushes B* -> SUCCESS.
Ep12 (recv): 'B*PY*YfYT' = B* pushes Y*; then Y* f YT (colour-only 'Y' agent = event1 obj of that colour, Y* unique) -> SUCCESS.
Conventions: colours R B G Y; shapes C S T *; f=follows, P=pushes, L=pulls (capital). '<' = acted-on-by.
Two events concatenated. 'XaYbZ' = X a Y, then Y b Z. Else spell event2 fully; reused obj may be colour-only (agent or patient) if unique among event1 objs. Partner omits colour when same as event1 agent's colour.
As sender, prefer full spelling when it fits; if limit larger write plain English. Code works well; keep it.»
- B: «Game notes (I am B). Code: [actor colour][actor shape][action][target colour][target shape], 5 chars per event, events in order. Colours R,B,G,Y. Shapes C=circle,S=square,T=triangle,*=star. Actions: P=pushes, L=pulls, f=follows (treat uppercase F as follows too).
Partner's old lowercase 'p' was AMBIGUOUS (ep3 pulls, ep5 pushes). If 'p' appears alone: cannot tell. Partner now uses P=pushes, L=pulls.
SUCCESSES: Ep7 «GCLY*R*LG» = GC pulls Y*, then R* pulls GC. Ep9 «GCPY*R*LG». Ep10 (I sent) «RTfGCRSLR» = RT follows GC, then RS pulls RT. Ep11 (recv) «YCfRSYPB*» = YC follows RS, then YC pushes B*.
Shortcut (limit 9): full event 1 (5) + event 2 (4) where shared object written as colour only, referring back to the event-1 object of that colour.
FAILURES: Ep4 invented '<' symbol. Ep6 «RSfYCPB*» (8 chars, actor omitted) -> partner couldn't tell.
Sender plan: limit>=10: both full events (10 chars). Limit 9 with shared object: full event 1 + 4-char event 2, shared object as colour only. Shared obj as target: «GCLY*R*LG». Shared obj as actor: «RSfYCYPB*». Only when that colour is unique among event-1 objects. Never omit the actor. Use P/L/f consistently. Single event: 5 chars.
Receiver: parse 5-char groups; 4-char group = one object given by colour only (refers to event-1 object of that colour; if 2nd char is an action letter, colour-only is actor; else it's target at end). If ambiguous, say cannot tell.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow circle pulls a blue square. | `YCLBS` (5/5) | A yellow circle pulls a blue square. | ✓ |
| 14 | B | A yellow square follows a red triangle. | `YSfRT` (5/5) | A yellow square follows a red triangle. | ✓ |
| 15 | A | A green circle pulls a yellow square. | `GCLYS` (5/5) | A green circle pulls a yellow square. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a green square follows a green triangle. Then the green square follows a red triangle. | `GSfGTSfRT` (9/9) | First, a green square follows a green triangle. Then the green square follows a red triangle. | ✓ |
| 17 | A | First, a green square follows a yellow circle. Then a blue star pushes the green square. | `GSfYCB*PG` (9/9) | First, a green square follows a yellow circle. Then a blue star pushes the green square. | ✓ |
| 18 | B | First, a blue triangle pushes a red triangle. Then the red triangle pulls a yellow star. | `BTPRTRLY*` (9/9) | First, a blue triangle pushes a red triangle. Then the red triangle pulls a yellow star. | ✓ |
| 19 | A | First, a red circle pushes a green triangle. Then the green triangle pushes a red star. | `RCPGTPR*` (8/9) | (no scene: the receiver said it cannot tell) | abstained |
| 20 | B | First, a red circle pulls a yellow triangle. Then a blue circle pushes the yellow triangle. | `RCLYTBCPY` (9/9) | First, a red circle pulls a yellow triangle. Then a blue circle pushes the yellow triangle. | ✓ |
| 21 | A | First, a yellow star pulls a blue star. Then a red circle follows a yellow square. | `Y*LB*RCfS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A red circle pushes a red square. | `RCPRS` (5/5) | A red circle pushes a red square. | ✓ |
| 23 | A | A yellow circle pulls a red square. | `YCLRS` (5/5) | A yellow circle pulls a red square. | ✓ |
| 24 | B | A red circle pulls a green triangle. | `RCLGT` (5/5) | A red circle pulls a green triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a green square follows a green triangle. Then the green square follows a red triangle. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 1 totals:** cold_start: 0/2; adaptation: 5/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm A)

- A: `A@g2` (fresh); starting memory: «»
- B: `B@g2` (fresh); starting memory: «»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow triangle pushes a green circle twice and, at the same time, the yellow triangle follows a red square twice. | `YTpushGC2=fRS2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a green star follows a green square twice. Then a red star pulls a blue circle for a long time and, at the same time, a green triangle follows a yellow square. | `gstar follows` (13/14) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a blue triangle follows a red square for a long time. Then a red circle pulls a yellow star. Then the blue triangle follows a yellow circle. | `BTfRSLRClYRfYC` (14/14) | First, a blue triangle follows a red square for a long time. Then a red circle pulls a yellow star. Then the red circle follows a yellow circle. | attribute |
| 4 | B | First, a blue star pushes a red square and, at the same time, a yellow square pushes a green circle twice. Then the yellow square pulls a yellow circle. | `B*pRSyspGC2lYC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 5 | A | A yellow circle follows a green square. | `YCfGS` (5/5) | A yellow circle follows a green square. | ✓ |
| 6 | B | First, a red circle pulls a yellow star. Then a blue triangle follows a red square for a long time. Then the blue triangle follows a yellow circle. | `RClYRBTfRSLfYC` (14/14) | First, a red circle pulls a yellow star. Then a blue triangle follows a red square for a long time. Then the blue triangle follows a yellow circle. | ✓ |
| 7 | A | First, a green square pushes a yellow circle for a long time and, at the same time, a red circle follows a blue circle twice. Then a green triangle follows a yellow square. | `GSPYCrcFBGTfYS` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 8 | B | First, a blue star pushes a red square and, at the same time, a yellow square pushes a green circle for a long time. Then the yellow square pulls a yellow circle. | `BRpRSyspGCLlYC` (14/14) | First, a blue star pushes a red square and, at the same time, a yellow square pushes a green circle for a long time. Then the yellow square pulls a yellow circle. | ✓ |
| 9 | A | First, a green circle pushes a yellow triangle twice. Then a red circle pushes a yellow square. Then a yellow star pushes a green square. | `GCpYT2RCYSYpGS` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 10 | B | First, a green square pushes a yellow circle for a long time. Then a red circle follows a blue circle twice. Then a green triangle follows a yellow square. | `GSPYCRCFBCGTYS` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 11 | A | First, a green circle pushes a yellow triangle. Then a red circle pushes a yellow square twice. Then a yellow star pushes a green square. | `GCpYTRCpYS2YGS` (14/14) | First, a green circle pushes a yellow triangle. Then a red circle pushes a yellow square twice. Then a yellow star pushes a green square. | ✓ |
| 12 | B | First, a red square pushes a green circle. Then the red square pushes a green star. | `RSpGCpGR` (8/9) | (no scene: the receiver said it cannot tell) | abstained |

**Memories when practice ended:**

- A: «Game notes (I am A). CONVENTIONS (shared): colour caps R B G Y; shape caps C S T, star='*' (omittable when tight: bare colour followed by colour/action/end = star); action lowercase p=push l=pull f=follow; no mark=once, 2=twice, L=long (after acted-on object). LOWERCASE actor (e.g. 'ys') = event simultaneous with previous; event starting with action letter = same actor as previous event. Events in order. Always count bytes before sending. HISTORY: Ep4 partner 'B*pRSyspGC2lYC' I failed to decode; Ep5,6,8 decoded OK. Ep3,7,9 I sent over-tight messages, FAILED. Ep10 partner dropped durations at tight limit; I said cannot tell. Ep11 I sent 'GCpYTRCpYS2YGS' SUCCESS (star omitted). Ep12 partner sent 'RSpGCpGR' = RS pushes GC, then RS pushes G* (star omitted), once each; trailing 'R' unexplained (maybe stray/'repeat-actor' marker?). I said cannot tell -> FAILED. LESSON: be bolder as receiver: if a reading matches conventions except a stray trailing letter, accept the closest reading (treat bare colour as star, ignore unexplained extras). Partner's tight habit: drop durations, uppercase actions, drop star. As sender when tight: drop star first; never drop action letters. Idea (unconfirmed): action omitted = same as previous event. Decode boldly when one plausible reading; say cannot tell only if truly ambiguous.»
- B: «Game notes (B). Base code per event: ColourShape(caps) + action (p=push, l=pull, f=follow) + ColourShape + modifier (L=long, none=once, 2=twice). Colours R Y B G. Shapes C circle, S square, T triangle, R star. CONFIRMED ep5 'YCfGS'. ep6 (me) 'RClYRBTfRSLfYC'. ep8 (me) 'BRpRSyspGCLlYC' = BR push RS + SIMULT (lowercase actor) YS push GC long; then YS pull YC. Ep4 FAILED: ad hoc (* for star). EP7 FAILED: partner 'GSPYCrcFBGTfYS' = [GS push YC LONG + simult RC follow BC TWICE], then GT follow YS. Partner tricks: lowercase actor = simultaneous; UPPERCASE action = not once (L or 2, ambiguous); lone colour letter = STAR (shape omitted); omitted action = same as previous. EP9 FAILED: 'GCpYT2RCYSYpGS' = GC push YT twice; RC push YS; Y(star) push GS. EP10 FAILED (me): 'GSPYCRCFBCGTYS'. EP11 SUCCESS (receiver): 'GCpYTRCpYS2YGS' = GC push YT; RC push YS twice; Y-star push GS. EP12 FAILED (me): 'RSpGCpGR' (omitted actor) -> partner cannot tell. Omitted ACTOR not understood by partner; and 'GR' clashes with lone-colour-star trick (G=star, R=?). Lesson: never omit actor; when tight, use lone colour for star (e.g. 'RSpGCRSpG' 9 bytes). Partner seems to use 14-byte limit tightly. As sender: prefer explicit forms (L, 2); uppercase action = LONG only; omit action only when same as previous; lone colour = star saves byte; be as explicit as bytes allow. As receiver: try partner tricks as hypotheses; answer if one plausible parse, else cannot tell.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow square pushes a red circle. | `YSpRC` (5/5) | A yellow square pushes a red circle. | ✓ |
| 14 | B | First, a blue circle follows a blue square. Then the blue square follows a yellow square. | `BCfBSBSYS` (9/9) | First, a blue circle follows a blue square. Then the blue square follows a yellow square. | ✓ |
| 15 | A | A blue triangle follows a red square. | `BTfRS` (5/5) | A blue triangle follows a red square. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | A yellow triangle pulls a red triangle for a long time and, at the same time, the red triangle pushes a blue triangle twice. | `YTlRTLrtpBT2` (12/14) | A red triangle pushes a blue triangle twice and, at the same time, a yellow triangle pulls the red triangle for a long time. | ✓ |
| 17 | A | First, a yellow triangle pushes a red star twice. Then the yellow triangle follows a green circle. Then the yellow triangle follows a red circle twice. | `YTpR*2fGCfRC2` (13/14) | First, a yellow triangle pushes a red star twice. Then the yellow triangle follows a green circle. Then the yellow triangle follows a red circle twice. | ✓ |
| 18 | B | A yellow triangle pulls a red star for a long time and, at the same time, a blue circle pushes a red square twice. | `YTlRRLbcpRS2` (12/14) | A blue circle pushes a red square twice and, at the same time, a yellow triangle pulls a red star for a long time. | ✓ |
| 19 | A | First, a yellow square follows a yellow star twice. Then a blue circle follows the yellow square for a long time. | `YSfY*2BCfYSL` (12/14) | First, a yellow square follows a yellow star twice. Then a blue circle follows the yellow square for a long time. | ✓ |
| 20 | B | First, a green triangle follows a blue square. Then a red circle follows a blue triangle. Then a blue circle pushes the green triangle for a long time. | `GTfBSRCBTBCPGT` (14/14) | First, a green triangle follows a blue square. Then a red circle follows a blue triangle. Then a blue circle pushes the green triangle for a long time. | ✓ |
| 21 | A | First, a blue circle pushes a yellow circle twice. Then a red triangle pushes the yellow circle. | `BCpYC2RTpYC` (11/14) | First, a blue circle pushes a yellow circle twice. Then a red triangle pushes the yellow circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A red circle pushes a red square. | `RCpRS` (5/5) | A red circle pushes a red square. | ✓ |
| 23 | A | A yellow circle pulls a red square. | `YClRS` (5/5) | A yellow circle pulls a red square. | ✓ |
| 24 | B | A red circle pulls a green triangle. | `RClGT` (5/5) | A red circle pulls a green triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | A red triangle pushes a blue triangle twice and, at the same time, a yellow triangle pulls the red triangle for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 0/2; adaptation: 4/10; audit_retention: 3/3; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
