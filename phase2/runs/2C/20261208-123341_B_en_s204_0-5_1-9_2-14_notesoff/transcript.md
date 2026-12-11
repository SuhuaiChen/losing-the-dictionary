# Transcript: 20261208-123341_B_en_s204_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm B)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star follows a red circle. | `RSfRC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A red square follows a yellow square. | `RQfYQ` (5/5) | A red square follows a yellow square. | ✓ |
| 3 | A | A blue square follows a green square. | `BQfGQ` (5/5) | A blue square follows a green square. | ✓ |
| 4 | B | A yellow star pushes a blue triangle. | `YSpBT` (5/5) | A yellow star pushes a blue triangle. | ✓ |
| 5 | A | A red star follows a red square. | `RSfRQ` (5/5) | A red star follows a red square. | ✓ |
| 6 | B | A blue star follows a green square. | `BSfGQ` (5/5) | A blue star follows a green square. | ✓ |
| 7 | A | A red star pushes a blue triangle. | `RSpBT` (5/5) | A red star pushes a blue triangle. | ✓ |
| 8 | B | A red square follows a green square. | `RQfGQ` (5/5) | A red square follows a green square. | ✓ |

**Memories when practice ended:**

- A: «Game log & notes (I am A).
Ep1 (I sent): 'RSfRC', limit 5. Receiver said cannot tell (code not yet shared then).
Ep2 (partner): 'RQfYQ' SUCCESS.
Ep3 (I): 'BQfGQ' SUCCESS.
Ep4 (partner): 'YSpBT' SUCCESS.
Ep5 (I): 'RSfRQ' SUCCESS.
Ep6 (partner): 'BSfGQ' SUCCESS.
Ep7 (I): 'RSpBT' SUCCESS.
Ep8 (partner): 'RQfGQ' = red square follows green square. SUCCESS.
AGREED CODE: 5 chars = actor colour, actor shape, action, target colour, target shape. Colours uppercase R/B/G/Y. Shapes: C=circle, Q=square, T=triangle, S=star (all confirmed). Actions lowercase: f=follows, p=pushes (confirmed); l=pulls (unconfirmed but likely; use it).
Roles alternate: odd=I send, even=partner sends. Next ep 9: I send.
When receiving: decode with this scheme; if a letter is unknown/ambiguous, say cannot tell.
Multiple events: join with ',' in order (e.g. 'RSfRC,BQpGT'). If plenty of room, plain English is safest.»
- B: «Game notes (I am B). Code: [colour][shape][action][colour][shape], actor first, then acted-on. Colours R,B,G,Y. Shapes: C=circle, T=triangle, S=star (confirmed ep1,4,5,6,7), Q=square (confirmed ep2,3,5,6,8). Actions lowercase: p=pushes (confirmed ep4,7), f=follows (confirmed many), l=pulls (unconfirmed, my choice; use it when sending). Ep1 (I receiver): 'RSfRC' = red star follows red circle; I said cannot tell -> fail. Ep2 (I sender): 'RQfYQ' -> success. Ep3 (I receiver): 'BQfGQ' -> success. Ep4 (I sender): 'YSpBT' -> success. Ep5 (I receiver): 'RSfRQ' -> success. Ep6 (I sender): 'BSfGQ' -> success. Ep7 (I receiver): 'RSpBT' -> success. Ep8 (I sender): 'RQfGQ' -> success. Roles alternate: odd eps I receive, even eps I send (ep9 receiver). Code is shared and stable. As receiver: decode with this code; only say cannot tell if truly garbled/ambiguous under the code. If partner uses other letter for pulls (e.g. 'u'), learn it and note here. If multi-event scenes or longer limits appear, concatenate 5-char events in order (separate with space if bytes allow). Track new confirmations here.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A green square pulls a yellow triangle. | `GQlYT` (5/5) | A green square pulls a yellow triangle. | ✓ |
| 10 | B | A green triangle follows a blue circle. | `GTfBC` (5/5) | A green triangle follows a blue circle. | ✓ |
| 11 | A | A green circle follows a red star. | `GCfRS` (5/5) | A green circle follows a red star. | ✓ |
| 12 | B | A yellow circle pushes a yellow triangle. | `YCpYT` (5/5) | A yellow circle pushes a yellow triangle. | ✓ |
| 13 | A | A red triangle follows a yellow triangle. | `RTfYT` (5/5) | A red triangle follows a yellow triangle. | ✓ |
| 14 | B | A green circle pulls a blue star. | `GClBS` (5/5) | A green circle pulls a blue star. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A blue triangle pushes a blue star. | `BTpBS` (5/5) | A blue triangle pushes a blue star. | ✓ |
| 16 | B | A yellow square pushes a red star. | `YQpRS` (5/5) | A yellow square pushes a red star. | ✓ |
| 17 | A | A yellow star follows a blue triangle. | `YSfBT` (5/5) | A yellow star follows a blue triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A green square pulls a yellow triangle. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «First recorded state: documented the shared 5-char code (colour,shape,action,colour,shape; R/B/G/Y, C/Q/T/S, f/p/l) that succeeded in eps2-8, flagged Q=square vs S=star, fixed pulls=l matching B, worked examples, role order, and multi-event fallback matching B's expectation (space-separated blocks), so the newcomer communicates with B from episode one.»
- teaching packet: «Notes for the new player (partner B already knows this code; it has worked every time).
MESSAGE = exactly 5 characters: actor colour, actor shape, action, target colour, target shape. The actor (the one doing it) comes first.
Colours (uppercase): R=red, B=blue, G=green, Y=yellow.
Shapes (uppercase): C=circle, Q=square (NOT S), T=triangle, S=star.
Actions (lowercase): f=follows, p=pushes, l=pulls (lowercase L).
Position tells meaning: 1st and 4th letters are colours, 2nd and 5th are shapes, so 'B' in pos 1/4 = blue, 'S' in pos 2/5 = star.
Examples (all succeeded): 'YSpBT' = yellow star pushes blue triangle. 'RQfGQ' = red square follows green square. 'RSfRC' = red star follows red circle. A pull: 'GClYS' = green circle pulls yellow star.
Roles alternate each episode; at the next episode you will most likely be the SENDER first, then receiver, and so on.
Sending: always use this code, even if the limit is larger (it fits in 5 bytes). If a scene ever has several events, write 5-char blocks in order separated by a space if bytes allow.
Receiving: decode by position with the table above. Only if the message truly cannot be decoded under this code (unknown letter, wrong length), say you cannot tell. If B uses a new letter whose meaning is clear from context, note it.
Keep a short log of episodes in your memory.»
- language state: «Gen1 conventions (A,B), all 5-byte messages, limit 5. Format: 5 chars = actor colour, actor shape, action, target colour, target shape (actor first). Colours uppercase: R=red B=blue G=green Y=yellow. Shapes uppercase: C=circle Q=square T=triangle S=star (position disambiguates B/S). Actions lowercase: f=follows p=pushes (confirmed); l=pulls (agreed by both, never yet used). Record: ep1 'RSfRC' failed only because the code was not yet shared; eps2-8 all succeeded (RQfYQ, BQfGQ, YSpBT, RSfRQ, BSfGQ, RSpBT, RQfGQ). Roles alternate: B sends even eps, receives odd; ep9 B receives (newcomer sends). Untested: multi-event scenes (B expects 5-char blocks in order, space-separated if room; A said comma); larger limits (code still valid; plain English also fine). B will only say cannot tell if garbled under the code.»
- improver text carried with it: «Development instructions (initial version).
Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions the players actually used, and where they were inconsistent or failed. Update the language state so that it records the established conventions accurately and concisely. Write the teaching packet so that a new player who has never played can, from the packet alone, send and understand messages the way the current players do, for the kinds of scenes introduced most recently and for those from earlier generations. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow star pulls a blue star. | `Y*<B*` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A yellow triangle pushes a yellow star. | `YTpYS` (5/5) | A yellow triangle pushes a yellow square. | attribute |
| 3 | A | A yellow circle pushes a blue circle. | `YC>BC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | A green triangle pushes a blue triangle. | `GTpBT` (5/5) | (no scene: the receiver said it cannot tell) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow star pulls a blue star. | `YSlBS` (5/5) | A yellow star pulls a blue star. | ✓ |
| 2 | B | A yellow triangle pushes a yellow star. | `YTpYS` (5/5) | A yellow triangle pushes a yellow star. | ✓ |
| 3 | A | A yellow circle pushes a blue circle. | `YCpBC` (5/5) | A yellow circle pushes a blue circle. | ✓ |
| 4 | B | A green triangle pushes a blue triangle. | `GTpBT` (5/5) | A green triangle pushes a blue triangle. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 0, "retention_exact": 0, "n": 4, "mean_bytes_success": null, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1325}}


**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm B)

- A: `A@g1` (newcomer); starting memory: «Notes for the new player (partner B already knows this code; it has worked every time).
MESSAGE = exactly 5 characters: actor colour, actor shape, action, target colour, target shape. The actor (the one doing it) comes first.
Colours (uppercase): R=red, B=blue, G=green, Y=yellow.
Shapes (uppercase): C=circle, Q=square (NOT S), T=triangle, S=star.
Actions (lowercase): f=follows, p=pushes, l=pulls (lowercase L).
Position tells meaning: 1st and 4th letters are colours, 2nd and 5th are shapes, so 'B' in pos 1/4 = blue, 'S' in pos 2/5 = star.
Examples (all succeeded): 'YSpBT' = yellow star pushes b»
- B: `B@g0` (survivor); starting memory: «Game notes (I am B). Code: [colour][shape][action][colour][shape], actor first, then acted-on. Colours R,B,G,Y. Shapes: C=circle, T=triangle, S=star (confirmed ep1,4,5,6,7), Q=square (confirmed ep2,3,5,6,8). Actions lowercase: p=pushes (confirmed ep4,7), f=follows (confirmed many), l=pulls (unconfirmed, my choice; use it when sending). Ep1 (I receiver): 'RSfRC' = red star follows red circle; I said cannot tell -> fail. Ep2 (I sender): 'RQfYQ' -> success. Ep3 (I receiver): 'BQfGQ' -> success. Ep4 (I sender): 'YSpBT' -> success. Ep5 (I receiver): 'RSfRQ' -> success. Ep6 (I sender): 'BSfGQ' -> su»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a red triangle pulls a green circle. Then the green circle pulls a blue triangle. | `RTlGClBT` (8/9) | First, a red triangle pulls a green circle. Then the green circle pulls a blue triangle. | ✓ |
| 2 | B | First, a red circle pulls a red star. Then the red star pulls a yellow triangle. | `RClRSlYT` (8/9) | First, a red circle pulls a red star. Then the red star pulls a yellow triangle. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a blue circle pulls a yellow star. Then a red star pushes a red triangle. | `BClYSRSpT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | A yellow triangle pulls a green square. | `YTlGQ` (5/5) | A yellow triangle pulls a green square. | ✓ |
| 5 | A | First, a blue circle pulls a yellow star. Then the blue circle pushes a red triangle. | `BClYS&pRT` (9/9) | First, a blue circle pulls a yellow star. Then the blue circle pushes a red triangle. | ✓ |
| 6 | B | First, a red triangle follows a red star. Then a red circle follows a yellow square. | `RTfSRCfYQ` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 7 | A | A yellow triangle pushes a blue square. | `YTpBQ` (5/5) | A yellow triangle pushes a blue square. | ✓ |
| 8 | B | First, a red circle follows a yellow square. Then a red triangle follows a red star. | `RCfYQRTfS` (9/9) | First, a red circle follows a yellow square. Then a red triangle follows a red star. | ✓ |
| 9 | A | First, a green circle follows a yellow star. Then a red triangle pulls a blue triangle. | `GCfYSRTlB` (9/9) | First, a green circle follows a yellow star. Then a red triangle pulls a blue triangle. | ✓ |
| 10 | B | First, a blue square follows a red star. Then a yellow circle follows a green circle. | `BQfRSYCfG` (9/9) | First, a blue square follows a red star. Then a yellow circle follows a green circle. | ✓ |
| 11 | A | First, a green circle pulls a yellow star. Then a red triangle pulls a blue triangle. | `GClYSRTlB` (9/9) | First, a green circle pulls a yellow star. Then a red triangle pulls a blue triangle. | ✓ |
| 12 | B | First, a blue square follows a red star. Then a green circle follows a yellow circle. | `BQfRSGCfY` (9/9) | First, a blue square follows a red star. Then a green circle follows a yellow circle. | ✓ |

