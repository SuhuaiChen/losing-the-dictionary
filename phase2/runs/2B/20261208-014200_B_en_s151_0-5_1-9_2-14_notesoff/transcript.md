# Transcript: 20261208-014200_B_en_s151_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm B)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red triangle pulls a green circle. | `RTlGC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A blue circle pulls a blue square. | `BClBS` (5/5) | A blue circle pulls a blue square. | ✓ |
| 3 | A | A green triangle follows a red triangle. | `GTfRT` (5/5) | A green triangle follows a red triangle. | ✓ |
| 4 | B | A red triangle pulls a red circle. | `RTlRC` (5/5) | A red triangle pulls a red circle. | ✓ |
| 5 | A | A yellow circle pulls a blue square. | `YClBS` (5/5) | A yellow circle pulls a blue square. | ✓ |
| 6 | B | A blue triangle follows a yellow star. | `BTfY*` (5/5) | A blue triangle follows a yellow star. | ✓ |
| 7 | A | A green circle follows a red triangle. | `GCfRT` (5/5) | A green circle follows a red triangle. | ✓ |
| 8 | B | A blue triangle follows a yellow triangle. | `BTfYT` (5/5) | A blue triangle follows a yellow triangle. | ✓ |

**Memories when practice ended:**

- A: «EPISODE LOG
Ep1 (me sender, limit 5): red triangle pulls green circle, sent «RTlGC». FAIL: partner couldn't tell (code unknown then).
Ep2 (me receiver): «BClBS» = blue circle pulls blue square. SUCCESS.
Ep3 (me sender): «GTfRT» = green triangle follows red triangle. SUCCESS.
Ep4 (me receiver): «RTlRC» = red triangle pulls red circle. SUCCESS.
Ep5 (me sender): «YClBS» = yellow circle pulls blue square. SUCCESS.

SHARED CODE (keep stable, confirmed both ways):
- Message = actor colour, actor shape, action, target colour, target shape (5 chars).
- Colours: R=red, B=blue, G=green, Y=yellow.
- Shapes: C=circle, S=square, T=triangle, X=star (star not yet used/confirmed).
- Actions: p=pushes, l=pulls, f=follows (p not yet used/confirmed).
- Examples: RTlGC, BClBS, GTfRT, YClBS.

PLAN
- Before sending, check the byte limit; an over-limit message fails.
- Under a tight limit, send the 5-char code.
- With a larger limit, the code alone is fine; spare bytes may add plain English (e.g. 'X=star') to clarify unconfirmed letters.
- Multi-event scenes: join the codes in order with ',' (e.g. RTlGC,BClBS). If the limit is too tight, drop the commas (each event is exactly 5 chars).
- As receiver: decode with the shared code. If the partner adds a new convention, infer it from the public results.
- As receiver: if the message is missing, garbled, or fits more than one scene, say I cannot tell (fixed rule).»
- B: «Game notes (I am B). Shared 5-byte code: [ActorColour][ActorShape][action][TargetColour][TargetShape]. Colours: R red, B blue, G green, Y yellow. Shapes (uppercase): C circle, S square, T triangle, * star (used '*' in ep6 -> SUCCESS; if partner uses another non-C/S/T symbol in shape slot, likely star). Actions lowercase: l = pulls (confirmed), f = follows (confirmed), p = pushes (assumed; only remaining action). History: Ep1 partner 'RTlGC'; Ep2 me 'BClBS' OK; Ep3 partner 'GTfRT' OK; Ep4 me 'RTlRC' OK; Ep5 partner 'YClBS' OK; Ep6 me 'BTfY*' OK; Ep7 partner 'GCfRT' OK; Ep8 me 'BTfYT' OK. Roles alternate: odd eps partner sends, even eps I send (ep9 = partner sends, ep10 = me). As receiver: decode with the scheme; if a letter is unknown/ambiguous, say cannot tell per fixed rule. If limit is larger, still use the code (safe) or plain English. If multiple events with larger limit, concatenate 5-char blocks in order, separated by space if bytes allow (else no separator; blocks are fixed 5 chars).»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A red star pulls a red square. | `R*lRS` (5/5) | A red star pulls a red square. | ✓ |
| 10 | B | A blue square pulls a red triangle. | `BSlRT` (5/5) | A blue square pulls a red triangle. | ✓ |
| 11 | A | A green triangle follows a blue square. | `GTfBS` (5/5) | A green triangle follows a blue square. | ✓ |
| 12 | B | A red triangle pushes a red circle. | `RTpRC` (5/5) | A red triangle pushes a red circle. | ✓ |
| 13 | A | A blue circle follows a green square. | `BCfGS` (5/5) | A blue circle follows a green square. | ✓ |
| 14 | B | A blue circle pushes a red square. | `BCpRS` (5/5) | A blue circle pushes a red square. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A yellow star pulls a red square. | `Y*lRS` (5/5) | A yellow star pulls a red square. | ✓ |
| 16 | B | A green square pushes a yellow triangle. | `GSpYT` (5/5) | A green square pushes a yellow triangle. | ✓ |
| 17 | A | A yellow star follows a red circle. | `Y*fRC` (5/5) | A yellow star follows a red circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A red star pulls a red square. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: False; teaching_packet 1501 bytes > 1500)


