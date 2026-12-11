# Transcript: 20261208-120920_C_en_s203_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm C)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow star pushes a yellow circle. | `YSpYC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A yellow star pulls a red star. | `YSlRS` (5/5) | A yellow star pulls a red star. | ✓ |
| 3 | A | A blue square pulls a red circle. | `BQlRC` (5/5) | A blue square pulls a red circle. | ✓ |
| 4 | B | A red square pushes a blue circle. | `RQpBC` (5/5) | A red square pushes a blue circle. | ✓ |
| 5 | A | A blue star pulls a red star. | `BSlRS` (5/5) | A blue star pulls a red star. | ✓ |
| 6 | B | A yellow square pushes a yellow circle. | `YQpYC` (5/5) | A yellow square pushes a yellow circle. | ✓ |
| 7 | A | A blue square pulls a green circle. | `BQlGC` (5/5) | A blue square pulls a green circle. | ✓ |
| 8 | B | A red square pushes a blue star. | `RQpBS` (5/5) | A red square pushes a blue star. | ✓ |

**Memories when practice ended:**

- A: «Game notes (I am A). Ep1: sent 'YSpYC' (5-byte limit) for yellow star pushes yellow circle. FAILED: partner said cannot tell (code undefined then). Ep2 (receiver): 'YSlRS' SUCCESS. Ep3 (sender): 'BQlRC' SUCCESS. Ep4 (receiver): 'RQpBC' SUCCESS. Ep5 (sender): 'BSlRS' SUCCESS. Ep6 (receiver): 'YQpYC' SUCCESS. Ep7 (sender): 'BQlGC' SUCCESS. Ep8 (receiver): 'RQpBS' = red square pushes blue star. SUCCESS. Code is stable and shared. Next episode (9) I am likely sender (roles alternate). ESTABLISHED CODE (use it): 5 chars = actor colour, actor shape, action, target colour, target shape. Colours upper: R/B/G/Y. Shapes upper: C=circle, S=star, T=triangle (not yet seen but natural), Q=square. Actions lower: p=push, l=pull, f=follow (f not yet seen in use). If a scene has multiple events and the limit allows, concatenate 5-char blocks in order (separate with a space if bytes allow). As receiver: decode by this code. Accept a new letter only if it is the only reasonable reading; otherwise say cannot tell. Adopt any new letters the partner uses.»
- B: «Game notes (I am B). Shared 5-byte code: [Colour][Shape][action][Colour][Shape]. Colours R,B,G,Y. Shapes C=circle, Q=square (CONFIRMED), T=triangle, S=star. Actions lowercase p=pushes (confirmed), l=pulls (confirmed), f=follows (not yet seen, assumed). Ep1 (A sent 'YSpYC'): I said cannot tell -> failure. Lesson: decode the compact code confidently. Ep2 (I 'YSlRS'): success. Ep3 (A 'BQlRC'): success. Ep4 (I 'RQpBC'): success. Ep5 (A 'BSlRS'): success. Ep6 (I 'YQpYC'): success. Ep7 (A 'BQlGC'): success. Ep8 (I 'RQpBS'): success. If multiple events ever appear, concatenate 5-char blocks in order if the limit allows. Only say cannot tell if the message is truly garbled or ambiguous. Roles alternate: odd eps A sends, I receive; even eps I send. Next: ep9 A sends, I receive.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A blue square follows a yellow triangle. | `BQfYT` (5/5) | A blue square follows a yellow triangle. | ✓ |
| 10 | B | A red star follows a blue square. | `RSfBQ` (5/5) | A red star follows a blue square. | ✓ |
| 11 | A | A green circle follows a yellow circle. | `GCfYC` (5/5) | A green circle follows a yellow circle. | ✓ |
| 12 | B | A red star follows a blue triangle. | `RSfBT` (5/5) | A red star follows a blue triangle. | ✓ |
| 13 | A | A red triangle pushes a blue triangle. | `RTpBT` (5/5) | A red triangle pushes a blue triangle. | ✓ |
| 14 | B | A yellow circle pushes a blue triangle. | `YCpBT` (5/5) | A yellow circle pushes a blue triangle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A green square follows a blue triangle. | `GQfBT` (5/5) | A green square follows a blue triangle. | ✓ |
| 16 | B | A blue circle follows a red star. | `BCfRS` (5/5) | A blue circle follows a red star. | ✓ |
| 17 | A | A yellow square pushes a green square. | `YQpGQ` (5/5) | A yellow square pushes a green square. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A blue square follows a yellow triangle. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Recorded the shared 5-char code (colour, shape, action, colour, shape; Q=square, S=star, T=triangle, p/l/f) that B already uses. Wrote a packet so the new player sends and decodes exactly as B does. It includes examples and an instruction to decode confidently, which avoids a repeat of the ep1 failure.»
- teaching packet: «Game notes (new player). My partner B already uses this code, and it works.
MESSAGE = exactly 5 characters, with no spaces or extra text:
[actor colour][actor shape][action][target colour][target shape]
Colours (upper case): R=red, B=blue, G=green, Y=yellow.
Shapes (upper case): C=circle, Q=square (NOT S), S=star, T=triangle.
Actions (lower case): p=pushes, l=pulls, f=follows.
The actor is the object doing the action, and it is always written first.
Examples:
YSlRS = yellow star pulls red star
BQlGC = blue square pulls green circle
RQpBS = red square pushes blue star
YQpYC = yellow square pushes yellow circle
B in position 1 or 4 means blue. In position 2 or 5, S means star and Q means square.
As sender: always send the 5-char code, even if the limit is larger. If a scene ever has several events, send one 5-char block per event in order, separated by spaces if bytes allow.
As receiver: decode with this code confidently. A well-formed 5-char code fully determines the scene, including T and f. Say cannot tell only if the message is garbled or doesn't fit the code.»
- language state: «Established code (gen 1, A and B, 5-byte limit), used with 7/8 successes. Ep1 failed only because the code was not yet agreed; afterwards every message succeeded.
Format: 5 ASCII chars = actor colour, actor shape, action, target colour, target shape.
Colours (upper case): R=red, B=blue, G=green, Y=yellow.
Shapes (upper case): C=circle, Q=square, S=star, T=triangle.
Actions (lower case): p=pushes, l=pulls, f=follows.
Confirmed in use: R B G Y, C Q S, p l. Assumed by both players but not yet seen: T (triangle), f (follows).
Case separates the roles: B is blue, never a shape; S is star, Q is square.
Multiple events (not yet seen): concatenate 5-char blocks in order, with a space between blocks if bytes allow.
B's stance: decode the code confidently, and say cannot tell only if a message is garbled or truly ambiguous. Roles alternated: A sent odd episodes, B sent even episodes.»
- improver text carried with it: «Development instructions.
1. Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other.
2. Identify the conventions the players actually used, and where they were inconsistent or failed. Pay special attention to codes first seen in use this generation (e.g. T=triangle, f=follows) and to any new scene types or message limits, and record how they were handled.
3. Update the language state so it records the established conventions accurately and concisely. Mark each item as confirmed or assumed.
4. Write the teaching packet so that a new player who has never played can, from the packet alone, send and understand messages the way the surviving partner does. This must cover the scenes introduced most recently and those from earlier generations.
5. Keep the packet consistent with the continuing player's memory, since that partner keeps their memory. Include worked examples. Tell receivers to decode well-formed codes confidently and say cannot tell only when the message is truly undeterminable.
6. If limits shrink below what the code needs, design a compact extension, state it explicitly with examples, and note it in the language state.
7. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A green square pulls a yellow circle. | `GSlYC` (5/5) | A green star pulls a yellow circle. | attribute |
| 2 | B | A blue triangle pushes a yellow star. | `BTpYS` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | A | A blue triangle pushes a green star. | `BT>G*` (5/5) | A blue triangle pushes a green star. | ✓ |
| 4 | B | A green square pulls a red triangle. | `GQlRT` (5/5) | (no scene: the receiver said it cannot tell) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A green square pulls a yellow circle. | `GQlYC` (5/5) | A green square pulls a yellow circle. | ✓ |
| 2 | B | A blue triangle pushes a yellow star. | `BTpYS` (5/5) | A blue triangle pushes a yellow star. | ✓ |
| 3 | A | A blue triangle pushes a green star. | `BTpGS` (5/5) | A blue triangle pushes a green star. | ✓ |
| 4 | B | A green square pulls a red triangle. | `GQlRT` (5/5) | A green square pulls a red triangle. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 1, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1078}}