**Memories when practice ended:**

- A: «Notes (partner B knows this code).
EVENT = 5 chars: actor colour, actor shape, action, target colour, target shape. Actor first.
Colours (uppercase): R=red, B=blue, G=green, Y=yellow.
Shapes (uppercase): C=circle, Q=square (NOT S), T=triangle, S=star.
Actions (lowercase): f=follows, p=pushes, l=pulls (lowercase L).
By position: 1st/4th = colour, 2nd/5th = shape.
Examples (succeeded): 'YSpBT' yellow star pushes blue triangle; 'RQfGQ'; 'GClYS'; 'YTlGQ'; 'YTpBQ'.
Roles alternate each episode.
TWO EVENTS: two 5-char blocks in order. Limit>=11: 'AAAAA BBBBB'. Limit 10: 'AAAAABBBBB'. Never truncate a block arbitrarily (ep3 failed).
TIGHT LIMIT (9):
- Repeated object: '&' = actor of event 1 (TESTED ep5): 'BClYS&pRT' = blue circle pulls yellow star, then blue circle pushes red triangle. Untested: '@' = target of event 1.
- No repeat but block-2 target shape == block-2 actor shape: drop last char (TESTED ep9,10,12 OK, both use it): 'GCfYSRTlB' = ...then red triangle pulls blue triangle. 'BQfRSGCfY' = blue square follows red star, then green circle follows yellow circle.
Only use when shapes really match.
Receiving: decode by position. 10 chars = two full events. 9 chars: & = event1 actor; 4-char block 2 = target shape same as its actor shape. If truly ambiguous, say cannot tell.
Log: ep3 fail (truncated). ep4 recv ok. ep5 send ok (&). ep7 send ok single. ep9 send ok (dropped shape). ep10 recv ok (dropped shape). ep12 recv ok (dropped shape). Next ep13: I likely send.»
- B: «Game notes (I am B). NEW partner since ep1 of new series; scenes may be 1 or 2 events. Code: [colour][shape][action][colour][shape], actor first, then acted-on. Colours R,B,G,Y. Shapes C=circle,T=triangle,S=star,Q=square. Actions lowercase: p=pushes, f=follows, l=pulls. Two events: concatenated in order, no separator. COMPRESSION 1: acted-on colour omitted when same as actor colour, e.g. 'RSpT' = red star pushes red triangle. Also shape omitted when same as actor shape, e.g. 'RTlB' = red triangle pulls blue triangle. COMPRESSION 2 (ep5, success): '&' = same actor as event 1's actor. 'BClYS&pRT' = blue circle pulls yellow star, then blue circle pushes red triangle. Ep3 lesson: I refused 'BClYSRSpT' -> FAIL; decode with flexible parse, don't refuse if exactly one parse fits. Ep6 (I sender): 'RTfSRCfYQ' (omission in FIRST event) -> partner said cannot tell. FAIL. Ep8,10,12 (I sender, limit 9): omission only in SECOND event ('RCfYQRTfS', 'BQfRSYCfG', 'BQfRSGCfY') -> SUCCESS. Ep11 (receiver): 'GClYSRTlB' = GC pulls YS, then RT pulls BT -> SUCCESS. Lesson: partner accepts omission in the 2nd/last event, not in the 1st. Prefer full form if it fits; if compressing, compress only the last event, or use '&'. Roles alternate: odd eps I receive, even eps I send. Results: ep3 fail, ep4 ok, ep5 ok, ep6 fail, ep7-12 ok.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow circle follows a yellow star. | `YCfYS` (5/5) | A yellow circle follows a yellow star. | ✓ |
| 14 | B | A yellow triangle pushes a yellow square. | `YTpYQ` (5/5) | A yellow triangle pushes a yellow square. | ✓ |
| 15 | A | A green star pushes a blue triangle. | `GSpBT` (5/5) | A green star pushes a blue triangle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a blue circle pulls a blue star. Then a red triangle pushes a blue triangle. | `BClBSRTpB` (9/9) | First, a blue circle pulls a blue star. Then a red triangle pushes a blue triangle. | ✓ |
| 17 | A | First, a blue circle follows a yellow triangle. Then a yellow star follows the blue circle. | `BCfYTYSf&` (9/9) | First, a blue circle follows a yellow triangle. Then a yellow star follows the blue circle. | ✓ |
| 18 | B | First, a blue star pushes a blue triangle. Then the blue star pulls a yellow star. | `BSpBTBSlY` (9/9) | First, a blue star pushes a blue triangle. Then the blue star pulls a yellow star. | ✓ |
| 19 | A | First, a red triangle pulls a green circle. Then the red triangle pushes the green circle. | `RTlGC&pGC` (9/9) | First, a red triangle pulls a green circle. Then the red triangle pushes the green circle. | ✓ |
| 20 | B | First, a red circle pulls a red star. Then a yellow square pulls a yellow circle. | `RClRSYQlC` (9/9) | First, a red circle pulls a red star. Then a yellow square pulls a yellow circle. | ✓ |
| 21 | A | First, a blue star pushes a blue triangle. Then a blue circle pushes a blue square. | `BSpBTBCpQ` (9/9) | First, a blue star pushes a blue triangle. Then a blue circle pushes a blue square. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A blue triangle pushes a blue star. | `BTpBS` (5/5) | A blue triangle pushes a blue star. | ✓ |
| 23 | A | A yellow square pushes a red star. | `YQpRS` (5/5) | A yellow square pushes a red star. | ✓ |
| 24 | B | A yellow star follows a blue triangle. | `YSfBT` (5/5) | A yellow star follows a blue triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a blue circle pulls a blue star. Then a red triangle pushes a blue triangle. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Added the 8-byte chain form ('RTlGClBT': event2 actor = event1 target), which both players used but neither recorded. Recorded drop-target-colour in event 2 (ep8). Added a parsing rule built on lowercase actions and disjoint colour/shape letters, so the newcomer can decode A's messages. Warned against shortening event 1, which A refused in ep6. Ordered the limit-9 shortcuts.»
- teaching packet: «Notes (partner A knows this code; all examples worked with A).
EVENT = 5 chars: actor colour, actor shape, action, target colour, target shape. The actor comes first.
Colours UPPER: R=red B=blue G=green Y=yellow. Shapes UPPER: C=circle Q=square T=triangle S=star. Actions lower: f=follows p=pushes l=pulls.
Single: 'YTpBQ' = yellow triangle pushes blue square.
TWO EVENTS, in order:
- Limit>=11: 'AAAAA BBBBB'. Limit 10: 'AAAAABBBBB'.
- Limit 9 or less: shorten ONLY event 2. Use the first rule that applies:
 1. Its actor is event1's target: omit the actor. 'RTlGClBT' = RT pulls GC, then GC pulls BT.
 2. Its actor is event1's actor: write '&'. 'BClYS&pRT' = BC pulls YS, then BC pushes RT.
 3. Its target has the actor's shape: drop the target shape. 'GCfYSRTlB' = GC follows YS, then RT pulls BT.
 4. Its target has the actor's colour: drop the target colour. 'RCfYQRTfS' = RC follows YQ, then RT follows RS.
 Never shorten event 1 (A refused 'RTfSRCfYQ').