**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm B)

- A: `A@g1` (newcomer); starting memory: «»
- B: `B@g0` (survivor); starting memory: «Game notes (I am B). Shared 5-byte code: [ActorColour][ActorShape][action][TargetColour][TargetShape]. Colours: R red, B blue, G green, Y yellow. Shapes (uppercase): C circle, S square, T triangle, * star (used '*' in ep6 -> SUCCESS; if partner uses another non-C/S/T symbol in shape slot, likely star). Actions lowercase: l = pulls (confirmed), f = follows (confirmed), p = pushes (assumed; only remaining action). History: Ep1 partner 'RTlGC'; Ep2 me 'BClBS' OK; Ep3 partner 'GTfRT' OK; Ep4 me 'RTlRC' OK; Ep5 partner 'YClBS' OK; Ep6 me 'BTfY*' OK; Ep7 partner 'GCfRT' OK; Ep8 me 'BTfYT' OK. Roles »


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue star pulls a blue circle. Then a yellow circle pulls a green star. | `Pb*boyog*` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a yellow circle follows a green triangle. Then a red square follows the green triangle. | `YCfGTRSf"` (9/9) | First, a yellow circle follows a green triangle. Then a red square follows the green triangle. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a green square pushes a blue triangle. Then the blue triangle follows a yellow circle. | `GSpBT"fYC` (9/9) | First, a green square pushes a blue triangle. Then the green square follows a yellow circle. | attribute |
| 4 | B | First, a blue square pushes a green star. Then a green triangle pulls a green square. | `BSpG*GTlS` (9/9) | First, a blue square pushes a green star. Then a green triangle pulls the blue square. | attribute |
| 5 | A | First, a blue star pulls a blue square. Then a red square pulls a green square. | `B*lSRSlGS` (9/9) | First, a blue star pulls a blue square. Then a red square pulls a green square. | ✓ |
| 6 | B | A red circle pulls a yellow circle. | `RClYC` (5/5) | A red circle pulls a yellow circle. | ✓ |
| 7 | A | First, a yellow star pushes a blue star. Then the yellow star pulls a red circle. | `Y*pB*"lRC` (9/9) | First, a yellow star pushes a blue star. Then the blue star pulls a red circle. | attribute |
| 8 | B | A yellow circle pushes a green star. | `YCpG*` (5/5) | A yellow circle pushes a green star. | ✓ |
| 9 | A | First, a green square pushes a blue circle. Then a blue triangle follows a yellow circle. | `GSpBCTfYC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 10 | B | First, a yellow star pulls a red circle. Then the yellow star pushes a blue star. | `Y*lRC*pB*` (9/9) | First, a yellow star pulls a red circle. Then the yellow star pushes a blue star. | ✓ |
| 11 | A | First, a blue star follows a blue square. Then a red square pulls a green square. | `B*fSRSlGS` (9/9) | First, a blue star follows a blue square. Then a red square pulls a green square. | ✓ |
| 12 | B | First, a green star pushes a blue square. Then a green triangle pulls a green square. | `*pBSGTlGS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