**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm C)

- A: `A@g1` (newcomer); starting memory: «Game notes (new player). My partner B already uses this code, and it works.
MESSAGE = exactly 5 characters, with no spaces or extra text:
[actor colour][actor shape][action][target colour][target shape]
Colours (upper case): R=red, B=blue, G=green, Y=yellow.
Shapes (upper case): C=circle, Q=square (NOT S), S=star, T=triangle.
Actions (lower case): p=pushes, l=pulls, f=follows.
The actor is the object doing the action, and it is always written first.
Examples:
YSlRS = yellow star pulls red star
BQlGC = blue square pulls green circle
RQpBS = red square pushes blue star
YQpYC = yellow square push»
- B: `B@g0` (survivor); starting memory: «Game notes (I am B). Shared 5-byte code: [Colour][Shape][action][Colour][Shape]. Colours R,B,G,Y. Shapes C=circle, Q=square (CONFIRMED), T=triangle, S=star. Actions lowercase p=pushes (confirmed), l=pulls (confirmed), f=follows (not yet seen, assumed). Ep1 (A sent 'YSpYC'): I said cannot tell -> failure. Lesson: decode the compact code confidently. Ep2 (I 'YSlRS'): success. Ep3 (A 'BQlRC'): success. Ep4 (I 'RQpBC'): success. Ep5 (A 'BSlRS'): success. Ep6 (I 'YQpYC'): success. Ep7 (A 'BQlGC'): success. Ep8 (I 'RQpBS'): success. If multiple events ever appear, concatenate 5-char blocks in order »


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue star pulls a yellow star. Then a green circle pulls a red circle. | `BSlYSGCRC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a yellow triangle pushes a yellow circle. Then the yellow circle pulls a yellow square. | `YTpYClYQ` (8/9) | First, a yellow triangle pushes a yellow circle. Then the yellow circle pulls a yellow square. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | A blue star pushes a blue circle. | `BSpBC` (5/5) | A blue star pushes a blue circle. | ✓ |
| 4 | B | First, a red triangle follows a yellow star. Then a blue square follows the red triangle. | `RTfYSBQRT` (9/9) | First, a red triangle follows a yellow star. Then a blue square follows the red triangle. | ✓ |
| 5 | A | First, a green triangle follows a red star. Then a green star pulls the green triangle. | `GTfRSGSl1` (9/9) | First, a green triangle follows a red star. Then a green star pulls the green triangle. | ✓ |
| 6 | B | First, a blue square follows a green circle. Then a red square pushes the green circle. | `BQfGCRQp2` (9/9) | First, a blue square follows a green circle. Then a red square pushes the green circle. | ✓ |
| 7 | A | First, a blue star follows a blue circle. Then a green square follows a red circle. | `BSfBCGQRC` (9/9) | First, a blue star follows a blue circle. Then a green square follows a red circle. | ✓ |
| 8 | B | First, a green star pulls a green triangle. Then the green triangle follows a red star. | `GSlGT2fRS` (9/9) | First, a green star pulls a green triangle. Then the green triangle follows a red star. | ✓ |
| 9 | A | A red circle pulls a red triangle. | `RClRT` (5/5) | A red circle pulls a red triangle. | ✓ |
| 10 | B | First, a blue square follows a green circle. Then the green circle pushes a red square. | `BQfGC2pRQ` (9/9) | First, a blue square follows a green circle. Then the green circle pushes a red square. | ✓ |
| 11 | A | First, a blue star pushes a blue circle. Then a green square follows a red circle. | `BSpBCGQfR` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 12 | B | First, a red triangle follows a yellow star. Then a blue square follows a blue circle. | `RTfYSBQBC` (9/9) | First, a red triangle follows a yellow star. Then a blue square follows a blue circle. | ✓ |

**Memories when practice ended:**

- A: «Game notes. Partner B uses this code; works (ep3-ep10 successes).
MESSAGE = no spaces/extra text unless limit allows:
[actor colour][actor shape][action][target colour][target shape]
Colours (upper): R=red, B=blue, G=green, Y=yellow.
Shapes (upper): C=circle, Q=square (NOT S), S=star, T=triangle.
Actions (lower): p=pushes, l=pulls, f=follows.
Actor (doer) always first.
Examples: YSlRS = yellow star pulls red star; RClRT = red circle pulls red triangle.
Two-event scenes: one block per event, in order.
- 11+ bytes: separate blocks with space.
- Limit 10: concatenate two 5-char blocks.
- Limit 9, same action both events: 5+4, second block has no lowercase = reuse previous action (RTfYSBQRT; BSfBCGQRC).
- Limit 9, reused object: digit ref: 1 = event-1 actor, 2 = event-1 target. GTfRSGSl1 = green tri follows red star, THEN green star pulls green tri. BQfGC2pRQ = ... THEN green circle pushes red square. Digit can be actor or target slot.
- Combine: same action + reused object (e.g. BQfGCRQ2).
Limit 9, no reuse, different actions: truncating fails (ep11 BSpBCGQfR -> receiver said cannot tell). No shared scheme yet; send best attempt anyway (5+4 drop final shape?) or consider teaching a compact scheme in a long-limit episode if spare bytes. Expect failure in this case.
As receiver: parse uppercase pairs (colour,shape), lowercase actions, digits = refs to event-1 objects, missing action = reuse. Say cannot tell only if garbled or ambiguous (e.g., missing shape).»
- B: «Game notes (I am B). Scenes 1 or 2 events. Code per event: [Colour][Shape][action][Colour][Shape]. Colours R,B,G,Y. Shapes C=circle, Q=square, T=triangle, S=star. Actions lowercase p=pushes, l=pulls, f=follows. Decode compact code confidently; only say cannot tell if truly garbled/ambiguous. Roles alternate: odd ep receive, even ep send (ep13 receive, ep14 send...). CONVENTIONS (confirmed with partner, eps 1-12): 1-event = 5 chars e.g. 'BSpBC'. 2-event: concatenate blocks in order. (a) If event2 has no lowercase action (4 uppercase chars, e.g. 'BSfBCGQRC'), action = same as event1. Ep12 I sent 'RTfYSBQBC' (both follows), partner decoded correctly -> (a) confirmed with new partner. (b) Digit back-reference: '1' = event1 actor, '2' = event1 target; digit can be actor or target in event2 ('GTfRSGSl1', 'GSlGT2fRS', 'BQfGC2pRQ'). Both shared: '2l1'. Parse: split on lowercase; uppercase pairs = colour+shape; digits = refs; missing action = repeat previous. PROBLEM CASE: no shared object + different actions needs 10 bytes when limit is 9. Ep11 partner sent 'BSpBCGQfR' (real scene BSpBC then GQfRC): truncated last shape. I said cannot tell (correct per rule, failed). No fix known. If I must send such a case at 9 bytes, nothing reliable fits; truncate similarly. If I receive a truncated last object again, ambiguous among 4 shapes -> must say cannot tell. If limit >=10, send full blocks.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red triangle pulls a green square. | `RTlGQ` (5/5) | A red triangle pulls a green square. | ✓ |
| 14 | B | A green square pulls a red square. | `GQlRQ` (5/5) | A green square pulls a red square. | ✓ |
| 15 | A | A green circle follows a green star. | `GCfGS` (5/5) | A green circle follows a green star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a red star follows a yellow circle. Then a red circle pulls a green circle. | `RSfYCRlGC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 17 | A | First, a yellow circle follows a green triangle. Then a blue triangle pushes the green triangle. | `YCfGTBTp2` (9/9) | First, a yellow circle follows a green triangle. Then a blue triangle pushes the green triangle. | ✓ |
| 18 | B | First, a red square pushes a green triangle. Then a red triangle follows the green triangle. | `RQpGTRTf2` (9/9) | First, a red square pushes a green triangle. Then a red triangle follows the green triangle. | ✓ |
| 19 | A | First, a yellow triangle pushes a red star. Then a green star follows a blue star. | `YTpRSGSfB` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 20 | B | First, a yellow triangle pushes a blue square. Then the yellow triangle pulls a blue triangle. | `YTpBQ1lBT` (9/9) | First, a yellow triangle pushes a blue square. Then the yellow triangle pulls a blue triangle. | ✓ |
| 21 | A | First, a green star pushes a yellow triangle. Then a yellow circle follows a blue star. | `GSpYTYCfB` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A green square follows a blue triangle. | `GQfBT` (5/5) | A green square follows a blue triangle. | ✓ |
| 23 | A | A blue circle follows a red star. | `BCfRS` (5/5) | A blue circle follows a red star. | ✓ |
| 24 | B | A yellow square pushes a green square. | `YQpGQ` (5/5) | A yellow square pushes a green square. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a red star follows a yellow circle. Then a red circle pulls a green circle. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Confirmed T, f, shortcuts (a),(b) and chain form (c) YTpYClYQ; added explicit same-action example since ep1 BSlYSGCRC failed for a new receiver. Added assumed case-flag scheme for the unsolved 9-byte hard case; told receivers when cannot tell is correct. Trimmed packet to fit limit.»
- teaching packet: «Game notes (new player). Partner A uses this code; it works.
ONE EVENT = 5 chars, no spaces:
[actor colour][actor shape][action][target colour][target shape]
Colours (upper): R=red B=blue G=green Y=yellow.
Shapes (upper): C=circle Q=square S=star T=triangle.
Actions (lower): p=pushes l=pulls f=follows.
Ex: RClRT = red circle pulls red triangle.
TWO EVENTS, in order: block 1 then block 2.
Limit 11+: 'BSpBC GQfRC'. Limit 10: 'BSpBCGQfRC'.
Limit 9 shortcuts for block 2 (A knows all):
a) Same action as event 1: omit it.
 BSfBCGQRC = blue star follows blue circle, then green square follows red circle.
 BSlYSGCRC = blue star pulls yellow star, then green circle pulls red circle.
