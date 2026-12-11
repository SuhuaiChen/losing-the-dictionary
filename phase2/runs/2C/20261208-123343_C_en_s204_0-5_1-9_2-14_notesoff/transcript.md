# Transcript: 20261208-123343_C_en_s204_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm C)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star follows a red circle. | `R*FRC` (5/5) | A red star follows a red circle. | ✓ |
| 2 | B | A red square follows a yellow square. | `RSFYS` (5/5) | A red square follows a yellow square. | ✓ |
| 3 | A | A blue square follows a green square. | `BSFGS` (5/5) | A blue square follows a green square. | ✓ |
| 4 | B | A yellow star pushes a blue triangle. | `Y*PBT` (5/5) | A yellow star pushes a blue triangle. | ✓ |
| 5 | A | A red star follows a red square. | `R*FRS` (5/5) | A red star follows a red square. | ✓ |
| 6 | B | A blue star follows a green square. | `B*FGS` (5/5) | A blue star follows a green square. | ✓ |
| 7 | A | A red star pushes a blue triangle. | `R*PBT` (5/5) | A red star pushes a blue triangle. | ✓ |
| 8 | B | A red square follows a green square. | `RSFGS` (5/5) | A red square follows a green square. | ✓ |

**Memories when practice ended:**

- A: «5-char code, confirmed both directions. History: Ep1 I sent 'R*FRC' ok; Ep2 partner 'RSFYS' ok; Ep3 I 'BSFGS' ok; Ep4 partner 'Y*PBT' ok; Ep5 I 'R*FRS' ok; Ep6 partner 'B*FGS' ok; Ep7 I 'R*PBT' ok; Ep8 partner 'RSFGS' (red square follows green square) ok. Format: actor colour, actor shape, action, target colour, target shape. Colours: R=red, B=blue, G=green, Y=yellow. Shapes: C=circle, S=square, T=triangle, *=star (both use *). Actions: F=follows (confirmed), P=pushes (confirmed), L=pulls (assumed, untested; if partner uses an unknown action letter, say cannot tell). Limit so far 5 bytes. Keep code consistent. Multi-event scenes: concatenate 5-char blocks in order. As receiver, if ambiguous or garbled, say cannot tell. Roles alternate: odd eps I send, even eps partner sends. Next episode (9) I send.»
- B: «Game notes (I am B). Code (5 bytes): [actor colour][actor shape][action][patient colour][patient shape]. Colours R=red, B=blue, G=green, Y=yellow. Shapes: *=star, C=circle, S=square, T=triangle (all confirmed). Actions: F=follows (confirmed), P=pushes (confirmed ep4, ep7), L=pulls (assumed, untested; use L consistently). Ep1: received R*FRC, success. Ep2: sent RSFYS, success. Ep3: received BSFGS, success. Ep4: sent Y*PBT, success. Ep5: received R*FRS, success. Ep6: sent B*FGS, success. Ep7: received R*PBT, success. Ep8: sent RSFGS, success. Roles alternate: odd eps I receive, even eps I send (ep9 receiver, ep10 sender). If multiple events, concatenate 5-char blocks in order. As receiver: if message ambiguous/garbled, say cannot tell. Keep matching partner's conventions. If partner uses a different letter for pulls (e.g. U), adopt it.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A green square pulls a yellow triangle. | `GSLYT` (5/5) | A green square pulls a yellow triangle. | ✓ |
| 10 | B | A green triangle follows a blue circle. | `GTFBC` (5/5) | A green triangle follows a blue circle. | ✓ |
| 11 | A | A green circle follows a red star. | `GCFR*` (5/5) | A green circle follows a red star. | ✓ |
| 12 | B | A yellow circle pushes a yellow triangle. | `YCPYT` (5/5) | A yellow circle pushes a yellow triangle. | ✓ |
| 13 | A | A red triangle follows a yellow triangle. | `RTFYT` (5/5) | A red triangle follows a yellow triangle. | ✓ |
| 14 | B | A green circle pulls a blue star. | `GCLB*` (5/5) | A green circle pulls a blue star. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A blue triangle pushes a blue star. | `BTPB*` (5/5) | A blue triangle pushes a blue star. | ✓ |
| 16 | B | A yellow square pushes a red star. | `YSPR*` (5/5) | A yellow square pushes a red star. | ✓ |
| 17 | A | A yellow star follows a blue triangle. | `Y*FBT` (5/5) | A yellow star follows a blue triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A green square pulls a yellow triangle. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «First packet. It records the pair's 5-byte code (colour/shape/action/colour/shape; * = star; F/P/L actions) with examples, sender and receiver procedures, the multi-event concatenation rule, and the cannot-tell rule. This lets a new player match B immediately.»
- teaching packet: «Game notes. Your partner B already uses this code, which worked 8/8 times. Use it exactly.
Message = 5 characters: [actor colour][actor shape][action][target colour][target shape].
The actor (the one doing the action) always comes first.
Colours: R=red, B=blue, G=green, Y=yellow.
Shapes: C=circle, S=square, T=triangle, *=star (use * for star, because S means square).
Actions: F=follows, P=pushes, L=pulls.
Examples:
- R*FRC = a red star follows a red circle.
- Y*PBT = a yellow star pushes a blue triangle.
- RSFGS = a red square follows a green square.
- G*LBC = a green star pulls a blue circle.
As sender: write exactly the 5 characters with no spaces or extra text. If a scene has several events, concatenate the 5-char blocks in order.
As receiver: decode each position with the tables above and answer in the form 'A <colour> <shape> <action> a <colour> <shape>.' If the message is garbled, the wrong length, or uses a letter not in the tables, say you cannot tell; do not guess. If B clearly uses a different letter for pulls, adopt it.
Roles usually alternate between sender and receiver. B expects to receive in odd episodes and send in even ones; follow whatever role you are given.»
- language state: «Established 5-byte code (gen 1, 8/8 successes, both directions): [actor colour][actor shape][action][target colour][target shape]. Colours: R=red, B=blue, G=green, Y=yellow. Shapes: C=circle, S=square, T=triangle, *=star (S is square, so star uses *). Actions: F=follows (confirmed), P=pushes (confirmed), L=pulls (agreed by both but untested). Order is always actor first and target second. Examples: R*FRC = red star follows red circle; Y*PBT = yellow star pushes blue triangle. Both players' notes agree: if there are multiple events, concatenate the 5-char blocks in order. Both say that, as receiver, a garbled message or one with an unknown letter gets 'cannot tell'. B will adopt the partner's letter for pulls if it differs, but L is the default. Roles alternated, with A sending odd episodes and B sending even ones. B expects to receive on odd episodes. The limit so far is 5 bytes, and the code fits exactly. No inconsistencies have been observed.»
- improver text carried with it: «Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions the players actually used, and where they were inconsistent or failed. Pay special attention to whether the pulls code (L) was used and confirmed, and to any change in byte limit or scene type (e.g. multiple events, new attributes). If the limit changes, design a compact extension compatible with the existing 5-char code and teach it explicitly. Update the language state so that it records the established conventions accurately and concisely. Write the teaching packet so that a new player who has never played can, from the packet alone, send and understand messages the way the current players do, for the kinds of scenes introduced most recently and for those from earlier generations. Include concrete examples. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow star pulls a blue star. | `Y*<B*` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A yellow triangle pushes a yellow star. | `YTPY*` (5/5) | A yellow triangle pushes a yellow star. | ✓ |
| 3 | A | A yellow circle pushes a blue circle. | `YC>BC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | A green triangle pushes a blue triangle. | `GTPBT` (5/5) | (no scene: the receiver said it cannot tell) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow star pulls a blue star. | `Y*LB*` (5/5) | A yellow star pulls a blue star. | ✓ |
| 2 | B | A yellow triangle pushes a yellow star. | `YTPY*` (5/5) | A yellow triangle pushes a yellow star. | ✓ |
| 3 | A | A yellow circle pushes a blue circle. | `YCPBC` (5/5) | A yellow circle pushes a blue circle. | ✓ |
| 4 | B | A green triangle pushes a blue triangle. | `GTPBT` (5/5) | A green triangle pushes a blue triangle. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 1, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1195}}


**Generation 0 totals:** adaptation: 8/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm C)

- A: `A@g1` (newcomer); starting memory: «Game notes. Your partner B already uses this code, which worked 8/8 times. Use it exactly.
Message = 5 characters: [actor colour][actor shape][action][target colour][target shape].
The actor (the one doing the action) always comes first.
Colours: R=red, B=blue, G=green, Y=yellow.
Shapes: C=circle, S=square, T=triangle, *=star (use * for star, because S means square).
Actions: F=follows, P=pushes, L=pulls.
Examples:
- R*FRC = a red star follows a red circle.
- Y*PBT = a yellow star pushes a blue triangle.
- RSFGS = a red square follows a green square.
- G*LBC = a green star pulls a blue circle.»
- B: `B@g0` (survivor); starting memory: «Game notes (I am B). Code (5 bytes): [actor colour][actor shape][action][patient colour][patient shape]. Colours R=red, B=blue, G=green, Y=yellow. Shapes: *=star, C=circle, S=square, T=triangle (all confirmed). Actions: F=follows (confirmed), P=pushes (confirmed ep4, ep7), L=pulls (assumed, untested; use L consistently). Ep1: received R*FRC, success. Ep2: sent RSFYS, success. Ep3: received BSFGS, success. Ep4: sent Y*PBT, success. Ep5: received R*FRS, success. Ep6: sent B*FGS, success. Ep7: received R*PBT, success. Ep8: sent RSFGS, success. Roles alternate: odd eps I receive, even eps I send (»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a red triangle pulls a green circle. Then the green circle pulls a blue triangle. | `RTLGCLBT` (8/9) | First, a red triangle pulls a green circle. Then the green circle pulls a blue triangle. | ✓ |
| 2 | B | First, a red circle pulls a red star. Then the red star pulls a yellow triangle. | `RCLR*LYT` (8/9) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a blue circle pulls a yellow star. Then a red star pushes a red triangle. | `BCLY*R*PT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | A yellow triangle pulls a green square. | `YTLGS` (5/5) | A yellow triangle pulls a green square. | ✓ |
| 5 | A | First, a blue circle pulls a yellow star. Then the blue circle pushes a red triangle. | `BC:LY*PRT` (9/9) | First, a blue circle pulls a yellow star. Then the blue circle pushes a red triangle. | ✓ |
| 6 | B | First, a red triangle follows a red star. Then a red circle follows a yellow square. | `RTF*RCFYS` (9/9) | First, a red triangle follows a red star. Then a red circle follows a yellow square. | ✓ |
| 7 | A | A yellow triangle pushes a blue square. | `YTPBS` (5/5) | A yellow triangle pushes a blue square. | ✓ |
| 8 | B | First, a red circle follows a yellow square. Then a red triangle follows a red star. | `RCFYSRTF*` (9/9) | First, a red circle follows a yellow square. Then a red triangle follows a red star. | ✓ |
| 9 | A | First, a green circle follows a yellow star. Then a red triangle pulls a blue triangle. | `GCFY*RTLB` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 10 | B | First, a blue square follows a red star. Then a yellow circle follows a green circle. | `BSFR*YCFG` (9/9) | First, a blue square follows a red star. Then a yellow circle follows a green circle. | ✓ |
| 11 | A | First, a green circle pulls a yellow star. Then a red triangle pulls a blue triangle. | `GCLY*RTLB` (9/9) | First, a green circle pulls a yellow star. Then a red triangle pulls a blue triangle. | ✓ |
| 12 | B | First, a blue square follows a red star. Then a green circle follows a yellow circle. | `BSFR*GCFY` (9/9) | First, a blue square follows a red star. Then a green circle follows a yellow circle. | ✓ |