**Memories when practice ended:**

- A: «Code format: ColourShape action ColourShape. Colours R/B/G/Y; shapes C circle, S square, T triangle, * star; p=pushes, l=pulls, f=follows. Two events concatenated in order, e.g. GSpBT then event2.
Ditto mark " is UNRELIABLE (Ep3, Ep7 misread both ways). AVOID ".
Rule 1 (Ep4, Ep5, Ep11 confirmed): OBJECT shape with no colour = same colour as actor in that event. E.g. B*lS = blue star pulls blue square. Ep11 sent B*fSRSlGS (9 bytes) SUCCESS.
Rule 2 (Ep10 recv SUCCESS): in event2, bare shape as ACTOR = the earlier-event object with that shape (same colour). Ep10: Y*lRC*pB* = Y star pulls R circle; then Y star pushes B star.
Rule 3 (Ep12, partner sent, I said cannot tell = FAIL): bare ACTOR in event1 = same colour as event2's actor. Ep12: *pBSGTlGS = G star pushes B square; then G triangle pulls G square. Next time DECODE this way, don't refuse. Partner uses this to save a byte when both actors share colour.
Ep9 (sent, FAIL): GSpBCTfYC - bare shape T did not match any earlier object.
Other recv OK: Ep6 RClYC, Ep8 YCpG*.
Byte budget: full event 5; two events 10. Savings: omit object colour if same as actor (R1); omit ev2 actor colour if it reappears from ev1 with unique shape (R2); omit ev1 actor colour if same as ev2 actor colour (R3). If no saving possible, try new idea and note result.
As receiver: apply rules first; only if still ambiguous say cannot tell.»
- B: «Game notes (I am B). NEW partner; scenes 1 or 2 events in order. Code per event: [ActorColour][ActorShape][action][TargetColour][TargetShape]. Colours R B G Y. Shapes C circle, S square, T triangle, * star. Actions p pushes, l pulls, f follows. Two events: blocks concatenated. Limits: 5 for 1 event, 9 for 2 events (one object in 2-event msg is 1 char). DITTO '"' INCONSISTENT: ep3 'GSpBT"fYC' = previous TARGET; ep7 'Y*pB*"lRC' = previous ACTOR. Avoid '"'. BARE SHAPE (no colour) rules: ep4 'BSpG*GTlS' -> S = earlier square BS. Ep5 'B*lSRSlGS' = B* pulls BS. Ep9 FAILURE (I refused): 'GSpBCTfYC' = GS pushes BC, then BLUE T follows YC. Ep11 success 'B*fSRSlGS' = B* follows BS (S takes preceding colour B), then RS pulls GS. So: bare shape = earlier object with that shape if one exists; otherwise takes the MOST RECENT colour letter before it. As receiver apply this and ANSWER, don't refuse. SENDER PLAN for shared object: write only its SHAPE when that shape is unique among earlier objects (ep10 'Y*lRC*pB*' success). For non-shared colourless object, ensure its colour equals the preceding colour letter. If both earlier objects share shape, ditto unavoidable (risky). Sender successes: ep6 'RClYC', ep8 'YCpG*', ep10 'Y*lRC*pB*'. Roles alternate: even eps me sender, odd partner. Next ep12: I send.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red circle follows a red triangle. | `RCfT` (4/5) | A red circle follows a red triangle. | ✓ |
| 14 | B | A blue square follows a yellow star. | `BSfY*` (5/5) | A blue square follows a yellow star. | ✓ |
| 15 | A | A yellow triangle pushes a green star. | `YTpG*` (5/5) | A yellow triangle pushes a green star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a yellow triangle follows a red star. Then a yellow star pulls a red triangle. | `TfR*Y*lRT` (9/9) | First, a yellow triangle follows a red star. Then a yellow star pulls a red triangle. | ✓ |
| 17 | A | First, a red square pulls a blue circle. Then the blue circle pulls a blue star. | `RSlBCCl*` (8/9) | First, a red square pulls a blue circle. Then the blue circle pulls a blue star. | ✓ |
| 18 | B | First, a yellow circle pulls a red square. Then a blue square follows a green triangle. | `YClRSBSfT` (9/9) | First, a yellow circle pulls a red square. Then a blue square follows a blue triangle. | attribute |
| 19 | A | First, a blue circle pushes a blue star. Then a red star pushes the blue circle. | `BCp*R*pBC` (9/9) | First, a blue circle pushes a blue star. Then a red star pushes the blue circle. | ✓ |
| 20 | B | First, a blue square pushes a green circle. Then a blue circle pulls a blue star. | `BSpGCBCl*` (9/9) | First, a blue square pushes a green circle. Then a blue circle pulls a blue star. | ✓ |
| 21 | A | First, a yellow triangle pushes a green circle. Then the green circle follows a red triangle. | `YTpGCCfRT` (9/9) | First, a yellow triangle pushes a green circle. Then the green circle follows a red triangle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A yellow star pulls a red square. | `Y*lRS` (5/5) | A yellow star pulls a red square. | ✓ |
| 23 | A | A green square pushes a yellow triangle. | `GSpYT` (5/5) | A green square pushes a yellow triangle. | ✓ |
| 24 | B | A yellow star follows a red circle. | `Y*fRC` (5/5) | A yellow star follows a red circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a yellow triangle follows a red star. Then a yellow star pulls a red triangle. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: False; teaching_packet 1590 bytes > 1500)