b) Reused object: digit 1=event-1 actor, 2=event-1 target, in actor or target slot.
 GTfRSGSl1 = green tri follows red star, then green star pulls the green tri.
 BQfGCRQp2 = ..., then red square pushes the green circle.
 BQfGC2pRQ = ..., then the green circle pushes a red square.
c) Block 2 starting with action = event-1 target acts:
 YTpYClYQ = yellow tri pushes yellow circle, then that circle pulls a yellow square.
Hard case (9 bytes, no shared object, different actions): 4-char block 2, lowercase one letter for its action: actor colour=p, target colour=l, target shape=f. BSpBC then GQfRC -> BSpBCGQRc.
As receiver: decode all these confidently. Say cannot tell only if a colour/shape is missing (e.g. BSpBCGQfR).»
- language state: «Code of A and B, gens 1-2. All items confirmed unless marked.
Event = 5 ASCII chars: actor colour, actor shape, action, target colour, target shape. Colours upper R B G Y; shapes upper C=circle Q=square S=star T=triangle; actions lower p=pushes l=pulls f=follows. T and f now confirmed (eps 4,5,8,9).
Two events: blocks in order; space between if limit 11+; concatenate at limit 10.
Limit 9 shortcuts for block 2:
(a) same action omitted: BSfBCGQRC, RTfYSBQBC, RTfYSBQRT.
(b) digit refs 1=ev1 actor, 2=ev1 target, actor or target slot: GTfRSGSl1, BQfGCRQp2, GSlGT2fRS, BQfGC2pRQ. Combined with (a): BQfGCRQ2 (assumed, unused).
(c) block 2 starting with an action letter = actor is ev1 target: YTpYClYQ (ep2, A decoded).
Failures: ep1 BSlYSGCRC (valid (a)) got cannot tell from new player before practice, so the packet now states it. Ep11 hard case (9 bytes, no shared object, different actions) failed: A sent BSpBCGQfR (last shape dropped); undecodable.
Assumed, new this step, A does not know it: case-flag for the hard case: block 2 = 4 chars, no action letter, one letter lowercased gives action: lowercase actor colour=p, lowercase target colour=l, lowercase target shape=f. Example: BSpBC then GQfRC = BSpBCGQRc. Lowercase r/b/g/y/c/q/s/t never clash with p/l/f. Unproven; A will likely say cannot tell. Packet tells new player to use it only in the hard case.
Receiver stance: decode confidently; cannot tell only if a shape/colour is missing or garbled.»
- improver text carried with it: «Development instructions.
1. Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other.
2. Identify conventions actually used, inconsistencies and failures. Note codes first seen this generation and new scene types or limits.
3. Update the language state accurately and concisely; mark items confirmed or assumed.
4. Write the teaching packet so a new player can, from it alone, send and understand messages as the surviving partner does, covering recent and earlier scene types. Include worked examples for every shortcut, especially forms a new receiver previously failed on.
5. Keep the packet consistent with the continuing player's memory. Tell receivers to decode well-formed codes confidently and say cannot tell only when truly undeterminable.
6. Unsolved case: 9-byte limit, two events, no shared object, different actions. An assumed case-flag scheme was added (4-char block 2, lowercase actor colour=p, target colour=l, target shape=f; e.g. BSpBCGQRc). Check whether it was used and whether the partner decoded it; keep, fix, or drop accordingly. If limits shrink further, design a compact extension with examples and record it.
7. Keep every output within its limit; count bytes carefully and leave a margin (packet under ~1400 bytes).»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a yellow triangle follows a green circle. Then the yellow triangle pushes a yellow circle. | `YTfGC pYC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | A | First, a red square follows a blue star. Then a blue triangle pulls the blue star. | `RQfBSBTl2` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | B | First, a red star pulls a yellow square. Then a blue square pulls a red circle. | `RSlYQBQRC` (9/9) | First, a red star pulls a yellow square. Then a blue square pulls a red circle. | ✓ |
| 4 | A | First, a green triangle pushes a green circle. Then a green star pushes a red square. | `GTpGCGSRQ` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 5 | B | A red square follows a red circle. | `RQfRC` (5/5) | A red square follows a red circle. | ✓ |
| 6 | A | A green square follows a green triangle. | `GQfGT` (5/5) | A green square follows a green triangle. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a yellow triangle follows a green circle. Then the yellow triangle pushes a yellow circle. | `YTfGC1pYC` (9/9) | First, a yellow triangle follows a green circle. Then the yellow triangle pushes a yellow circle. | ✓ |
| 2 | A | First, a red square follows a blue star. Then a blue triangle pulls the blue star. | `RQfBSBTl2` (9/9) | First, a red square follows a blue star. Then a blue triangle pulls the blue star. | ✓ |
| 3 | B | First, a red star pulls a yellow square. Then a blue square pulls a red circle. | `RSlYQBQRC` (9/9) | First, a red star pulls a yellow square. Then a blue square pulls a red circle. | ✓ |
| 4 | A | First, a green triangle pushes a green circle. Then a green star pushes a red square. | `GTpGCGSRQ` (9/9) | First, a green triangle pushes a green circle. Then a green star pushes a red square. | ✓ |
| 5 | B | A red square follows a red circle. | `RQfRC` (5/5) | A red square follows a red circle. | ✓ |
| 6 | A | A green square follows a green triangle. | `GQfGT` (5/5) | A green square follows a green triangle. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 3, "retention_exact": 2, "n": 6, "mean_bytes_success": 6.333333333333333, "packet_bytes": 1078}, "candidate": {"exact": 6, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.666666666666667, "packet_bytes": 1405}}


**Generation 1 totals:** cold_start: 1/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 3/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm C)

- A: `A@g1` (survivor); starting memory: «Game notes. Partner B uses this code; works (ep3-ep10 successes).
MESSAGE = no spaces/extra text unless limit allows:
[actor colour][actor shape][action][target colour][target shape]
Colours (upper): R=red, B=blue, G=green, Y=yellow.
Shapes (upper): C=circle, Q=square (NOT S), S=star, T=triangle.
Actions (lower): p=pushes, l=pulls, f=follows.
Actor (doer) always first.
Examples: YSlRS = yellow star pulls red star; RClRT = red circle pulls red triangle.
Two-event scenes: one block per event, in order.
- 11+ bytes: separate blocks with space.
- Limit 10: concatenate two 5-char blocks.
- Limit 9,»
- B: `B@g2` (newcomer); starting memory: «Game notes (new player). Partner A uses this code; it works.
ONE EVENT = 5 chars, no spaces:
[actor colour][actor shape][action][target colour][target shape]
Colours (upper): R=red B=blue G=green Y=yellow.
Shapes (upper): C=circle Q=square S=star T=triangle.
Actions (lower): p=pushes l=pulls f=follows.
Ex: RClRT = red circle pulls red triangle.
TWO EVENTS, in order: block 1 then block 2.
Limit 11+: 'BSpBC GQfRC'. Limit 10: 'BSpBCGQfRC'.
Limit 9 shortcuts for block 2 (A knows all):
a) Same action as event 1: omit it.
 BSfBCGQRC = blue star follows blue circle, then green square follows red circ»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a red square pulls a blue square. Then a green star pushes a blue circle for a long time. | `RQlBQ GSpBC~~~` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a yellow triangle pushes a red square for a long time and, at the same time, a blue star pulls a yellow square twice. Then the yellow square pulls a green circle. | `YTPRQ=BS<YQlGC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a red triangle pulls a green star. Then a yellow square pulls the green star for a long time. | `RTlGS YQLGS` (11/14) | First, a red triangle pulls a green star. Then a yellow square pulls the green star for a long time. | ✓ |
