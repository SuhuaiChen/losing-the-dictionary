# Transcript: 20261208-014157_A_en_s151_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm A)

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

- A: «GAME NOTES (I am A). Roles alternate: odd eps I send, even eps I receive. Next: ep9 send, ep10 receive.
Ep1 FAIL: sent 'RTlGC' (limit 5) before code agreed; partner cannot tell.
Ep2 OK: partner 'BClBS' = blue circle pulls blue square.
Ep3 OK: I sent 'GTfRT'.
Ep4 OK: partner 'RTlRC'.
Ep5 OK: I sent 'YClBS'.
Ep6 OK: partner sent 'BTfY*' = blue triangle follows yellow star. PARTNER USES * FOR STAR (not X).
Ep7 OK: I sent 'GCfRT' = green circle follows red triangle.
Ep8 OK: partner 'BTfYT' = blue triangle follows yellow triangle.
SHARED CODE: 5 chars = ActorColour ActorShape Action TargetColour TargetShape.
Colours uppercase: R red, B blue, G green, Y yellow.
Shapes uppercase: C circle, S square, T triangle, star = * (use * when sending). Accept X or * as star when receiving.
Actions lowercase: p pushes, l pulls, f follows.
Multi-event scenes: concatenate 5-char blocks in event order, no separator.
If limit larger, still use code (proven).
As receiver: decode with this code; if message doesn't fit, say cannot tell. Record any new partner conventions here.»
- B: «Game: scenes = one event, actor acts on target. Limit 5 bytes so far (ep1-8).
Shared code (works): [Colour][Shape][action][Colour][Shape], 5 chars.
Colours: R=red, B=blue, G=green, Y=yellow. Shapes: C=circle, S=square, T=triangle, *=star (used '*' in ep6, success; partner understood). As receiver accept * or A as star. Actions lowercase: l=pulls, p=pushes, f=follows.
As receiver: decode with this scheme and answer confidently when it fits; don't say cannot tell on a well-formed code. If partner uses unknown star symbol, interpret as star if it's the only leftover shape.
As sender: same scheme, e.g. 'BTfY*' = blue triangle follows yellow star.
If limit grows and multiple events appear, concatenate 5-char groups in order (separate by space/comma if bytes allow).
Log: ep1 receiver, fail (said cannot tell on RTlGC). ep2 sender ok 'BClBS'. ep3 receiver ok 'GTfRT'. ep4 sender ok 'RTlRC'. ep5 receiver ok 'YClBS'. ep6 sender ok 'BTfY*'. ep7 receiver ok 'GCfRT'. ep8 sender ok 'BTfYT'. Even eps = I'm sender; odd = receiver. ep9 likely receiver.»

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

**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm A)

- A: `A@g1` (fresh); starting memory: «»
- B: `B@g1` (fresh); starting memory: «»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue star pulls a blue circle. Then a yellow circle pulls a green star. | `pull:bsbc` (9/9) | A blue square pulls a blue circle. | wrong_event_count |
| 2 | B | First, a yellow circle follows a green triangle. Then a red square follows the green triangle. | `YC,RSfGT` (8/9) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a green square pushes a blue triangle. Then the blue triangle follows a yellow circle. | `GSpBTfYC` (8/9) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | First, a blue square pushes a green star. Then a green triangle pulls a green square. | `BSpG*TlGS` (9/9) | First, a blue square pushes a green star. Then the green star pulls a green square. | attribute |
| 5 | A | First, a blue star pulls a blue square. Then a red square pulls a green square. | `B*lSRSlGS` (9/9) | First, a blue star pulls a blue square. Then a red square pulls a green square. | ✓ |
| 6 | B | A red circle pulls a yellow circle. | `RClYC` (5/5) | A red circle pulls a yellow circle. | ✓ |
| 7 | A | First, a yellow star pushes a blue star. Then the yellow star pulls a red circle. | `Y*pB*YlRC` (9/9) | First, a yellow star pushes a blue star. Then the yellow star pulls a red circle. | ✓ |
| 8 | B | A yellow circle pushes a green star. | `YCpG*` (5/5) | A yellow circle pushes a green star. | ✓ |
| 9 | A | First, a green square pushes a blue circle. Then a blue triangle follows a yellow circle. | `GSpBCTfYC` (9/9) | First, a green square pushes a blue circle. Then a blue triangle follows a yellow circle. | ✓ |
| 10 | B | First, a yellow star pulls a red circle. Then the yellow star pushes a blue star. | `Y*lRCYpB*` (9/9) | First, a yellow star pulls a red circle. Then the yellow star pushes a blue star. | ✓ |
| 11 | A | First, a blue star follows a blue square. Then a red square pulls a green square. | `B*fSRSlGS` (9/9) | First, a blue star follows a blue square. Then a red square pulls a green square. | ✓ |
| 12 | B | First, a green star pushes a blue square. Then a green triangle pulls a green square. | `G*pBSGTlS` (9/9) | First, a green star pushes a blue square. Then a green triangle pulls a green square. | ✓ |