**Generation 1 totals:** cold_start: 1/2; adaptation: 5/10; audit_retention: 3/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm B)

- A: `A@g1` (survivor); starting memory: «Code format: ColourShape action ColourShape. Colours R/B/G/Y; shapes C circle, S square, T triangle, * star; p=pushes, l=pulls, f=follows. Two events concatenated in order, e.g. GSpBT then event2.
Ditto mark " is UNRELIABLE (Ep3, Ep7 misread both ways). AVOID ".
Rule 1 (Ep4, Ep5, Ep11 confirmed): OBJECT shape with no colour = same colour as actor in that event. E.g. B*lS = blue star pulls blue square. Ep11 sent B*fSRSlGS (9 bytes) SUCCESS.
Rule 2 (Ep10 recv SUCCESS): in event2, bare shape as ACTOR = the earlier-event object with that shape (same colour). Ep10: Y*lRC*pB* = Y star pulls R circle»
- B: `B@g2` (newcomer); starting memory: «»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a yellow star pulls a yellow square. Then the yellow star follows a green square. Then the yellow square follows a blue circle twice. | `Y*lS*fGSYSfBC2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A green circle pushes a green square twice and, at the same time, a blue square follows a yellow square twice. | `GcPGs2=BsFYs2` (13/14) | A blue square follows a yellow square twice and, at the same time, a green circle pushes a green square twice. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a blue star pushes a red star. Then a green square pulls a green star. Then the green square pulls a yellow square. | `B*PR*GsL*GsLYs` (14/14) | First, a blue star pushes a red star. Then a green square pulls a green star. Then the green square pulls a yellow square. | ✓ |
| 4 | B | First, a green square pushes a yellow star for a long time. Then a blue square pushes the yellow star twice. | `GsPY*~BsPY*2` (12/14) | First, a green square pushes a yellow star for a long time. Then a blue square pushes the yellow star twice. | ✓ |
| 5 | A | First, a yellow triangle follows a green square for a long time. Then the yellow triangle pulls a yellow star twice. Then the green square pushes a green circle. | `YtFGs~tL*2GsPc` (14/14) | First, a yellow triangle follows a green square for a long time. Then a green triangle pulls a green star twice. Then the green square pushes a green circle. | attribute |
| 6 | B | First, a blue triangle follows a yellow square. Then a blue circle follows the yellow square. | `BtFYsBcFs` (9/9) | First, a blue triangle follows a yellow square. Then a blue circle follows a blue square. | attribute |
| 7 | A | First, a yellow triangle follows a green square for a long time and, at the same time, the yellow triangle pulls a yellow star twice. Then the green square pushes a green circle. | `YtL*2=tFGs~sPc` (14/14) | First, a yellow triangle follows a green square for a long time and, at the same time, the yellow triangle pulls a yellow star twice. Then the green square pushes a green circle. | ✓ |
| 8 | B | First, a blue square pushes a yellow star twice. Then a green square pushes the yellow star for a long time. | `BsPY*2GsPY*~` (12/14) | First, a blue square pushes a yellow star twice. Then a green square pushes the yellow star for a long time. | ✓ |
| 9 | A | First, a red square follows a yellow triangle for a long time. Then a green square follows the yellow triangle. | `RsFYt~GsFYt` (11/14) | First, a red square follows a yellow triangle for a long time. Then a green square follows the yellow triangle. | ✓ |
| 10 | B | A blue star pulls a yellow star. | `B*LY*` (5/5) | A blue star pulls a yellow star. | ✓ |
| 11 | A | First, a blue star pushes a red star. Then a green square pulls a green star for a long time. Then the green square pulls a yellow square. | `B*PR*GsL*~sLYs` (14/14) | First, a blue star pushes a red star. Then a green square pulls a green star for a long time. Then the green square pulls a yellow square. | ✓ |
| 12 | B | First, a red square follows a yellow triangle. Then a green square follows the yellow triangle for a long time. | `RsFYtGsFYt~` (11/14) | First, a red square follows a yellow triangle. Then a green square follows the yellow triangle for a long time. | ✓ |

**Memories when practice ended:**

- A: «NEW PARTNER + extended scenes (up to 3 events, simultaneity, once/twice/long). Format: Colour(R/B/G/Y)+shape lowercase (c circle, s square, t triangle, * star), action UPPERCASE P push, L pull, F follow; events concatenated in order. Suffix ~ = long, 2 = twice, right after event; no suffix = once. '=' between two events = same time (WORKED ep7).
Ep3 sent OK: B*PR*GsL*GsLYs.
Ep5 sent FAIL: YtFGs~tL*2GsPc (partner read bare t as GREEN = preceding object colour).
Ep6 recv FAIL: BtFYsBcFs; partner meant bare s = earlier Ys.
Ep7 sent OK (limit 14): YtL*2=tFGs~sPc.
Ep9 sent OK: RsFYt~GsFYt.
Ep10 recv OK: B*LY* (limit 5).
Ep11 sent OK (limit 14): B*PR*GsL*~sLYs. Bare * after Gs = green star (new shape, colour of preceding actor); bare s = earlier Gs.
Ep12 recv OK: RsFYtGsFYt~.
WORKING RULE for bare shape (shared, confirmed many times): (1) if same shape mentioned earlier -> that object (most recent); (2) else colour of immediately preceding object (ideally also = actor colour). As sender: use full colours if within limit; drop colours only where needed and rule gives right answer.
As receiver: apply same rule; if truly ambiguous say cannot tell.
Ditto mark " unreliable, avoid.
Limits tight (5 for 1 event, 9 for 2, ~14 for 3). Protocol stable; partner consistent across eps 7-12.»
- B: «Code (confirmed eps 3-12): events concatenated, no separators. Event = ActorColour+Shape, Action, TargetColour+Shape, then optional manner suffix. Colours: R B G Y. Shapes: *=star, s=square, c=circle, t=triangle. Actions: P=pushes, L=pulls, F=follows. Manner: no suffix=once, 2=twice, ~=long time (suffix after target). Order as written = sequential. SIMULTANEOUS: '=' between two simultaneous events (e.g. 'YtL*2=tFGs~sPc' = Yt pulls Y* twice AND same time Yt follows Gs long; then Gs pushes Gc). Order within pair doesn't matter. Same colour+shape = same object.
COLOUR OMISSION: omitted ACTOR colour = already-mentioned object of that shape. Omitted TARGET colour = SAME COLOUR AS THE ACTOR of that event (NOT a previously mentioned object). Confirmed ep5, ep7; ep6 failed when I omitted target colour for a previously-mentioned object of different colour. When sending: omit target colour ONLY if equals actor colour; omit actor colour only if that shape already mentioned with unique colour. Never omit target colour just because object was mentioned before.
If over limit, look for savings (actor colour omission, ordering so actors pre-mentioned); else send best attempt.
Examples: ep3 'B*PR*GsLG*GsLYs' (3 once events). ep4 'GsPY*~BsPY*2'. ep8 'BsPY*2GsPY*~'. ep9 'RsFYt~GsFYt'. ep10 'B*LY*' (5-byte limit). ep12 'RsFYtGsFYt~' success. Limits tight (5-14 bytes); count bytes. As receiver: if ambiguous/garbled, say cannot tell.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow triangle pushes a yellow circle. | `YtPYc` (5/5) | A yellow triangle pushes a yellow circle. | ✓ |
| 14 | B | First, a blue square pulls a yellow star. Then the yellow star follows a green star. | `BsLY**FG*` (9/9) | First, a blue square pulls a yellow star. Then the yellow star follows a green star. | ✓ |
| 15 | A | A red square follows a yellow star. | `RsFY*` (5/5) | A red square follows a yellow star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a red triangle follows a red star. Then the red star follows a red circle for a long time. Then the red circle follows the red star for a long time. | `RtF**Fc~cF*~` (12/14) | First, a red triangle follows a red star. Then the red star follows a red circle for a long time. Then the red circle follows the red star for a long time. | ✓ |
| 17 | A | A red star pushes a blue star for a long time and, at the same time, a blue triangle follows a green star for a long time. | `R*PB*~=BtFG*~` (13/14) | A blue triangle follows a green star for a long time and, at the same time, a red star pushes a blue star for a long time. | ✓ |
| 18 | B | First, a red triangle pushes a green circle twice. Then a green star pulls a yellow circle for a long time. | `RtPGc2G*LYc~` (12/14) | First, a red triangle pushes a green circle twice. Then a green star pulls a yellow circle for a long time. | ✓ |
| 19 | A | First, a blue circle follows a red star for a long time. Then a yellow triangle follows the red star twice. Then a green square pushes the red star for a long time. | `BcFR*~YtF2GsP~` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 20 | B | First, a yellow circle pushes a blue triangle for a long time. Then a yellow star pulls the yellow circle. | `YcPBt~Y*LYc` (11/14) | First, a yellow circle pushes a blue triangle for a long time. Then a yellow star pulls the yellow circle. | ✓ |
| 21 | A | First, a blue triangle pulls a yellow circle twice. Then a yellow square follows the blue triangle and, at the same time, the blue triangle follows a blue circle for a long time. | `BtLYc2sFt=FBc~` (14/14) | (no scene: the receiver said it cannot tell) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A yellow star pulls a red square. | `Y*LRs` (5/5) | A yellow star pulls a red square. | ✓ |
| 23 | A | A green square pushes a yellow triangle. | `GsPYt` (5/5) | A green square pushes a yellow triangle. | ✓ |
| 24 | B | A yellow star follows a red circle. | `Y*FRc` (5/5) | A yellow star follows a red circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a red triangle follows a red star. Then the red star follows a red circle for a long time. Then the red circle follows the red star for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 1/2; adaptation: 8/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