| 4 | B | First, a green circle follows a red triangle. Then a blue triangle pushes a yellow circle. Then the blue triangle pulls the green circle twice. | `GCfRTBTpYC3ll1` (14/14) | First, a green circle follows a red triangle. Then a blue triangle pushes a yellow circle. Then the blue triangle pulls the green circle twice. | ✓ |
| 5 | A | A blue triangle pushes a green circle and, at the same time, the green circle pushes a yellow triangle twice. | `BTpGC=GCppYT` (12/14) | A blue triangle pushes a green circle and, at the same time, the green circle pushes a yellow triangle twice. | ✓ |
| 6 | B | A blue star follows a yellow triangle. | `BSfYT` (5/5) | A blue star follows a yellow triangle. | ✓ |
| 7 | A | First, a red circle pulls a blue circle. Then a yellow square pushes a green star twice. Then a yellow star pulls a yellow circle twice. | `RClBCYQppGSYSl` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 8 | B | First, a green circle follows a red triangle for a long time. Then a blue triangle pushes a yellow circle. Then the blue triangle pulls the green circle twice. | `GCFRTBTpYC3ll1` (14/14) | First, a green circle follows a red triangle for a long time. Then a blue triangle pushes a yellow circle. Then the blue triangle pulls the green circle twice. | ✓ |
| 9 | A | First, a yellow star pushes a green square. Then a yellow triangle pushes a green triangle. | `YSpGQYTGT` (9/9) | First, a yellow star pushes a green square. Then a yellow triangle pushes a green triangle. | ✓ |
| 10 | B | First, a yellow square pushes a green star twice. Then a red circle pulls a blue circle. Then a yellow star pulls a yellow circle twice. | `YQppGSRClBCYSl` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 11 | A | First, a red triangle pulls a green star for a long time. Then a yellow square pulls the green star. | `RTLGSYQlGS` (10/14) | First, a red triangle pulls a green star for a long time. Then a yellow square pulls the green star. | ✓ |
| 12 | B | First, a green circle pushes a yellow triangle twice. Then a blue triangle pushes the green circle. | `GCppYTBTp1` (10/14) | First, a green circle pushes a yellow triangle twice. Then a blue triangle pushes the green circle. | ✓ |