**Memories when practice ended:**

- A: «Game notes (I am A). SHARED CODE: colour R/B/G/Y, shape C=circle S=square T=triangle *=star. Action p=push l=pull f=follow. Event = ActorColour ActorShape action TargetColour TargetShape, e.g. BSpG* (5 bytes). Events left to right, no separator. Full 2 events = 10 bytes. Compression when limit 9 (inherit-colour rule: shape letter with no colour before it takes most recent preceding colour letter): (a) 2nd actor = first target object -> omit it, action letter follows directly: 'GSpBTfYC' = GS push BT, then BT follows YC. (b) 2nd actor colour = 1st target colour -> drop colour: 'BSpG*TlGS' = BS push G*, then GT pulls GS. (c) target colour = actor colour -> drop target colour: 'B*lSRSlGS' = B* pulls BS, then RS pulls GS. (d) 2nd actor = first actor object -> colour letter only, then action: Ep10 'Y*lRCYpB*' = Y* pulls RC, then Y* pushes B* (worked). Parse: after action letter, shape = target w/ inherited colour; after complete event: action letter = previous target acts; colour+action = previous actor with that colour acts; shape = new actor w/ inherited colour. Message over limit fails; pick any valid compression. History: Ep3 fail (code unlearned). Ep4 fail receiver misread. Ep5,6,8,9,10 ok. Partner uses code reliably. As receiver: parse strictly; if ambiguous say cannot tell (fixed rule), never guess. As sender: shortest code fitting limit; when limit large, full code.»
- B: «Game notes (I am B). Roles alternate: odd eps I receive, even eps I send. Code: Colour R/B/G/Y + Shape C=circle,S=square,T=triangle,*=star (letters disjoint). Action lowercase: p=pushes, l=pulls, f=follows. Event = Subject Action Object e.g. 'GSpBT'. Order left to right. CHAIN: event-1 object = event-2 subject, written once: 'GSpBTfYC' = GS pushes BT, then BT follows YC (Ep3 failed by saying cannot tell; decode chains!). Independent events: 'XXaYYZZbWW' (10 bytes). OBJECT COMPRESSION (Ep5,11 ok): object as shape only = same colour as its subject. 'B*fSRSlGS' = B* follows BS, then RS pulls GS. SHARED-SUBJECT (Ep7,10 ok): event-2 subject colour only = same object as event-1 subject. 'Y*lRCYpB*' = Y* pulls RC, then Y* pushes B*. NEW-SUBJECT SAME COLOUR AS PREV OBJECT (Ep9 ok): event-2 subject shape only = new object with colour of event-1 object. 'GSpBCTfYC' = GS pushes BC, then BT follows YC. Ep4 FAILED: 'BSpG*TlGS' (meant GT) partner read as chain. Avoid ambiguity; prefer full form when it fits. Parse rule: after action letter, shape directly -> object colour = subject colour; after event-1 object, shape directly -> event-2 subject colour = event-1 object colour; colour directly then action -> same subject; action directly after event-1 object -> chain. Single event full form 5 bytes ('YCpG*'). If no compression fits limit, pick most natural. As receiver: decode whenever message parses uniquely; else say cannot tell. Record: ep3,4 fail; ep5-11 ok.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red circle follows a red triangle. | `RCfRT` (5/5) | A red circle follows a red triangle. | ✓ |
| 14 | B | A blue square follows a yellow star. | `BSfY*` (5/5) | A blue square follows a yellow star. | ✓ |
| 15 | A | A yellow triangle pushes a green star. | `YTpG*` (5/5) | A yellow triangle pushes a green star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a yellow triangle follows a red star. Then a yellow star pulls a red triangle. | `YTfR*<>l` (8/9) | First, a yellow triangle follows a red star. Then the red star pulls the yellow triangle. | attribute |
| 17 | A | First, a red square pulls a blue circle. Then the blue circle pulls a blue star. | `RSlBCl*` (7/9) | First, a red square pulls a blue circle. Then the blue circle pulls a blue star. | ✓ |
| 18 | B | First, a yellow circle pulls a red square. Then a blue square follows a green triangle. | `YClRSBfGT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 19 | A | First, a blue circle pushes a blue star. Then a red star pushes the blue circle. | `BCp*R*pBC` (9/9) | First, a blue circle pushes a blue star. Then a red star pushes the blue circle. | ✓ |
| 20 | B | First, a blue square pushes a green circle. Then a blue circle pulls a blue star. | `BSpGCBCl*` (9/9) | First, a blue square pushes a green circle. Then a blue circle pulls a blue star. | ✓ |
| 21 | A | First, a yellow triangle pushes a green circle. Then the green circle follows a red triangle. | `YTpGCfRT` (8/9) | First, a yellow triangle pushes a green circle. Then the green circle follows a red triangle. | ✓ |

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

**Generation 1 totals:** cold_start: 0/2; adaptation: 8/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm A)

- A: `A@g2` (fresh); starting memory: «»
- B: `B@g2` (fresh); starting memory: «»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a yellow star pulls a yellow square. Then the yellow star follows a green square. Then the yellow square follows a blue circle twice. | `YSpYQfGQYQfBC2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A green circle pushes a green square twice and, at the same time, a blue square follows a yellow square twice. | `GCpGS2&BSfYS2` (13/14) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a blue star pushes a red star. Then a green square pulls a green star. Then the green square pulls a yellow square. | `B*pR*>GSPG*>YS` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | First, a green square pushes a yellow star for a long time. Then a blue square pushes the yellow star twice. | `GSpY*~>BSpY*2` (13/14) | First, a green square pushes a yellow star for a long time. Then a blue square pushes the yellow star twice. | ✓ |
| 5 | A | First, a yellow triangle follows a green square for a long time. Then the yellow triangle pulls a yellow star twice. Then the green square pushes a green circle. | `YTfGS~lY*2SpGC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 6 | B | First, a blue triangle follows a yellow square. Then a blue circle follows the yellow square. | `BTfYSBCfS` (9/9) | First, a blue triangle follows a yellow square. Then a blue circle follows the yellow square. | ✓ |
| 7 | A | First, a yellow triangle follows a green square for a long time and, at the same time, the yellow triangle pulls a yellow star twice. Then the green square pushes a green circle. | `YTfGS~&lY*2pGC` (14/14) | First, a yellow triangle follows a green square for a long time and, at the same time, the yellow triangle pulls a yellow star twice. Then the yellow triangle pushes a green circle. | attribute |
| 8 | B | First, a blue square pushes a yellow star twice. Then a green square pushes the yellow star for a long time. | `BSpY*2>GSpY*~` (13/14) | First, a blue square pushes a yellow star twice. Then a green square pushes the yellow star for a long time. | ✓ |
| 9 | A | First, a red square follows a yellow triangle for a long time. Then a green square follows the yellow triangle. | `RSfYT~>GSfYT` (12/14) | First, a red square follows a yellow triangle for a long time. Then a green square follows the yellow triangle. | ✓ |
| 10 | B | A blue star pulls a yellow star. | `B*PY*` (5/5) | A blue star pushes a yellow star. | relation |
| 11 | A | First, a blue star pushes a red star. Then a green square pulls a green star for a long time. Then the green square pulls a yellow square. | `B*pR*GSlG*~lYS` (14/14) | First, a blue star pushes a red star. Then a green square pulls a green star for a long time. Then the green square pulls a yellow square. | ✓ |
| 12 | B | First, a red square follows a yellow triangle. Then a green square follows the yellow triangle for a long time. | `RSfYT>GSfYT~` (12/14) | First, a red square follows a yellow triangle. Then a green square follows the yellow triangle for a long time. | ✓ |

**Memories when practice ended:**

- A: «Game notes (A). SHARED CODE (partner ep4,8,12; me ep9,11 success): event = actor colour+shape, verb, target colour+shape, optional suffix. Colours R B G Y (uppercase). Shapes S=square, *=star, C=circle, T=triangle. Verbs: p=push, l=pull, f=follow. Suffix: ~ = long time, 2 = twice, none = once. '>' = then, between events. Same time: '+' (not yet seen). Ex ep8: 'BSpY*2>GSpY*~' (13B). Ex ep9: 'RSfYT~>GSfYT' (12B). Ex ep12 (partner): 'RSfYT>GSfYT~' success. COMPRESSED (ep11 success, 14B limit, 3 events): 'B*pR*GSlG*~lYS' = no '>' separators (parse by pattern); event starting with a verb reuses previous event's actor. Suffix sits before next event. HISTORY: Ep3 me FAILED (inconsistent P/p). Ep5 me FAILED (bad improvised compression). Ep10 partner sent 'B*PY*' meaning blue star PULLS yellow star; I misread. => Partner may use UPPERCASE P = PULL. As receiver: P = pull, p = push, l = pull, f = follow. As sender: lowercase p push, l pull; never uppercase P. LESSONS: with room, use full code with '>'. Under tight limits drop '>' and reuse actor via verb-start (proven ep11). Untested: target-reuse; avoid unless agreed. As receiver: decode by code; if truly ambiguous, say cannot tell (fixed rule). Track new partner conventions here. Record: ep8-12 all success.»
- B: «Shared code: object = colour letter R,B,G,Y + shape letter (C circle, S square, T triangle, * star). Event = subject + action + object. Actions: p=pushes, l=pulls, f=follows. EP10 FAIL: I sent 'B*PY*' meaning pulls; receiver read P as pushes. NEVER use 'P' for pulls; ALWAYS use lowercase 'l'. As receiver, 'P' ambiguous (likely pushes for partner) - treat 'l' as pulls. Duration suffix after event: none=once, 2=twice, ~=long. Order: events concatenated = sequence ('>' optional separator). Simultaneity: '&' between two events = same time. Ellipsis: (a) event starting with action letter = same subject as previous event (usually); (b) known object may be referred to by shape letter only if unique; (c) only an object listed = same subject+action as previous. Ep7 'YTfGS~&lY*2pGC': third event subject was GS, I guessed YT: WRONG. Bare action after a simultaneous pair is ambiguous; say cannot tell if unclear. As sender: always name subject explicitly when it changes (shape letter suffices). Successes: ep3 'B*pR*>GSPG*>YS'; ep4 'GSpY*~>BSpY*2'; ep6 'BTfYSBCfS' (BT follows YS; BC follows YS); ep8 'BSpY*2>GSpY*~'; ep9 'RSfYT~>GSfYT'; ep11 'B*pR*GSlG*~lYS' (B* pushes R*; GS pulls G* long; GS pulls YS); ep12 'RSfYT>GSfYT~'. Under tight limits drop '>' and use shape-only refs (only if shape unique). Record new markers.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow triangle pushes a yellow circle. | `YTpYC` (5/5) | A yellow triangle pushes a yellow circle. | ✓ |
| 14 | B | First, a blue square pulls a yellow star. Then the yellow star follows a green star. | `BSlY**fG*` (9/9) | First, a blue square pulls a yellow star. Then the yellow star follows a green star. | ✓ |
| 15 | A | A red square follows a yellow star. | `RSfY*` (5/5) | A red square follows a yellow star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a red triangle follows a red star. Then the red star follows a red circle for a long time. Then the red circle follows the red star for a long time. | `RTfR**fRC~Cf*~` (14/14) | First, a red triangle follows a red star. Then the red star follows a red circle for a long time. Then the red circle follows the red star for a long time. | ✓ |
| 17 | A | A red star pushes a blue star for a long time and, at the same time, a blue triangle follows a green star for a long time. | `R*pB*~+BTfG*~` (13/14) | (no scene: the receiver said it cannot tell) | abstained |
| 18 | B | First, a red triangle pushes a green circle twice. Then a green star pulls a yellow circle for a long time. | `RTpGC2>G*lYC~` (13/14) | First, a red triangle pushes a green circle twice. Then a green star pulls a yellow circle for a long time. | ✓ |
| 19 | A | First, a blue circle follows a red star for a long time. Then a yellow triangle follows the red star twice. Then a green square pushes the red star for a long time. | `BCfR*~YTf2GSp~` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 20 | B | First, a yellow circle pushes a blue triangle for a long time. Then a yellow star pulls the yellow circle. | `YCpBT~>Y*lYC` (12/14) | First, a yellow circle pushes a blue triangle for a long time. Then a yellow star pulls the yellow circle. | ✓ |
| 21 | A | First, a blue triangle pulls a yellow circle twice. Then a yellow square follows the blue triangle and, at the same time, the blue triangle follows a blue circle for a long time. | `BTlYC2fBC~+YSf` (14/14) | (no scene: the receiver said it cannot tell) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A yellow star pulls a red square. | `Y*lRS` (5/5) | A yellow star pulls a red square. | ✓ |
| 23 | A | A green square pushes a yellow triangle. | `GSpYT` (5/5) | A green square pushes a yellow triangle. | ✓ |
| 24 | B | A yellow star follows a red circle. | `Y*fRC` (5/5) | A yellow star follows a red circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a red triangle follows a red star. Then the red star follows a red circle for a long time. Then the red circle follows the red star for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 0/2; adaptation: 6/10; audit_retention: 3/3; audit_novel: 3/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