**Memories when practice ended:**

- A: «Game notes. Partner B uses this code; it has worked 11/11 times. Use it exactly.
One event = 5 chars: [actor colour][actor shape][action][target colour][target shape]. Actor first.
Colours: R=red, B=blue, G=green, Y=yellow. Shapes: C=circle, S=square, T=triangle, *=star. Actions: F=follows, P=pushes, L=pulls. Colour and shape letters are disjoint, so omitted letters are parseable.
Examples: R*FRC = red star follows red circle. YTLGS = yellow triangle pulls green square.
Two events: concatenate the two blocks in order (10 chars), first event first.
SHORT FORM 1 (ep5, limit 9, OK): same actor in both events: actor+':'+action1 target1+action2 target2. BC:LY*PRT = blue circle pulls yellow star, then pushes red triangle.
SHORT FORM 2 (ep6, B sent, OK): target colour OMITTED when same as actor colour. RTF*RCFYS = red triangle follows red star, then red circle follows yellow square. Parse: after action letter, if next char is a shape (C,S,T,*), target colour = actor colour. Use this as sender when limit <10 and some event has same-colour actor/target.
Untested idea if neither fits: second actor = first target as 'XXaYY>bZZ'.
Always check byte limit; * and : are 1 byte each.
As receiver: answer 'A <colour> <shape> <action> a <colour> <shape>.' Two events: 'First ... Then ...'. Accept full, ':' form, or omitted-colour form. If garbled, ambiguous, or unknown letters, say you cannot tell; do not guess. If B clearly uses a new marker, adopt it.
Roles alternate; follow the role given.»
- B: «Game notes (I am B). Code (5 bytes per event): [actor colour][actor shape][action][patient colour][patient shape]. Colours R=red, B=blue, G=green, Y=yellow. Shapes: *=star, C=circle, S=square, T=triangle. Actions: F=follows, P=pushes, L=pulls. Two events: concatenate blocks in order. NEW PARTNER: I send on even eps, receive on odd. Conv A: patient colour omitted if equal to actor colour (RTF* = red triangle follows red star): after action, a shape char means patient colour = actor colour. Conv B: ':' after first actor = second event has same actor; then ev1 action+patient, ev2 action+patient (BC:LY*PRT = blue circle pulls yellow star, then blue circle pushes red triangle). Conv C: patient shape omitted if equal to actor shape: after patient colour, if next is a colour letter or end of message, patient shape = actor shape (GCFY*RTLB = green circle follows yellow star, then red triangle pulls blue triangle). Ep3 BCLY*R*PT = red star pushes red triangle (failed). Successes: ep4 YTLGS, ep6 RTF*RCFYS, ep7 YTPBS, ep8 RCFYSRTF*, ep10 BSFR*YCFG (C, sender), ep11 GCLY*RTLB (C, receiver), ep12 BSFR*GCFY (C, sender). As sender with tight limit (two events in 9 bytes): use A, B or C. If none fits, maybe marker for second actor = first patient, risky. As receiver: try A/B/C and any single consistent parse before saying cannot tell; only say cannot tell if truly ambiguous/garbled.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow circle follows a yellow star. | `YCFY*` (5/5) | A yellow circle follows a yellow star. | ✓ |
| 14 | B | A yellow triangle pushes a yellow square. | `YTPYS` (5/5) | A yellow triangle pushes a yellow square. | ✓ |
| 15 | A | A green star pushes a blue triangle. | `G*PBT` (5/5) | A green star pushes a blue triangle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a blue circle pulls a blue star. Then a red triangle pushes a blue triangle. | `BCL*RTPB` (8/9) | First, a blue circle pulls a blue star. Then a red triangle pushes a blue triangle. | ✓ |
| 17 | A | First, a blue circle follows a yellow triangle. Then a yellow star follows the blue circle. | `BCFYTY*F1` (9/9) | First, a blue circle follows a yellow triangle. Then a yellow star follows the blue circle. | ✓ |
| 18 | B | First, a blue star pushes a blue triangle. Then the blue star pulls a yellow star. | `B*PTB*LY*` (9/9) | First, a blue star pushes a blue triangle. Then the blue star pulls a yellow star. | ✓ |
| 19 | A | First, a red triangle pulls a green circle. Then the red triangle pushes the green circle. | `RT:LGCP` (7/9) | First, a red triangle pulls a green circle. Then the red triangle pushes the green circle. | ✓ |
| 20 | B | First, a red circle pulls a red star. Then a yellow square pulls a yellow circle. | `RCL*YSLC` (8/9) | First, a red circle pulls a red star. Then a yellow square pulls a yellow circle. | ✓ |
| 21 | A | First, a blue star pushes a blue triangle. Then a blue circle pushes a blue square. | `B*PTBCPS` (8/9) | First, a blue star pushes a blue triangle. Then a blue circle pushes a blue square. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A blue triangle pushes a blue star. | `BTPB*` (5/5) | A blue triangle pushes a blue star. | ✓ |
| 23 | A | A yellow square pushes a red star. | `YSPR*` (5/5) | A yellow square pushes a red star. | ✓ |
| 24 | B | A yellow star follows a blue triangle. | `Y*FBT` (5/5) | A yellow star follows a blue triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a blue circle pulls a blue star. Then a red triangle pushes a blue triangle. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: False; teaching_packet 1575 bytes > 1500)