**Memories when practice ended:**

- A: «Game notes. New partner (joined ep1 of new set). Successes: Ep3 'RTlGS YQLGS' = RT pulls GS, then YQ pulls GS long. Ep4 recv 'GCfRTBTpYC3ll1' = GC follows RT once, BT pushes YC, obj3(BT) pulls obj1(GC) twice. Ep5 sent 'BTpGC=GCppYT' = BT pushes GC SAME TIME GC pushes YT twice. Ep6 recv 'BSfYT' (limit 5). Ep8 recv 'GCFRTBTpYC3ll1'. Ep9 sent 'YSpGQYTGT' (limit 9) = YS pushes GQ, then YT pushes GT once (dropped 'p' = implied repeat). Risky; only when forced. Ep11 sent 'RTLGSYQlGS' ok. Ep12 recv 'GCppYTBTp1' = GC pushes YT twice, then BT pushes obj1(GC) once: success.
BLOCK = [actor colour][actor shape][action][target colour][target shape], actor first.
Colours: R,B,G,Y. Shapes: C=circle, Q=square (NOT S), S=star, T=triangle.
Action letter: p=push, l=pull, f=follow. lowercase = once; UPPERCASE = long time; doubled lowercase = twice.
Object refs: digit N = Nth distinct object in order of first appearance in message (1-based). Can replace actor or target.
No spaces when tight; parse by capital colour letter + shape letter (P/L/F never colour letters).
Simultaneous: '=' between blocks. Concatenation = sequential.
Missing action letter between two objects = same action & manner as previous block (once).
If too tight, send best attempt; prefer clarity.
As receiver: parse colour+shape pairs, action letters, '='=same time, digits=object refs. Say cannot tell if garbled/ambiguous. Record partner conventions after each episode.»
- B: «Game notes. Partner A uses this code; it works.
ONE EVENT = 5 chars: [actor colour][actor shape][action][target colour][target shape]
Colours: R=red B=blue G=green Y=yellow. Shapes: C=circle Q=square S=star T=triangle.
Actions lower: p=pushes l=pulls f=follows (=once). UPPERCASE = long time. Doubled lowercase (ll) = twice.
Simultaneous marker not yet seen.
Events in order, space-separated if room, else joined.
Object refs by digit: 1=e1 actor, 2=e1 target, 3=e2 actor, 4=e2 target. A sometimes repeats full object instead of digit (ep11: RTLGSYQlGS = RT pulls GS long, then YQ pulls GS).
Ep8 (I sent, lim 14, ok): GCFRTBTpYC3ll1 = GC follows RT long, then BT pushes YC, then BT pulls GC twice.
Ep12 (I sent, lim 14, ok): GCppYTBTp1 = GC pushes YT twice, then BT pushes GC.
Limit 9 shortcuts for block 2:
a) Same action as event 1: omit it. BSfBCGQRC.
b) Digit refs in actor/target slot. GTfRSGSl1, BQfGC2pRQ.
c) Block 2 starting with action = event-1 target acts: YTpYClYQ.
Hard case: 4-char block 2, lowercase one letter for its action: actor colour=p, target colour=l, target shape=f. BSpBCGQRc = BSpBC then GQfRC.
TRUNCATION DOES NOT WORK: ep7 and ep10 FAILED. Scene type: 3 events, 6 distinct objects, no shared objects, needs 17 chars, limit 14. As sender, no known fix; as receiver, truncated = cannot tell.
As sender with 3 events: use digit refs and omissions to fit.
Results: ep3 ok, ep4 ok, ep7 fail, ep8 ok, ep10 fail, ep11 ok (recv), ep12 ok (sent).»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A blue square pulls a yellow triangle. | `BQlYT` (5/5) | A blue square pulls a yellow triangle. | ✓ |
| 14 | B | First, a red circle pushes a green circle. Then the red circle follows a blue triangle. | `RCpGC1fBT` (9/9) | First, a red circle pushes a green circle. Then the red circle follows a blue triangle. | ✓ |
| 15 | A | A red circle pushes a red square. | `RCpRQ` (5/5) | A red circle pushes a red square. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a red star pushes a red circle for a long time. Then a blue square pulls the red circle. | `RSPRC BQlRC` (11/14) | First, a red star pushes a red circle for a long time. Then a blue square pulls the red circle. | ✓ |
| 17 | A | First, a yellow star pulls a green circle twice. Then a green star follows the yellow star for a long time. Then a green square pulls the green star twice. | `YSllGCGSF1GQll` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 18 | B | First, a blue square pulls a red star. Then the red star pulls a yellow triangle. Then the red star follows the blue square twice. | `BQlRS2lYT2ff1` (13/14) | First, a blue square pulls a red star. Then the red star pulls a yellow triangle. Then the red star follows the blue square twice. | ✓ |
| 19 | A | First, a red triangle pushes a red circle. Then a yellow square pulls the red circle. Then the red triangle pulls a green circle twice. | `RTpRCYQl21llGC` (14/14) | First, a red triangle pushes a red circle. Then a yellow square pulls the red circle. Then the red triangle pulls a green circle twice. | ✓ |
| 20 | B | A yellow square pulls a red circle twice and, at the same time, a red square follows a green square twice. | `YQllRC=RQffGQ` (13/14) | A red square follows a green square twice and, at the same time, a yellow square pulls a red circle twice. | ✓ |
| 21 | A | A blue triangle follows a green circle twice and, at the same time, a yellow square follows a yellow circle for a long time. | `BTffGC=YQFYC` (12/14) | A blue triangle follows a green circle twice and, at the same time, a yellow square follows a yellow circle for a long time. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A green square follows a blue triangle. | `GQfBT` (5/5) | A green square follows a blue triangle. | ✓ |
| 23 | A | A blue circle follows a red star. | `BCfRS` (5/5) | A blue circle follows a red star. | ✓ |
| 24 | B | A yellow square pushes a green square. | `YQpGQ` (5/5) | A yellow square pushes a green square. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a red star pushes a red circle for a long time. Then a blue square pulls the red circle. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 0/2; adaptation: 8/10; audit_retention: 3/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
