# Transcript: 20261208-112404_B_en_s201_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm B)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red triangle pulls a green circle. | `RTLGC` (5/5) | A red triangle pulls a green circle. | ✓ |
| 2 | B | A red square follows a yellow circle. | `RSFYC` (5/5) | A red square follows a yellow circle. | ✓ |
| 3 | A | A green circle pushes a blue square. | `GCPBS` (5/5) | A green circle pushes a blue square. | ✓ |
| 4 | B | A red triangle pulls a blue circle. | `RTLBC` (5/5) | A red triangle pulls a blue circle. | ✓ |
| 5 | A | A green square follows a yellow circle. | `GSFYC` (5/5) | A green square follows a yellow circle. | ✓ |
| 6 | B | A yellow square pushes a green triangle. | `YSPGT` (5/5) | A yellow square pushes a green triangle. | ✓ |
| 7 | A | A green circle pushes a blue circle. | `GCPBC` (5/5) | A green circle pushes a blue circle. | ✓ |
| 8 | B | A yellow triangle pushes a green triangle. | `YTPGT` (5/5) | A yellow triangle pushes a green triangle. | ✓ |

**Memories when practice ended:**

- A: «Game notes (I am A). Roles alternate: odd eps me sender, even eps me receiver. Ep1-8 all SUCCESS. Ep9 likely me sender.
Code (partner uses same): 5 chars = ActorColour ActorShape Action TargetColour TargetShape.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle S=square T=triangle. Star: not yet used; S taken by square, so plan A=star (or watch partner's usage; if partner uses another letter, adopt it).
Actions: L=pulls, P=pushes, F=follows.
Examples: RTLGC = red triangle pulls green circle; RSFYC (ep2); GCPBS = green circle pushes blue square (ep3, me); RTLBC (ep4); GSFYC (ep5, me); YSPGT (ep6, partner); GCPBC (ep7, me); YTPGT = yellow triangle pushes green triangle (ep8, partner, limit 5, success).
Note: P is action only at position 3, no conflict.
If multiple events appear, concatenate 5-char blocks in order (only if byte limit allows).
As receiver: decode with this code; if ambiguous or garbled, say cannot tell. If star appears with an unknown letter (e.g. A or other non-C/S/T), likely star.»
- B: «Code (confirmed ep1-8): 5 chars = ActorColour ActorShape Action PatientColour PatientShape. Colours R/B/G/Y. Shapes C=circle, T=triangle, S=square, star=X (my choice; partner hasn't shown star yet - watch, if partner uses other letter adopt it). Actions: L=pull, P=push, F=follow (all confirmed). Multiple events: concatenate 5-char blocks in order. History: ep1 recv 'RTLGC' ok; ep2 sent 'RSFYC' ok; ep3 recv 'GCPBS' ok; ep4 sent 'RTLBC' ok; ep5 recv 'GSFYC' ok; ep6 sent 'YSPGT' ok; ep7 recv 'GCPBC' ok; ep8 sent 'YTPGT' ok. Roles alternate: odd eps I'm receiver, even eps sender (ep9 receiver). As receiver, if message ambiguous/garbled, say cannot tell.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A green triangle follows a green square. | `GTFGS` (5/5) | A green triangle follows a green square. | ✓ |
| 10 | B | A red star pulls a red circle. | `R*LRC` (5/5) | A red star pulls a red circle. | ✓ |
| 11 | A | A yellow triangle pulls a blue star. | `YTLB*` (5/5) | A yellow triangle pulls a blue star. | ✓ |
| 12 | B | A red star follows a yellow circle. | `R*FYC` (5/5) | A red star follows a yellow circle. | ✓ |
| 13 | A | A blue square pushes a blue triangle. | `BSPBT` (5/5) | A blue square pushes a blue triangle. | ✓ |
| 14 | B | A blue square follows a red triangle. | `BSFRT` (5/5) | A blue square follows a red triangle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A yellow star pushes a yellow square. | `Y*PYS` (5/5) | A yellow star pushes a yellow square. | ✓ |
| 16 | B | A yellow triangle follows a yellow star. | `YTFY*` (5/5) | A yellow triangle follows a yellow star. | ✓ |
| 17 | A | A blue square follows a yellow circle. | `BSFYC` (5/5) | A blue square follows a yellow circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A green triangle follows a green square. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «First packet. Recorded the working 5-char code (colour,shape,action,colour,shape; R/B/G/Y, C/S/T, P/L/F). Resolved the untested star conflict (A planned A, B planned X) by fixing star=X to match B, who remains, with fallback reading of unknown shape letters as star. Added examples and receiver rule.»
- teaching packet: «Game notes. Partner B already uses this code; all 8 past messages succeeded.
Message = exactly 5 characters, uppercase, no spaces:
1 actor colour, 2 actor shape, 3 action, 4 target colour, 5 target shape.
Actor = the object doing the action; target = the object acted on.
Colours: R=red, B=blue, G=green, Y=yellow.
Shapes: C=circle, S=square, T=triangle, X=star (B uses X for star; always send X for star).
Actions: P=pushes, L=pulls, F=follows. (Position 3 is always the action, so P there means pushes, never a colour.)
Examples: RTLGC = red triangle pulls green circle. GCPBS = green circle pushes blue square. RSFYC = red square follows yellow circle. YTPGT = yellow triangle pushes green triangle. BXLRX = blue star pulls red star.
Answer as receiver in full words, e.g. 'A red square follows a yellow circle.'
If a scene has several events and bytes allow, concatenate 5-char blocks in order.
Receiver: decode by position. If a shape letter is not C/S/T but is X (or another unknown letter like A), it most likely means star. If the message is garbled, wrong length, or ambiguous, say you cannot tell instead of guessing.
Roles usually alternate sender/receiver each episode; check each episode.»
- language state: «Gen1 conventions (A+B, ep1-8 all success, limit 5 bytes). Message = 5 ASCII chars: ActorColour ActorShape Action TargetColour TargetShape. Colours R=red B=blue G=green Y=yellow. Shapes C=circle S=square T=triangle; star never appeared. B's memory sets star=X; A had planned star=A (conflict, never tested). Packet standardises star=X to match B, who stays. Actions P=pushes L=pulls F=follows (P only at position 3, so no clash with colours). Actor is the doer (first object in scene sentence). Both noted: multiple events -> concatenate 5-char blocks in order; unknown shape letter likely star. Roles alternated, A sent odd eps, B sent even eps. Examples: RTLGC, RSFYC, GCPBS, RTLBC, GSFYC, YSPGT, GCPBC, YTPGT.»
- improver text carried with it: «Development instructions (initial version).
Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions the players actually used, and where they were inconsistent or failed. Update the language state so that it records the established conventions accurately and concisely. Write the teaching packet so that a new player who has never played can, from the packet alone, send and understand messages the way the current players do, for the kinds of scenes introduced most recently and for those from earlier generations. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow square pushes a yellow circle. | `YS>YC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A green triangle pushes a blue square. | `GTPBS` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | A | A blue circle follows a green star. | `BCfG*` (5/5) | A blue circle follows a green star. | ✓ |
| 4 | B | A red triangle follows a red square. | `RTFRS` (5/5) | (no scene: the receiver said it cannot tell) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow square pushes a yellow circle. | `YSPYC` (5/5) | A yellow square pushes a yellow circle. | ✓ |
| 2 | B | A green triangle pushes a blue square. | `GTPBS` (5/5) | A green triangle pushes a blue square. | ✓ |
| 3 | A | A blue circle follows a green star. | `BCFGX` (5/5) | A blue circle follows a green star. | ✓ |
| 4 | B | A red triangle follows a red square. | `RTFRS` (5/5) | A red triangle follows a red square. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 1, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1201}}


**Generation 0 totals:** adaptation: 8/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm B)

- A: `A@g1` (newcomer); starting memory: «Game notes. Partner B already uses this code; all 8 past messages succeeded.
Message = exactly 5 characters, uppercase, no spaces:
1 actor colour, 2 actor shape, 3 action, 4 target colour, 5 target shape.
Actor = the object doing the action; target = the object acted on.
Colours: R=red, B=blue, G=green, Y=yellow.
Shapes: C=circle, S=square, T=triangle, X=star (B uses X for star; always send X for star).
Actions: P=pushes, L=pulls, F=follows. (Position 3 is always the action, so P there means pushes, never a colour.)
Examples: RTLGC = red triangle pulls green circle. GCPBS = green circle pushes»
- B: `B@g0` (survivor); starting memory: «Code (confirmed ep1-8): 5 chars = ActorColour ActorShape Action PatientColour PatientShape. Colours R/B/G/Y. Shapes C=circle, T=triangle, S=square, star=X (my choice; partner hasn't shown star yet - watch, if partner uses other letter adopt it). Actions: L=pull, P=push, F=follow (all confirmed). Multiple events: concatenate 5-char blocks in order. History: ep1 recv 'RTLGC' ok; ep2 sent 'RSFYC' ok; ep3 recv 'GCPBS' ok; ep4 sent 'RTLBC' ok; ep5 recv 'GSFYC' ok; ep6 sent 'YSPGT' ok; ep7 recv 'GCPBC' ok; ep8 sent 'YTPGT' ok. Roles alternate: odd eps I'm receiver, even eps sender (ep9 receiver). As»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a red triangle pulls a red star. Then a blue circle pushes the red star. | `RTLRXBCPX` (9/9) | First, a red triangle pulls a red star. Then a blue circle pushes the red star. | ✓ |
| 2 | B | First, a green circle follows a red star. Then a red triangle pushes the green circle. | `GCFRXRTP1` (9/9) | First, a green circle follows a red star. Then a red triangle pushes the green circle. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | A blue square follows a green triangle. | `BSFGT` (5/5) | A blue square follows a green triangle. | ✓ |
| 4 | B | First, a green star follows a yellow triangle. Then the yellow triangle pulls a blue star. | `GXFYT2LBX` (9/9) | First, a green star follows a yellow triangle. Then the yellow triangle pulls a blue star. | ✓ |
| 5 | A | First, a yellow triangle pushes a blue circle. Then the yellow triangle pushes a blue star. | `YTPBC1PBX` (9/9) | First, a yellow triangle pushes a blue circle. Then the yellow triangle pushes a blue star. | ✓ |
| 6 | B | First, a red triangle follows a green circle. Then the green circle pushes a blue star. | `RTFGC2PBX` (9/9) | First, a red triangle follows a green circle. Then the green circle pushes a blue star. | ✓ |
| 7 | A | First, a yellow triangle pushes a blue circle. Then a blue star pushes the yellow triangle. | `YTPBCBXP1` (9/9) | First, a yellow triangle pushes a blue circle. Then a blue star pushes the yellow triangle. | ✓ |
| 8 | B | First, a yellow triangle follows a blue circle. Then a green square pulls a green circle. | `YTFBCGSLC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 9 | A | First, a green star pushes a yellow triangle. Then the yellow triangle pulls a blue star. | `GXPYT2LBX` (9/9) | First, a green star pushes a yellow triangle. Then the yellow triangle pulls a blue star. | ✓ |
| 10 | B | A yellow square pulls a blue triangle. | `YSLBT` (5/5) | A yellow square pulls a blue triangle. | ✓ |
| 11 | A | First, a yellow triangle follows a blue circle. Then the blue circle pulls a green circle. | `YTFBC2LGC` (9/9) | First, a yellow triangle follows a blue circle. Then the blue circle pulls a green circle. | ✓ |
| 12 | B | First, a green circle pushes a blue star. Then a red triangle follows the green circle. | `GCPBXRTF1` (9/9) | First, a green circle pushes a blue star. Then a red triangle follows the green circle. | ✓ |

**Memories when practice ended:**

- A: «Game notes. Partner B uses this code; all past msgs succeeded (ep4 B: GXFYT2LBX; ep5 me: YTPBC1PBX; ep6 B: RTFGC2PBX; ep12 B: GCPBXRTF1, all success).
One event = 5 chars uppercase, no spaces: 1 actor colour, 2 actor shape, 3 action, 4 target colour, 5 target shape.
Actor = object doing the action; target = object acted on.
Colours: R=red, B=blue, G=green, Y=yellow.
Shapes: C=circle, S=square, T=triangle, X=star (always X for star).
Actions: P=pushes, L=pulls, F=follows (pos 3 is always the action).
Examples: RTLGC = red triangle pulls green circle. BSFGT = blue square follows green triangle.
Two events: if limit >=10, concatenate two 5-char blocks in order (RTLGCBSFGT).
Short form for 9-byte limit (confirmed both directions): when event 2 reuses an object from event 1, replace that object's 2 chars with a digit: 1 = event-1 actor, 2 = event-1 target. Digit can be in actor slot (2PBX) or target slot (RTF1 = red triangle follows event-1 actor, confirmed ep12). Both reused: e.g. 2F1 (3 chars) = target follows actor. Always check byte limit; never exceed.
Receiver: decode by position; answer in full words, e.g. 'First, a green star follows a yellow triangle. Then the yellow triangle pulls a blue star.' If garbled, wrong length, unresolvable, or ambiguous, say you cannot tell (fixed rule).
Roles usually alternate; check each episode (ep12 I received; next likely: I send).»
- B: «Code (confirmed with new partner): 5 chars = ActorColour ActorShape Action PatientColour PatientShape. Colours R/B/G/Y. Shapes C=circle, T=triangle, S=square, X=star. Actions: L=pull, P=push, F=follow. Two-event scenes: concatenate 5-char blocks in order (10 bytes). Compression when an object from event 1 reappears in event 2: replace that object's 2 chars with a digit: 1=event1 actor, 2=event1 patient. Digit works in actor or patient slot. Examples: 'GXFYT2LBX' = GX follows YT; then YT pulls BX. 'YTPBC1PBX' = YT pushes BC; then YT pushes BX. 'YTPBCBXP1' = YT pushes BC; then BX pushes YT. Both reused: 'GXFYT2L1' (8 bytes). Prefer full form when limit allows. History: old partner ep1-8 ok. New partner: ep3-7 ok; ep8 sent 'YTFBCGSLC' FAIL (no reuse, limit 9; I dropped repeated colour G, partner said cannot tell). ep9 recv 'GXPYT2LBX' ok. ep10 sent 'YSLBT' ok. ep11 recv 'YTFBC2LGC' ok. ep12 sent 'GCPBXRTF1' ok (digit in patient slot confirmed). Lesson: unannounced shortcuts fail. If limit 9 and no reuse, no agreed solution yet; watch if partner invents one as sender and adopt it. If I receive 9-byte two-event message with 4-char second block, maybe patient colour omitted = actor colour, but only accept if partner clearly uses it. Roles alternate: odd eps I receive, even eps I send (next ep13 I receive). As receiver, if ambiguous/garbled/over-limit, say cannot tell.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red star pushes a yellow triangle. | `RXPYT` (5/5) | A red star pushes a yellow triangle. | ✓ |
| 14 | B | A yellow circle pulls a blue star. | `YCLBX` (5/5) | A yellow circle pulls a blue star. | ✓ |
| 15 | A | A blue star pulls a red triangle. | `BXLRT` (5/5) | A blue star pulls a red triangle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a green square pulls a green triangle. Then a red triangle follows a blue square. | `GSLTRTFBS` (9/9) | First, a green square pulls a green triangle. Then a red triangle follows a blue square. | ✓ |
| 17 | A | First, a red triangle follows a blue circle. Then a blue square follows a yellow triangle. | `RTFBCBSYT` (9/9) | First, a red triangle follows a blue circle. Then a blue square follows a yellow triangle. | ✓ |
| 18 | B | First, a green triangle pulls a red circle. Then the red circle follows a red triangle. | `GTLRC2FRT` (9/9) | First, a green triangle pulls a red circle. Then the red circle follows a red triangle. | ✓ |
| 19 | A | First, a yellow star pushes a yellow circle. Then a red star pushes a yellow square. | `YXPCRXPYS` (9/9) | First, a yellow star pushes a yellow circle. Then a red star pushes a yellow square. | ✓ |
| 20 | B | First, a yellow star pushes a yellow triangle. Then a red star follows a green circle. | `YXPTRXFGC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 21 | A | First, a green square pushes a yellow star. Then a green triangle pushes a red circle. | `GSPYXTPRC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A yellow star pushes a yellow square. | `YXPYS` (5/5) | A yellow star pushes a yellow square. | ✓ |
| 23 | A | A yellow triangle follows a yellow star. | `YTFYX` (5/5) | A yellow triangle follows a yellow star. | ✓ |
| 24 | B | A blue square follows a yellow circle. | `BSFYC` (5/5) | A blue square follows a yellow circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a green square pulls a green triangle. Then a red triangle follows a blue square. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Shortened packet under limit. Records the 9-byte reuse-digit code (1=ev1 actor, 2=ev1 target, either slot) with examples, new-vs-same object rule, the ep8 failure (dropped colour), and how to read A's ep1 shape-only form. Fixed an example typo in the language state.»
- teaching packet: «Game notes. Partner A already uses this code (11 of 12 past episodes succeeded).
One event = 5 uppercase chars, no spaces: 1 actor colour, 2 actor shape, 3 action, 4 target colour, 5 target shape.
Actor = doer; target = object acted on.
Colours R=red B=blue G=green Y=yellow. Shapes C=circle S=square T=triangle X=star. Actions P=pushes L=pulls F=follows (pos 3 is always the action).
Example: BSFGT = a blue square follows a green triangle.
Two events in order: if limit >=10, concatenate two 5-char blocks.
If limit 9: an event-2 object that is the SAME object as in event 1 ('the ...') is replaced by a digit: 1 = event-1 actor, 2 = event-1 target, in either slot.
GXFYT2LBX = green star follows yellow triangle; then the yellow triangle pulls a blue star.
YTPBCBXP1 = yellow triangle pushes blue circle; then a blue star pushes the yellow triangle.
Both reused: GXFYT2L1 = ...; then the yellow triangle pulls the green star.
A full 2-char object in event 2 is a NEW object.
Never drop letters any other way (YTFBCGSLC failed). Never exceed the limit.
If you receive a 4-char second block with one shape letter missing its colour (RTLRXBCPX), it means the event-1 object of that shape (the red star), if only one has it.
Receiver: answer in full words, e.g. 'First, a green star follows a yellow triangle. Then the yellow triangle pulls a blue star.' If garbled or ambiguous, say you cannot tell.
Roles usually alternate; check each episode.»
- language state: «Gen2 (A+B, 12 eps, 11 ok). One event = 5 ASCII chars: ActorColour ActorShape Action TargetColour TargetShape. Colours R B G Y. Shapes C S T X(star). Actions P push, L pull, F follow. Two events: if limit>=10, concatenate two 5-char blocks. At limit 9 (all two-event tests this gen), reuse code: an event-2 object that is the same object as in event 1 is replaced by a digit: 1=ev1 actor, 2=ev1 target, in either slot. Confirmed: GXFYT2LBX, YTPBC1PBX, RTFGC2PBX, YTPBCBXP1, GXPYT2LBX, YTFBC2LGC, GCFRXRTP1, GCPBXRTF1. Both reused: 2F1 (8 bytes total, never tested). Ep1 pre-practice A sent RTLRXBCPX for 'blue circle pushes the red star' (target colour dropped; shape-only = reused ev1 object of that shape); B decoded ok, but A's memory does not record it; digit form (BCP2) is the standard. Failure ep8: B sent YTFBCGSLC for second event with NEW green circle (dropped repeated colour G); A said cannot tell. Unsolved: limit 9, two events, no reused object. No agreed scheme; A will reject improvised shortcuts. Packet tells newcomer to keep standard forms, decode digits, treat shape-only 4-char block as reuse only if exactly one ev1 object has that shape. Roles alternate; A sent odd eps in gen2.»
- improver text carried with it: «Development instructions (initial version).
Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions the players actually used, and where they were inconsistent or failed. Update the language state so that it records the established conventions accurately and concisely. Write the teaching packet so that a new player who has never played can, from the packet alone, send and understand messages the way the current players do, for the kinds of scenes introduced most recently and for those from earlier generations. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a blue star follows a yellow circle. Then a green triangle pushes the yellow circle. | `BXFYC+GTP` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | A | First, a red square follows a yellow triangle. Then the yellow triangle follows a green square. | `RSFYT2FGS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | B | First, a blue triangle follows a green circle. Then a yellow triangle follows the green circle. | `BTFGCYTF=` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | A | First, a yellow triangle follows a yellow circle. Then a blue star follows the yellow triangle. | `YTFYCBXF1` (9/9) | First, a yellow triangle follows a yellow circle. Then a blue star follows the yellow triangle. | ✓ |
| 5 | B | A blue star follows a blue square. | `BXFBS` (5/5) | A blue star follows a blue square. | ✓ |
| 6 | A | A red square pushes a yellow circle. | `RSPYC` (5/5) | A red square pushes a yellow circle. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a blue star follows a yellow circle. Then a green triangle pushes the yellow circle. | `BXFYCGTP2` (9/9) | First, a blue star follows a yellow circle. Then a green triangle pushes the yellow circle. | ✓ |
| 2 | A | First, a red square follows a yellow triangle. Then the yellow triangle follows a green square. | `RSFYT2FGS` (9/9) | First, a red square follows a yellow triangle. Then the yellow triangle follows a green square. | ✓ |
| 3 | B | First, a blue triangle follows a green circle. Then a yellow triangle follows the green circle. | `BTFGCYTF2` (9/9) | First, a blue triangle follows a green circle. Then a yellow triangle follows the green circle. | ✓ |
| 4 | A | First, a yellow triangle follows a yellow circle. Then a blue star follows the yellow triangle. | `YTFYCBXF1` (9/9) | First, a yellow triangle follows a yellow circle. Then a blue star follows the yellow triangle. | ✓ |
| 5 | B | A blue star follows a blue square. | `BXFBS` (5/5) | A blue star follows a blue square. | ✓ |
| 6 | A | A red square pushes a yellow circle. | `RSPYC` (5/5) | A red square pushes a yellow circle. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 3, "retention_exact": 2, "n": 6, "mean_bytes_success": 6.333333333333333, "packet_bytes": 1201}, "candidate": {"exact": 6, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.666666666666667, "packet_bytes": 1444}}


**Generation 1 totals:** cold_start: 2/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm B)

- A: `A@g1` (survivor); starting memory: «Game notes. Partner B uses this code; all past msgs succeeded (ep4 B: GXFYT2LBX; ep5 me: YTPBC1PBX; ep6 B: RTFGC2PBX; ep12 B: GCPBXRTF1, all success).
One event = 5 chars uppercase, no spaces: 1 actor colour, 2 actor shape, 3 action, 4 target colour, 5 target shape.
Actor = object doing the action; target = object acted on.
Colours: R=red, B=blue, G=green, Y=yellow.
Shapes: C=circle, S=square, T=triangle, X=star (always X for star).
Actions: P=pushes, L=pulls, F=follows (pos 3 is always the action).
Examples: RTLGC = red triangle pulls green circle. BSFGT = blue square follows green triangle.
»
- B: `B@g2` (newcomer); starting memory: «Game notes. Partner A already uses this code (11 of 12 past episodes succeeded).
One event = 5 uppercase chars, no spaces: 1 actor colour, 2 actor shape, 3 action, 4 target colour, 5 target shape.
Actor = doer; target = object acted on.
Colours R=red B=blue G=green Y=yellow. Shapes C=circle S=square T=triangle X=star. Actions P=pushes L=pulls F=follows (pos 3 is always the action).
Example: BSFGT = a blue square follows a green triangle.
Two events in order: if limit >=10, concatenate two 5-char blocks.
If limit 9: an event-2 object that is the SAME object as in event 1 ('the ...') is replaced»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue square pushes a green star twice. Then a yellow star follows the blue square and, at the same time, the blue square follows a blue circle. | `BSPPGX YXF1FBC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a green star pushes a blue star. Then a green square pushes the blue star for a long time. | `GXPBXGSP2 long` (14/14) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square twice. | `YTFBT1PRX2FFBS` (14/14) | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square twice. | ✓ |
| 4 | B | A green triangle follows a red circle for a long time and, at the same time, a yellow circle pushes the green triangle. | `GTFFFRC&YCP1` (12/14) | A green triangle follows a red circle for a long time and, at the same time, a yellow circle pushes the green triangle. | ✓ |
| 5 | A | First, a green circle pulls a blue square twice. Then a blue circle pulls the green circle. | `GCLLBSBCL1` (10/14) | First, a green circle pulls a blue square twice. Then a blue circle pulls the green circle. | ✓ |
| 6 | B | First, a green square pulls a yellow square. Then the yellow square pushes a red triangle. | `GSLYS2PRT` (9/9) | First, a green square pulls a yellow square. Then the yellow square pushes a red triangle. | ✓ |
| 7 | A | A yellow triangle pushes a red square twice and, at the same time, a yellow star pulls a blue square. | `YTPPRS&YXLBS` (12/14) | A yellow star pulls a blue square and, at the same time, a yellow triangle pushes a red square twice. | ✓ |
| 8 | B | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square. | `YTFBT1PRX2FBS` (13/14) | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square. | ✓ |
| 9 | A | A yellow circle pushes a green triangle for a long time and, at the same time, the green triangle follows a red circle. | `YCPPPGT&2FRC` (12/14) | A green triangle follows a red circle and, at the same time, a yellow circle pushes the green triangle for a long time. | ✓ |
| 10 | B | A green star pushes a green square. | `GXPGS` (5/5) | A green star pushes a green square. | ✓ |
| 11 | A | First, a yellow triangle pushes a red square twice. Then a yellow star pulls a blue square. | `YTPPRSYXLBS` (11/14) | First, a yellow triangle pushes a red square twice. Then a yellow star pulls a blue square. | ✓ |
| 12 | B | First, a blue circle pulls a green circle. Then the green circle pulls a blue square twice. | `BCLGC2LLBS` (10/14) | First, a blue circle pulls a green circle. Then the green circle pulls a blue square twice. | ✓ |

**Memories when practice ended:**

- A: «Game notes (new partner since scene extension; episode numbers restarted). Ep5 sent GCLLBSBCL1 (lim 14) ok. Ep6 recv GSLYS2PRT (lim 9) ok. Ep7 sent YTPPRS&YXLBS ok: '&' = simultaneous. Ep9 sent YCPPPGT&2FRC ok: tripled = long time. Ep10 recv GXPGS (lim 5) ok. Ep11 sent YTPPRSYXLBS (lim 14) ok: no separator = sequential, confirmed. Ep12 recv BCLGC2LLBS (lim 14) ok. Partner uses same code.
One event = actor colour, actor shape, action, target colour, target shape, uppercase, no spaces.
Colours: R=red, B=blue, G=green, Y=yellow. Shapes: C=circle, S=square, T=triangle, X=star. Actions: P=pushes, L=pulls, F=follows.
Frequency: single letter = once; doubled = twice; tripled = for a long time (all confirmed).
Reuse digit: 1 = event-1 actor, 2 = event-1 target, in actor or target slot (RTF1, 2PBX, 2F1). Digits always mean reuse, never frequency. For event 3, maybe 3/4 = event-2 actor/target (proposal, only if unambiguous).
Order: blocks concatenated in time order (no separator = sequential). Simultaneous: '&' between the two blocks; also accept '+'.
Always check byte limit; never exceed it. Use reuse digits to save bytes.
Receiver: decode by position; answer in full words, e.g. 'First, a green star follows a yellow triangle twice. Then the yellow triangle pulls a blue star.' If garbled, unresolvable, or ambiguous, say you cannot tell (fixed rule).
Roles alternate: ep12 received, ep13 likely I send.»
- B: «Game notes. Partner A uses this code (12 of 13 past episodes succeeded).
One event = 5 uppercase chars, no spaces: 1 actor colour, 2 actor shape, 3 action, 4 target colour, 5 target shape.
Colours R=red B=blue G=green Y=yellow. Shapes C=circle S=square T=triangle X=star. Actions P=pushes L=pulls F=follows.
Example: BSFGT = a blue square follows a green triangle.
Manner: plain = once. Doubled action letter = twice (YTPPRS = yellow triangle pushes red square twice; ep11 success). Long-time marker not yet seen; if sending, maybe tripled letter? Check partner's usage first.
Two events in order: concatenate blocks if limit allows.
If tight limit: an event-2 object SAME as in event 1 is replaced by a digit: 1 = event-1 actor, 2 = event-1 target, in either slot.
GXFYT2LBX = green star follows yellow triangle; then the yellow triangle pulls a blue star.
YTPBCBXP1 = ...; then a blue star pushes the yellow triangle.
A full 2-char object in event 2 is a NEW object.
Never drop letters any other way (YTFBCGSLC failed). Never exceed the limit.
If a 4-char second block has a shape letter missing its colour (RTLRXBCPX), it means the event-1 object of that shape, if unique.
Receiver: answer in full words, e.g. 'First, a yellow triangle pushes a red square twice. Then a yellow star pulls a blue square.' If garbled or ambiguous, say you cannot tell.
Roles usually alternate; check each episode.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red square pushes a yellow triangle. | `RSPYT` (5/5) | A red square pushes a yellow triangle. | ✓ |
| 14 | B | First, a blue square pushes a red square. Then the blue square follows the red square. | `BSPRS1F2` (8/9) | First, a blue square pushes a red square. Then the blue square follows the red square. | ✓ |
| 15 | A | A yellow square pulls a green circle. | `YSLGC` (5/5) | A yellow square pulls a green circle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | A blue circle pushes a blue square for a long time and, at the same time, a red star pulls a red triangle twice. | `BCPPPBS&RXLLRT` (14/14) | A blue circle pushes a blue square for a long time and, at the same time, a red star pulls a red triangle twice. | ✓ |
| 17 | A | First, a blue circle pulls a yellow triangle. Then the blue circle follows a blue triangle twice. | `BCLYT1FFBT` (10/14) | First, a blue circle pulls a yellow triangle. Then the blue circle follows a blue triangle twice. | ✓ |
| 18 | B | First, a yellow circle follows a yellow square twice. Then a yellow star pulls the yellow square. Then a blue square pulls a green star twice. | `YCfYSYXL2BSlGX` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 19 | A | First, a blue square pulls a yellow triangle and, at the same time, a yellow square pulls the yellow triangle twice. Then a green star follows the yellow triangle. | `BSL&YSLLYTGXF2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 20 | B | First, a red triangle pulls a green triangle. Then the red triangle pulls a red circle twice. | `RTLGT1LLRC` (10/14) | First, a red triangle pulls a green triangle. Then the red triangle pulls a red circle twice. | ✓ |
| 21 | A | First, a blue square pulls a blue circle for a long time. Then a green square pushes the blue circle. | `BSLLLBCGSP2` (11/14) | First, a blue square pulls a blue circle for a long time. Then a green square pushes the blue circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A yellow star pushes a yellow square. | `YXPYS` (5/5) | A yellow star pushes a yellow square. | ✓ |
| 23 | A | A yellow triangle follows a yellow star. | `YTFYX` (5/5) | A yellow triangle follows a yellow star. | ✓ |
| 24 | B | A blue square follows a yellow circle. | `BSFYC` (5/5) | A blue square follows a yellow circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | A red star pulls a red triangle twice and, at the same time, a blue circle pushes a blue square for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 0/2; adaptation: 10/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