**Generation 1 totals:** cold_start: 1/2; adaptation: 8/10; audit_retention: 3/3; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm C)

- A: `A@g1` (survivor); starting memory: «Game notes. Partner B uses this code; it has worked 11/11 times. Use it exactly.
One event = 5 chars: [actor colour][actor shape][action][target colour][target shape]. Actor first.
Colours: R=red, B=blue, G=green, Y=yellow. Shapes: C=circle, S=square, T=triangle, *=star. Actions: F=follows, P=pushes, L=pulls. Colour and shape letters are disjoint, so omitted letters are parseable.
Examples: R*FRC = red star follows red circle. YTLGS = yellow triangle pulls green square.
Two events: concatenate the two blocks in order (10 chars), first event first.
SHORT FORM 1 (ep5, limit 9, OK): same actor in»
- B: `B@g2` (newcomer); starting memory: «Game notes. Your partner B already uses this code, which worked 8/8 times. Use it exactly.
Message = 5 characters: [actor colour][actor shape][action][target colour][target shape].
The actor (the one doing the action) always comes first.
Colours: R=red, B=blue, G=green, Y=yellow.
Shapes: C=circle, S=square, T=triangle, *=star (use * for star, because S means square).
Actions: F=follows, P=pushes, L=pulls.
Examples:
- R*FRC = a red star follows a red circle.
- Y*PBT = a yellow star pushes a blue triangle.
- RSFGS = a red square follows a green square.
- G*LBC = a green star pulls a blue circle.»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A green star follows a green triangle twice and, at the same time, a yellow star pulls a green circle. | `G*FGT2=Y*LGC1` (13/14) | A green star follows a green triangle twice and, at the same time, a yellow star pulls a green circle. | ✓ |
| 2 | B | First, a red triangle pushes a green circle. Then a blue star pushes a yellow circle for a long time. | `RTPGCB*PYClong` (14/14) | First, a red triangle pushes a green circle. Then a blue star pushes a yellow circle for a long time. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a green square pushes a red triangle twice and, at the same time, a blue square pushes the red triangle. Then a green circle pushes the green square twice. | `GS2=BSPRTGCPS2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | A green circle follows a red triangle for a long time and, at the same time, the red triangle follows the green circle. | `GCFRTlong=TFC` (13/14) | A green circle follows a red triangle for a long time and, at the same time, the red triangle follows the green circle. | ✓ |
| 5 | A | First, a green square pushes a yellow square for a long time. Then a green circle follows a blue circle for a long time and, at the same time, a red circle pushes a blue star. | `GSpYGCfB=RCPB*` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 6 | B | A green circle follows a red triangle and, at the same time, the red triangle follows the green circle for a long time. | `GCFRT=TFClong` (13/14) | A green circle follows a red triangle and, at the same time, the red triangle follows the green circle for a long time. | ✓ |
| 7 | A | A blue triangle pulls a red star for a long time and, at the same time, the red star follows a green triangle. | `BTLR*long=*FGT` (14/14) | A blue triangle pulls a red star for a long time and, at the same time, the red star follows a green triangle. | ✓ |
| 8 | B | First, a blue square pushes a red triangle and, at the same time, a green square pushes the red triangle. Then a green circle pushes the green square twice. | `BS=GSPRTGCPGS2` (14/14) | First, a blue square pushes a red triangle and, at the same time, a green square pushes the red triangle. Then a green circle pushes the green square twice. | ✓ |
| 9 | A | First, a red star follows a green triangle. Then a blue triangle pulls the red star for a long time. | `R*FGT BTL*long` (14/14) | First, a red star follows a green triangle. Then a blue triangle pulls the red star for a long time. | ✓ |
| 10 | B | A yellow star follows a blue square. | `Y*FBS` (5/5) | A yellow star follows a blue square. | ✓ |
| 11 | A | First, a green circle follows a blue circle for a long time and, at the same time, a red circle pushes a blue star. Then a green square pushes a yellow square for a long time. | `GCfBC=RCPB*GSpY` (15/14) | — | budget_violation |
| 12 | B | First, a yellow square pushes a green triangle. Then the yellow square pulls a yellow star. | `YSPGTSLY*` (9/9) | First, a yellow square pushes a green triangle. Then the yellow square pulls a yellow star. | ✓ |

**Memories when practice ended:**

- A: «Game notes (partner B since ep3). Scenes: 1-3 events, each once/twice/long; two events may be simultaneous.
Base code: event = [actor colour][actor shape][action][target colour][target shape]. Colours R,B,G,Y. Shapes C,S,T,*=star. Actions P=pushes, L=pulls, F=follows. E.g. YTLGS = yellow triangle pulls green square.
Suffix 'long' = long time; '2' = twice; no suffix = once. '=' between events = simultaneous; plain concatenation or space = sequential (then).
Shortcuts: repeated object shortened to shape only when unique among earlier objects (e.g. '*' = the red star already named). New objects need colour+shape.
Shared actors: 'BS=GSPRT' = blue square AND simultaneously green square push red triangle.
Ep10 SUCCESS (received, limit 5): 'Y*FBS' = yellow star follows blue square (once).
Ep9 SUCCESS (sent, limit 14): 'R*FGT BTL*long'. Space as sequential separator works.
Ep8 SUCCESS (received): 'BS=GSPRTGCPGS2'.
Ep7 SUCCESS (sent): 'BTLR*long=*FGT'.
Ep3 FAILED: 'GS2=BSPRTGCPS2' too compressed (ambiguous shape-only refs).
If tight on bytes, maybe L-suffix for long (untested; prefer 'long'). Drop space before dropping clarity.
As receiver: decode; if ambiguous/garbled/unknown markers, say cannot tell (fixed rule). Answer format: 'First, a <colour> <shape> <action> a <colour> <shape> [twice/for a long time] and, at the same time, ... Then ...'.
Always check byte limit (UTF-8; * : = space 1 byte). Roles alternate; next ep (11) I likely send.»
- B: «Game notes (I am B; partner is A). Base code: 5-char block per event: [actor colour][actor shape][action][target colour][target shape]. Colours R,B,G,Y. Shapes C=circle,S=square,T=triangle,*=star. Actions P=push,L=pull,F=follow. Blocks concatenated in time order.
Modifiers: digit 2 = twice (after actor or at end of block). 'long' right after a block = that block for a long time. No marker = once. Modifier applies only to its own block.
'=' = simultaneous. Shared parts may be elided: 'GS2=BSPRT' = GS pushes RT twice AND same time BS pushes RT once. 'BS=GSPRT' = BS pushes RT once = GS pushes RT once.
Colour may be dropped for already-mentioned object when shape unique: 'GCPS2' = GC pushes the mentioned square twice. Star '*' alone = mentioned star. Space may separate blocks.
Verified successes: ep3 «GS2=BSPRTGCPS2»; ep4 'GCFRTlong=TFC'; ep6 «GCFRT=TFClong»; ep7 «BTLR*long=*FGT»; ep8 «BS=GSPRTGCPGS2»; ep9 «R*FGT BTL*long» (R* follows GT once; then BT pulls R* long; no '=' means sequential).
Receiver policy: decode generously using these conventions and scene rules (same action/pair never repeats); only say cannot tell if truly ambiguous.
Sender policy: blocks, '2' for twice, 'long' for long time (don't use L, L=pull; '~' unverified), '=' between simultaneous, drop repeated colour/elide shared parts to fit limit. Count bytes carefully vs limit (limits can be tight, e.g. 14).
Roles alternate; follow the role given.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A blue star pulls a red star. | `B*LR*` (5/5) | A blue star pulls a red star. | ✓ |
| 14 | B | First, a green star follows a blue square. Then a green square pushes the blue square. | `G*FBSGSPS` (9/9) | First, a green star follows a blue square. Then a green square pushes the blue square. | ✓ |
| 15 | A | A yellow square pushes a blue triangle. | `YSPBT` (5/5) | A yellow square pushes a blue triangle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a blue square pushes a red triangle. Then the red triangle pushes a red star for a long time. | `BSPRT TPR*long` (14/14) | First, a blue square pushes a red triangle. Then the red triangle pushes a red star for a long time. | ✓ |
| 17 | A | A green star pushes a blue square and, at the same time, a red square pushes the green star for a long time. | `G*PBS=RSP*long` (14/14) | A green star pushes a blue square and, at the same time, a red square pushes the green star for a long time. | ✓ |
| 18 | B | First, a yellow triangle follows a red triangle twice. Then a yellow star follows a green square. | `YT2FRT Y*FGS` (12/14) | First, a yellow triangle follows a red triangle twice. Then a yellow star follows a green square. | ✓ |
| 19 | A | First, a blue circle pulls a green square twice. Then a green triangle pulls a blue square for a long time. | `BCLGS2 GTLBSlg` (14/14) | First, a blue circle pulls a green square twice. Then a green triangle pulls a blue square for a long time. | ✓ |
| 20 | B | First, a yellow square pushes a red triangle twice. Then a red star pulls a yellow star twice. | `YSPRT2 R*LY*2` (13/14) | First, a yellow square pushes a red triangle twice. Then a red star pulls a yellow star twice. | ✓ |
| 21 | A | A green square pulls a red star and, at the same time, the green square follows a red triangle for a long time. | `GSLR*=SFRTlong` (14/14) | A green square follows a red triangle for a long time and, at the same time, the green square pulls a red star. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A blue triangle pushes a blue star. | `BTPB*` (5/5) | A blue triangle pushes a blue star. | ✓ |
| 23 | A | A yellow square pushes a red star. | `YSPR*` (5/5) | A yellow square pushes a red star. | ✓ |
| 24 | B | A yellow star follows a blue triangle. | `Y*FBT` (5/5) | A yellow star follows a blue triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a blue square pushes a red triangle. Then the red triangle pushes a red star for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 2/2; adaptation: 7/10; audit_retention: 3/3; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