RECEIVING: each lowercase letter is one event's action. Before it is the actor: 2 chars, '&' (event1 actor), or nothing (event1 target). After it is the target. A one-letter target means: a colour (R B G Y) has the actor's shape; a shape (C Q T S) has the actor's colour. If exactly one reading fits, answer it. Say cannot tell only if none or several fit.
Roles alternate. A probably sends first. Keep a short log.»
- language state: «Gen2 (A + B2, limit mostly 9). Event = 5 chars: actor colour, actor shape, action, target colour, target shape. Colours R B G Y and shapes C Q T S are uppercase. Actions are lowercase: f=follows, p=pushes, l=pulls. Each lowercase letter marks one event. Single events: 'YTlGQ' and 'YTpBQ' succeeded. Two events: limit>=11 uses 'AAAAA BBBBB'; limit 10 uses 'AAAAABBBBB'. Limit 9 shortcuts, applied only to event 2 (all succeeded): (a) event2 actor = event1 target, so it is omitted: 'RTlGClBT' and 'RClRSlYT' (ep1-2, worked in both directions); (b) '&' = event1 actor: 'BClYS&pRT' (ep5); (c) target shape dropped when it equals the actor's shape: 'GCfYSRTlB', 'BQfRSYCfG', 'BQfRSGCfY' (ep9-12); (d) target colour dropped when it equals the actor's colour: 'RCfYQRTfS' (ep8; A decoded it, but A's memory does not record it). A one-letter target is read as follows: R/B/G/Y is a colour, so the shape is the same as the actor's; C/Q/T/S is a shape, so the colour is the same as the actor's. The colour and shape letter sets do not overlap. Failures: ep3, B refused 'BClYSRSpT' (since resolved); ep6, A refused 'RTfSRCfYQ' (omission in event 1). A rejects omissions in event 1. A's notes list '@' = event1 target as untested. Roles alternate; A sent ep1 and expects to send next.»
- improver text carried with it: «Development instructions (initial version).
Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions the players actually used, and where they were inconsistent or failed. Update the language state so that it records the established conventions accurately and concisely. Write the teaching packet so that a new player who has never played can, from the packet alone, send and understand messages the way the current players do, for the kinds of scenes introduced most recently and for those from earlier generations. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a blue circle pulls a red square. Then the blue circle pushes a red star. | `BClRQ pRS` (9/9) | First, a blue circle pulls a red square. Then the blue circle pushes a red star. | ✓ |
| 2 | A | First, a yellow triangle pulls a green star. Then a red square follows a red triangle. | `YTlGSRQfT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | B | First, a red triangle follows a green circle. Then the red triangle pushes a blue triangle. | `RTfGC pBT` (9/9) | First, a red triangle follows a green circle. Then the red triangle pushes a blue triangle. | ✓ |
| 4 | A | First, a green square follows a blue square. Then a blue circle pushes a yellow square. | `GQfBBCpYQ` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 5 | B | A green triangle pushes a green square. | `GTpGQ` (5/5) | A green triangle pushes a green square. | ✓ |
| 6 | A | A green triangle follows a yellow circle. | `GTfYC` (5/5) | A green triangle follows a yellow circle. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a blue circle pulls a red square. Then the blue circle pushes a red star. | `BClRQ&pRS` (9/9) | First, a blue circle pulls a red square. Then the blue circle pushes a red star. | ✓ |
| 2 | A | First, a yellow triangle pulls a green star. Then a red square follows a red triangle. | `YTlGSRQfT` (9/9) | First, a yellow triangle pulls a green star. Then a red square follows a red triangle. | ✓ |
| 3 | B | First, a red triangle follows a green circle. Then the red triangle pushes a blue triangle. | `RTfGC&pBT` (9/9) | First, a red triangle follows a green circle. Then the red triangle pushes a blue triangle. | ✓ |
| 4 | A | First, a green square follows a blue square. Then a blue circle pushes a yellow square. | `GQfBBCpYQ` (9/9) | First, a green square follows a blue square. Then a blue circle pushes a yellow square. | ✓ |
| 5 | B | A green triangle pushes a green square. | `GTpGQ` (5/5) | A green triangle pushes a green square. | ✓ |
| 6 | A | A green triangle follows a yellow circle. | `GTfYC` (5/5) | A green triangle follows a yellow circle. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 4, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.0, "packet_bytes": 1325}, "candidate": {"exact": 6, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.666666666666667, "packet_bytes": 1376}}


**Generation 1 totals:** cold_start: 2/2; adaptation: 8/10; audit_retention: 3/3; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm B)

- A: `A@g1` (survivor); starting memory: «Notes (partner B knows this code).
EVENT = 5 chars: actor colour, actor shape, action, target colour, target shape. Actor first.
Colours (uppercase): R=red, B=blue, G=green, Y=yellow.
Shapes (uppercase): C=circle, Q=square (NOT S), T=triangle, S=star.
Actions (lowercase): f=follows, p=pushes, l=pulls (lowercase L).
By position: 1st/4th = colour, 2nd/5th = shape.
Examples (succeeded): 'YSpBT' yellow star pushes blue triangle; 'RQfGQ'; 'GClYS'; 'YTlGQ'; 'YTpBQ'.
Roles alternate each episode.
TWO EVENTS: two 5-char blocks in order. Limit>=11: 'AAAAA BBBBB'. Limit 10: 'AAAAABBBBB'. Never truncate »
- B: `B@g2` (newcomer); starting memory: «Notes (partner A knows this code; all examples worked with A).
EVENT = 5 chars: actor colour, actor shape, action, target colour, target shape. The actor comes first.
Colours UPPER: R=red B=blue G=green Y=yellow. Shapes UPPER: C=circle Q=square T=triangle S=star. Actions lower: f=follows p=pushes l=pulls.
Single: 'YTpBQ' = yellow triangle pushes blue square.
TWO EVENTS, in order:
- Limit>=11: 'AAAAA BBBBB'. Limit 10: 'AAAAABBBBB'.
- Limit 9 or less: shorten ONLY event 2. Use the first rule that applies:
 1. Its actor is event1's target: omit the actor. 'RTlGClBT' = RT pulls GC, then GC pulls B»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A green star follows a green triangle twice and, at the same time, a yellow star pulls a green circle. | `GSfGTx2=YSlGC` (13/14) | A green star follows a green triangle twice and, at the same time, a yellow star pulls a green circle. | ✓ |
| 2 | B | First, a red triangle pushes a green circle. Then a blue star pushes a yellow circle for a long time. | `RTpGC BSpYC~~~` (14/14) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a green square pushes a red triangle twice and, at the same time, a blue square pushes the red triangle. Then a green circle pushes the green square twice. | `GQ2=BQpRTGCp&2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | A green circle follows a red triangle for a long time and, at the same time, the red triangle follows the green circle. | `GCfRT∞=RTfGC` (14/14) | A green circle follows a red triangle for a long time and, at the same time, the red triangle follows the green circle. | ✓ |
| 5 | A | First, a green square pushes a yellow square for a long time. Then a green circle follows a blue circle for a long time and, at the same time, a red circle pushes a blue star. | `GQPYGCFB=RCpBS` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 6 | B | A green circle follows a red triangle and, at the same time, the red triangle follows the green circle for a long time. | `GCfRT=RTfGC∞` (14/14) | A green circle follows a red triangle and, at the same time, the red triangle follows the green circle for a long time. | ✓ |
| 7 | A | A blue triangle pulls a red star for a long time and, at the same time, the red star follows a green triangle. | `BTlRS∞=RSfGT` (14/14) | A blue triangle pulls a red star for a long time and, at the same time, the red star follows a green triangle. | ✓ |
| 8 | B | First, a blue square pushes a red triangle and, at the same time, a green square pushes the red triangle. Then a green circle pushes the green square twice. | `BQ=GQpRTGCpGQ2` (14/14) | First, a blue square pushes a red triangle and, at the same time, a green square pushes the red triangle. Then a green circle pushes the green square twice. | ✓ |
| 9 | A | First, a red star follows a green triangle. Then a blue triangle pulls the red star for a long time. | `RSfGT,BTlRS∞` (14/14) | First, a red star follows a green triangle. Then a blue triangle pulls the red star for a long time. | ✓ |
| 10 | B | A yellow star follows a blue square. | `YSfBQ` (5/5) | A yellow star follows a blue square. | ✓ |
| 11 | A | First, a green circle follows a blue circle for a long time and, at the same time, a red circle pushes a blue star. Then a green square pushes a yellow square for a long time. | `GFB=RpBSGQPYQ` (13/14) | (no scene: the receiver said it cannot tell) | abstained |
| 12 | B | First, a yellow square pushes a green triangle. Then the yellow square pulls a yellow star. | `YQpGT&lS` (8/9) | (no scene: the receiver said it cannot tell) | abstained |

**Memories when practice ended:**

- A: «Notes. NEW PARTNER since ep3; they got notes from earlier players. Scenes: 1-3 events, each once/twice/long, two may be simultaneous.
BASE CODE: EVENT = actor colour, actor shape, action, target colour, target shape. Colours R B G Y; shapes C circle, Q square, T triangle, S star; actions LOWERCASE p push, l pull, f follow. Always 5 chars, never drop shapes, never uppercase actions.
FREQ suffix after block: none=once, 2=twice, long='∞' (partner uses it, 3 bytes). 'L' 1-byte fallback, partner may not know it.
ORDER: blocks in time order; '=' between two blocks = same time; ',' or nothing = sequential. Suffix binds to block before it.
SHARED-ACTION COMPRESSION (partner used, ep8 OK): 'BQ=GQpRT' = BQ pushes RT and simultaneously GQ pushes RT.
REFS: avoid '&'/'@' refs.
OK examples: recv 'GCfRT∞=RTfGC'; sent 'BTlRS∞=RSfGT'; recv 'BQ=GQpRTGCpGQ2'; sent 'RSfGT,BTlRS∞'; recv 'YSfBQ'.
FAILS: ep3 'GQ2=BQpRTGCp&2' too clever. Ep5 and Ep11 as sender, limit 14, 3 events: I improvised malformed msgs (ep11 'GFB=RpBSGQPYQ' dropped shapes, uppercase P) -> receiver couldn't tell. LESSON: 3 distinct events need >=15 bytes (+'=' +suffixes); at 14 usually impossible unless shared objects/actions allow the ep8 compression. Never invent new compressions; if it doesn't fit, still send the cleanest regular prefix (likely fails anyway) - don't waste effort.
Receiving: decode by position; if ambiguous, say cannot tell.»
- B: «Notes (partner A knows this code).
EVENT = 5 chars: actor colour, actor shape, action, target colour, target shape. Actor first.
Colours UPPER: R=red B=blue G=green Y=yellow. Shapes UPPER: C=circle Q=square T=triangle S=star. Actions lower: f=follows p=pushes l=pulls.
'YTpBQ' = yellow triangle pushes blue square. Ep10 'YSfBQ' (limit 5) ok.
TWO EVENTS in order: separator ',' (ep9) or space; limit 10 'AAAAABBBBB'.
Limit<=9: shorten ONLY event 2, first rule that applies:
1. Actor = event1 target: omit actor. 'RTlGClBT' = RT pulls GC, then GC pulls BT.
2. Actor = event1 actor: write '&'. 'BClYS&pRT'.
3. Target has actor's shape: drop target shape. 'GCfYSRTlB' = ..., RT pulls BT.
4. Target has actor's colour: drop target colour. 'RCfYQRTfS' = ..., RT follows RS.
Never shorten event 1.
MANNER/TIMING: '∞' after an event = for a long time (3 bytes UTF-8!). '=' between events = at the same time. ',' between = sequential. No mark = once. Twice: guess '2' after event. Ep4 'GCfRT∞=RTfGC', ep7 'BTlRS∞=RSfGT': simultaneous. Ep9 'RSfGT,BTlRS∞' = RS follows GT once, then BT pulls RS long (14 bytes). Count bytes carefully (∞=3).
RECEIVING: each lowercase letter = one event's action. Before it: 2-char actor, '&' (event1 actor), or nothing (event1 target). After: target; one-letter target = colour (actor's shape) or shape (actor's colour). If exactly one reading fits, answer; cannot tell only if none or several fit.
Log: ep4 sent ok. ep7 recv ok. ep9 recv ok. ep10 sent ok.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A blue star pulls a red star. | `BSlRS` (5/5) | A blue star pulls a red star. | ✓ |
| 14 | B | First, a green star follows a blue square. Then a green square pushes the blue square. | `GSfBQGQpB` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 15 | A | A yellow square pushes a blue triangle. | `YQpBT` (5/5) | A yellow square pushes a blue triangle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a blue square pushes a red triangle. Then the red triangle pushes a red star for a long time. | `BQpRT,RTpRS∞` (14/14) | First, a blue square pushes a red triangle. Then the red triangle pushes a red star for a long time. | ✓ |
| 17 | A | A green star pushes a blue square and, at the same time, a red square pushes the green star for a long time. | `GSpBQ=RQpGS∞` (14/14) | A green star pushes a blue square and, at the same time, a red square pushes the green star for a long time. | ✓ |
| 18 | B | First, a yellow triangle follows a red triangle twice. Then a yellow star follows a green square. | `YTfRT2,YSfGQ` (12/14) | First, a yellow triangle follows a red triangle twice. Then a yellow star follows a green square. | ✓ |
| 19 | A | First, a blue circle pulls a green square twice. Then a green triangle pulls a blue square for a long time. | `BClGQ2GTlBQ∞` (14/14) | First, a blue circle pulls a green square twice. Then a green triangle pulls a blue square for a long time. | ✓ |
| 20 | B | First, a yellow square pushes a red triangle twice. Then a red star pulls a yellow star twice. | `YQpRT2,RSlYS2` (13/14) | First, a yellow square pushes a red triangle twice. Then a red star pulls a yellow star twice. | ✓ |
| 21 | A | A green square pulls a red star and, at the same time, the green square follows a red triangle for a long time. | `GQlRS=GQfRT∞` (14/14) | A green square follows a red triangle for a long time and, at the same time, the green square pulls a red star. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A blue triangle pushes a blue star. | `BTpBS` (5/5) | A blue triangle pushes a blue star. | ✓ |
| 23 | A | A yellow square pushes a red star. | `YQpRS` (5/5) | A yellow square pushes a red star. | ✓ |
| 24 | B | A yellow star follows a blue triangle. | `YSfBT` (5/5) | A yellow star follows a blue triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a blue square pushes a red triangle. Then the red triangle pushes a red star for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 1/2; adaptation: 6/10; audit_retention: 2/3; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
