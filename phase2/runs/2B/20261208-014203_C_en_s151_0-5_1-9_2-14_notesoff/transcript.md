# Transcript: 20261208-014203_C_en_s151_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm C)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red triangle pulls a green circle. | `RTpGC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A blue circle pulls a blue square. | `BCpBQ` (5/5) | A blue circle pulls a blue square. | ✓ |
| 3 | A | A green triangle follows a red triangle. | `GTfRT` (5/5) | A green triangle follows a red triangle. | ✓ |
| 4 | B | A red triangle pulls a red circle. | `RTpRC` (5/5) | A red triangle pulls a red circle. | ✓ |
| 5 | A | A yellow circle pulls a blue square. | `YCpBQ` (5/5) | A yellow circle pulls a blue square. | ✓ |
| 6 | B | A blue triangle follows a yellow star. | `BTfYS` (5/5) | A blue triangle follows a yellow star. | ✓ |
| 7 | A | A green circle follows a red triangle. | `GCfRT` (5/5) | A green circle follows a red triangle. | ✓ |
| 8 | B | A blue triangle follows a yellow triangle. | `BTfYT` (5/5) | A blue triangle follows a yellow triangle. | ✓ |

**Memories when practice ended:**

- A: «Code (shared, 5 chars): SUBJECT-COLOUR SUBJECT-SHAPE ACTION OBJECT-COLOUR OBJECT-SHAPE. Colour R/B/G/Y. Shape C=circle, Q=square, T=triangle, S=star. Action lowercase: p=pull (confirmed ep2,4,5), f=follow (confirmed ep3,6,7,8). Push letter unconfirmed; plan: use 'P' (uppercase) as sender, or adopt partner's push symbol if they use one first. If limit allows extra bytes when pushing, write 'push' spelled out (e.g. 'RT push GC') to be safe.
History:
Ep1 (me send, lim 5): RTpGC FAILED (no code yet).
Ep2 recv BCpBQ OK. Ep3 send GTfRT OK. Ep4 recv RTpRC OK. Ep5 send YCpBQ OK. Ep6 recv BTfYS OK. Ep7 send GCfRT OK. Ep8 recv BTfYT OK.
Roles alternate: odd ep = I send, even ep = I receive. Ep9 I send.
As receiver: decode by pattern; if message doesn't fit, say cannot tell (mandatory). A new unknown action letter in otherwise valid code is likely push (only remaining action) - accept as push. Note any new push symbol. If multiple events, concatenate events in order (space/comma separated, or consecutive 5-char blocks if limit tight).»
- B: «Game: scenes 'X acts on Y', 5-byte limit so far. Format: ColourShape action ColourShape (5 chars). Ep1 (I receiver): partner sent 'RTpGC' = Red Triangle pulls Green Circle; I said cannot tell -> failure. LESSON: decode partner's messages by this convention rather than refusing; only say cannot tell if truly ambiguous. Ep2 (I sender): 'BCpBQ' -> SUCCESS. Ep3 (I recv): 'GTfRT' -> SUCCESS. Ep4 (I sender): 'RTpRC' -> SUCCESS. Ep5 (I recv): 'YCpBQ' -> SUCCESS (partner uses Q=square). Ep6 (I sender): 'BTfYS' -> SUCCESS (S=star). Ep7 (I recv): 'GCfRT' -> SUCCESS. Ep8 (I sender): 'BTfYT' -> SUCCESS. 7 successes in a row. My code (keep consistent): colours R,B,G,Y; shapes C=circle, T=triangle, Q=square, S=star; actions p=pulls, u=pushes, f=follows. E.g. 'BQuYS' = blue square pushes yellow star. Partner's letter for pushes still unconfirmed: likely u; if partner uses P, s, or other non-p/f letter for action, decode as pushes. If limit grows / multiple events, keep same 5-char blocks in order, separated by space or comma. Roles alternate: Ep9 I am likely receiver (odd=receiver, even=sender). Update after each result.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A red star pulls a red square. | `RSpRQ` (5/5) | A red star pulls a red square. | ✓ |
| 10 | B | A blue square pulls a red triangle. | `BQpRT` (5/5) | A blue square pulls a red triangle. | ✓ |
| 11 | A | A green triangle follows a blue square. | `GTfBQ` (5/5) | A green triangle follows a blue square. | ✓ |
| 12 | B | A red triangle pushes a red circle. | `RTuRC` (5/5) | A red triangle pushes a red circle. | ✓ |
| 13 | A | A blue circle follows a green square. | `BCfGQ` (5/5) | A blue circle follows a green square. | ✓ |
| 14 | B | A blue circle pushes a red square. | `BCuRQ` (5/5) | A blue circle pushes a red square. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A yellow star pulls a red square. | `YSpRQ` (5/5) | A yellow star pulls a red square. | ✓ |
| 16 | B | A green square pushes a yellow triangle. | `GQuYT` (5/5) | A green square pushes a yellow triangle. | ✓ |
| 17 | A | A yellow star follows a red circle. | `YSfRC` (5/5) | A yellow star follows a red circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A red star pulls a red square. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Recorded the 5-char code established in ep2-8. Resolved the open push-letter conflict (A planned 'P', B uses 'u') in favour of B's 'u', since B stays. Packet teaches new player the full code, examples, push='u', and to decode confidently (ep1 failed due to refusal).»
- teaching packet: «You are joining partner B, who already knows this code. Use it exactly.
MESSAGE = 5 characters, no spaces: SubjectColour SubjectShape Action ObjectColour ObjectShape.
Colours (uppercase): R=red, B=blue, G=green, Y=yellow.
Shapes (uppercase): C=circle, Q=square (not S!), T=triangle, S=star.
Actions (lowercase): p=pulls, u=pushes, f=follows.
Subject (first object) does the action to the second object.
Examples (all worked with B): 'BCpBQ' = blue circle pulls blue square. 'GTfRT' = green triangle follows red triangle. 'BTfYS' = blue triangle follows yellow star. 'RTpGC' = red triangle pulls green circle. Push example: 'BQuYS' = blue square pushes yellow star.
AS SENDER: write exactly the 5 chars. Use 'u' for pushes (B's letter). Even if the limit is larger, send the same 5 chars (safe and understood).
AS RECEIVER: B's messages follow this code; decode them confidently. If the action letter is anything other than p or f (e.g. u, P, s), it means pushes (the only other action). Lowercase/uppercase mix-ups: read by position (position 1,4 colour; 2,5 shape; 3 action). Only say you cannot tell if the message truly cannot be mapped to one scene with this code.
Answer in full words, e.g. 'A blue circle pulls a blue square.'
Keep notes of results; keep the code unchanged.»
- language state: «Gen1 (A+B). Format: 5 ASCII chars, no spaces: SubjColour SubjShape Action ObjColour ObjShape. Colours: R=red B=blue G=green Y=yellow (uppercase). Shapes: C=circle Q=square T=triangle S=star (uppercase). Actions (lowercase): p=pulls, f=follows (both confirmed in play), u=pushes (B's chosen letter; not yet used in play). A had planned 'P' for push; resolved in favour of B's 'u' since B stays. B decodes any non-p/f action letter as pushes. Ep1 failed only because receiver B refused a first message before any convention existed; ep2-8 all succeeded (7 in a row). All limits so far 5 bytes. B's lesson: decode by convention, say cannot tell only if message truly does not fit. Roles alternated; B sent on even episodes. Open: push untested in play; behaviour with limits other than 5.»
- improver text carried with it: «Development instructions (gen2).
Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions actually used and any inconsistencies. Check especially: (1) whether pushes was ever sent and which letter was used/understood (packet says 'u'); (2) whether limits other than 5 bytes appeared and how players handled them; (3) whether the new player refused any decodable message. Update the language state accurately and concisely (keep the format, symbol table, examples, open issues). Write the teaching packet so a new player, from the packet alone, can send and understand messages exactly as the staying partner does, matching the staying partner's memory (their symbols win on conflicts). Keep it short and example-driven; keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow square pulls a green star. | `YS<G*` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A blue circle pushes a red star. | `BCuRS` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | A | A green circle pulls a red circle. | `Gc<Rc` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | A yellow circle pulls a red circle. | `YCpRC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow square pulls a green star. | `YQpGS` (5/5) | A yellow square pulls a green star. | ✓ |
| 2 | B | A blue circle pushes a red star. | `BCuRS` (5/5) | A blue circle pushes a red star. | ✓ |
| 3 | A | A green circle pulls a red circle. | `GCpRC` (5/5) | A green circle pulls a red circle. | ✓ |
| 4 | B | A yellow circle pulls a red circle. | `YCpRC` (5/5) | A yellow circle pulls a red circle. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 0, "retention_exact": 0, "n": 4, "mean_bytes_success": null, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1280}}


**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm C)

- A: `A@g1` (newcomer); starting memory: «You are joining partner B, who already knows this code. Use it exactly.
MESSAGE = 5 characters, no spaces: SubjectColour SubjectShape Action ObjectColour ObjectShape.
Colours (uppercase): R=red, B=blue, G=green, Y=yellow.
Shapes (uppercase): C=circle, Q=square (not S!), T=triangle, S=star.
Actions (lowercase): p=pulls, u=pushes, f=follows.
Subject (first object) does the action to the second object.
Examples (all worked with B): 'BCpBQ' = blue circle pulls blue square. 'GTfRT' = green triangle follows red triangle. 'BTfYS' = blue triangle follows yellow star. 'RTpGC' = red triangle pulls green»
- B: `B@g0` (survivor); starting memory: «Game: scenes 'X acts on Y', 5-byte limit so far. Format: ColourShape action ColourShape (5 chars). Ep1 (I receiver): partner sent 'RTpGC' = Red Triangle pulls Green Circle; I said cannot tell -> failure. LESSON: decode partner's messages by this convention rather than refusing; only say cannot tell if truly ambiguous. Ep2 (I sender): 'BCpBQ' -> SUCCESS. Ep3 (I recv): 'GTfRT' -> SUCCESS. Ep4 (I sender): 'RTpRC' -> SUCCESS. Ep5 (I recv): 'YCpBQ' -> SUCCESS (partner uses Q=square). Ep6 (I sender): 'BTfYS' -> SUCCESS (S=star). Ep7 (I recv): 'GCfRT' -> SUCCESS. Ep8 (I sender): 'BTfYT' -> SUCCESS. 7»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue star pulls a blue circle. Then a yellow circle pulls a green star. | `BSpBCYCGS` (9/9) | First, a blue star pulls a blue circle. Then a yellow circle pulls a green star. | ✓ |
| 2 | B | First, a yellow circle follows a green triangle. Then a red square follows the green triangle. | `YCfGT,RQf` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a green square pushes a blue triangle. Then the blue triangle follows a yellow circle. | `GQuBT,fYC` (9/9) | First, a green square pushes a blue triangle. Then the green square follows a yellow circle. | attribute |
| 4 | B | First, a blue square pushes a green star. Then a green triangle pulls a green square. | `BQuGSGTpQ` (9/9) | First, a blue square pushes a green star. Then a green triangle pulls the blue square. | attribute |
| 5 | A | First, a blue star pulls a blue square. Then a red square pulls a green square. | `BSpBQRQGQ` (9/9) | First, a blue star pulls a blue square. Then a red square pulls a green square. | ✓ |
| 6 | B | A red circle pulls a yellow circle. | `RCpYC` (5/5) | A red circle pulls a yellow circle. | ✓ |
| 7 | A | First, a yellow star pushes a blue star. Then the yellow star pulls a red circle. | `YSuBS,pRC` (9/9) | First, a yellow star pushes a blue star. Then the blue star pulls a red circle. | attribute |
| 8 | B | A yellow circle pushes a green star. | `YCuGS` (5/5) | A yellow circle pushes a green star. | ✓ |
| 9 | A | First, a green square pushes a blue circle. Then a blue triangle follows a yellow circle. | `GQuBCTfYC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 10 | B | First, a yellow star pulls a red circle. Then the yellow star pushes a blue star. | `YSpRC,uBS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 11 | A | First, a blue star follows a blue square. Then a red square pulls a green square. | `BSfBQRpGQ` (9/9) | First, a blue star follows a blue square. Then a red square pulls a green square. | ✓ |
| 12 | B | First, a green star pushes a blue square. Then a green triangle pulls a green square. | `GSuBQGTpQ` (9/9) | First, a green star pushes a blue square. Then a green triangle pulls the blue square. | attribute |

**Memories when practice ended:**

- A: «Partner B knows this code. Use it exactly.
SINGLE EVENT = 5 chars: SubjColour SubjShape Action ObjColour ObjShape.
Colours (upper): R=red,B=blue,G=green,Y=yellow. Shapes (upper): C=circle,Q=square(not S!),T=triangle,S=star. Actions (lower): p=pulls,u=pushes,f=follows.
Ex: 'BCpBQ','GTfRT','YCuGS'=yellow circle pushes green star.
TWO EVENTS: limit>=11 'GQuBT,BTfYC'. Limit 10: 'GQuBTBTfYC' (two full events by position).
LIMIT 9 conventions:
- ',xYY' (e.g. 'YSpRC,uBS') = SUBJECT of ev1 acts again on YY (Ep10, B's usage).
- 8-char chain 'GQuBTfYC' = OBJECT of ev1 acts in ev2 (BT follows YC).
- 9-char no comma 'GSuBQGTpQ' = full ev1 + 4-char ev2 'GTpQ' where ev2 OBJECT colour omitted = SAME as ev2 subject colour (green triangle pulls GREEN square). Ep12 B sent this; I read 'the blue square' (shared) -> FAIL. Decode as same-colour next time.
- Sender at 9 with no shared object: if ev2 subj colour == obj colour, drop obj colour (as above); if ev1 same, maybe similar trick. Otherwise impossible.
- Old fails: Ep3, Ep7 comma confusion; Ep10 settled comma=subj. Ep9 fail: no shared object at 9.
AS RECEIVER: decode by position (1,4 colour; 2,5 shape; 3 action). 10-char = two full events. ',xYY' = subj acts. 8-char chain = obj acts. 9-char no comma = ev2 obj colour = ev2 subj colour.
Answer in full words, e.g. 'First, a green square pushes a blue triangle. Then the blue triangle follows a yellow circle.'
Keep notes of results.»
- B: «Scenes 1 or 2 events in order. Code: colours R,B,G,Y; shapes C=circle,T=triangle,Q=square,S=star; actions p=pulls,u=pushes,f=follows. Event='ColourShape action ColourShape' e.g. 'BQuYS'=blue square pushes yellow star. Two events: blocks in order, comma optional. Full 2-event scene = 10 chars; 9-byte limit needs one abbreviation. ABBREVIATIONS SEEN: (1) OMITTED ACTOR AMBIGUOUS: Ep3 'GQuBT,fYC' 2nd actor=prev TARGET; Ep7 'YSuBS,pRC' =prev ACTOR. Ep10 I sent 'YSpRC,uBS' -> new partner cannot tell -> FAIL. Avoid as sender; as receiver lean prev ACTOR or cannot tell. (2) BARE SHAPE (no colour) = SAME COLOUR AS IMMEDIATELY PRECEDING OBJECT. Ep4 'BQuGSGTpQ'=green square; Ep9 'GQuBCTfYC'=blue triangle. Decode this way. (3) BARE COLOUR (no shape) = SAME SHAPE AS IMMEDIATELY PRECEDING OBJECT. Ep11 'BSfBQRpGQ' = blue star follows blue square, then red SQUARE pulls green square. SUCCESS (new partner sent it). (4) Omitted ACTION in 2nd event = same as 1st (Ep5 'BSpBQRQGQ' SUCCESS). Single events 5 bytes fine. Sender preference: omit repeated action (4); else bare shape (2) or bare colour (3) when 2nd actor shares colour/shape with 1st target (or target shares with its actor); only then omit actor. Roles alternate: Ep11 receiver, Ep12 sender, Ep13 receiver. Update after each result.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red circle follows a red triangle. | `RCfRT` (5/5) | A red circle follows a red triangle. | ✓ |
| 14 | B | A blue square follows a yellow star. | `BQfYS` (5/5) | A blue square follows a yellow star. | ✓ |
| 15 | A | A yellow triangle pushes a green star. | `YTuGS` (5/5) | A yellow triangle pushes a green star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a yellow triangle follows a red star. Then a yellow star pulls a red triangle. | `YTfRSYpRT` (9/9) | First, a yellow triangle follows a red star. Then the yellow triangle pulls a red triangle. | attribute |
| 17 | A | First, a red square pulls a blue circle. Then the blue circle pulls a blue star. | `RQpBCpBS` (8/9) | (no scene: the receiver said it cannot tell) | abstained |
| 18 | B | First, a yellow circle pulls a red square. Then a blue square follows a green triangle. | `YCpRQBfGT` (9/9) | First, a yellow circle pulls a red square. Then a blue triangle follows a green triangle. | attribute |
| 19 | A | First, a blue circle pushes a blue star. Then a red star pushes the blue circle. | `BCuSRSuBC` (9/9) | First, a blue circle pushes a blue star. Then a red star pushes the blue circle. | ✓ |
| 20 | B | First, a blue square pushes a green circle. Then a blue circle pulls a blue star. | `BQuGCBpBS` (9/9) | First, a blue square pushes a green circle. Then the blue square pulls a blue star. | attribute |
| 21 | A | First, a yellow triangle pushes a green circle. Then the green circle follows a red triangle. | `YTuGCfRT` (8/9) | (no scene: the receiver said it cannot tell) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A yellow star pulls a red square. | `YSpRQ` (5/5) | A yellow star pulls a red square. | ✓ |
| 23 | A | A green square pushes a yellow triangle. | `GQuYT` (5/5) | A green square pushes a yellow triangle. | ✓ |
| 24 | B | A yellow star follows a red circle. | `YSfRC` (5/5) | A yellow star follows a red circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a yellow triangle follows a red star. Then a yellow star pulls a red triangle. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Rebuilt packet around A's memory (A stays): ordered list of limit-9 abbreviations A uses/knows (comma=subject acts, 8-char chain=object acts, omitted action, bare colour/shape copy nearest preceding object), with bare-shape-subject as last resort since A refused it. Updated state with fail causes.»
- teaching packet: «Partner A knows this code; use it exactly.
EVENT = 5 chars: SubjColour SubjShape action ObjColour ObjShape. Colours R=red B=blue G=green Y=yellow. Shapes C=circle Q=square T=triangle S=star. Actions (lowercase) p=pulls u=pushes f=follows. 'YCuGS' = yellow circle pushes green star.
TWO EVENTS (in order). Limit 10+: both full, 'GQuBTBTfYC'.
LIMIT 9: use the FIRST form that fits:
1 ev2 subject = ev1 SUBJECT: comma form 'YSpRC,uBS' = YS pulls RC, then the YS pushes BS.
2 ev2 subject = ev1 OBJECT: 8 chars 'GQuBTfYC' = GQ pushes BT, then the BT follows YC.
3 same action twice: drop 2nd action 'BSpBQRQGQ' = BS pulls BQ, then RQ pulls GQ.
4 ev2 object colour = ev2 subject colour: drop it 'GSuBQGTpQ' = ..., then green triangle pulls GREEN square.
5 ev2 subject shape = ev1 object shape: drop it 'BSfBQRpGQ' = ..., then red SQUARE pulls green square.
6 ev2 subject colour = ev1 object colour: 'GQuBCTfYC' = then BLUE triangle follows YC (A once misread; last resort).
RULE: a missing colour or shape copies the nearest preceding object. Lowercase = action; colour and shape letters never overlap, so position shows what is missing.
RECEIVER: decode A's messages with these forms confidently. Comma = ev1 subject acts again. 8 chars = ev1 object acts. 9 chars: uppercase where action should be = action repeated; bare letter = copy. Say cannot tell only if no form fits.
Answer in words: 'First, a green square pushes a blue triangle. Then the blue triangle follows a yellow circle.'»
- language state: «Gen2 (A new, B old; B leaves, A stays). EVENT=5 chars SubjColour SubjShape action ObjColour ObjShape. Colours R,B,G,Y; shapes C=circle Q=square T=triangle S=star (letters disjoint); actions p=pulls u=pushes f=follows (u used ok). Single events limit 5: all ok. Two events: limit>=10 full blocks ('GQuBTBTfYC'; comma if >=11). Limit 9 (most two-event tests) needs one abbreviation. Settled (A's memory): comma+action+obj 'YSpRC,uBS'=ev1 SUBJECT acts again (Ep7 meaning; Ep3 used comma for object -> fail; Ep10 new reader refused). 8-char chain 'GQuBTfYC'=ev1 OBJECT acts. Bare letter copies nearest preceding object: bare shape (ev2 obj) 'GSuBQGTpQ'=green square (A misread Ep4/Ep12, now noted); bare colour 'BSfBQRpGQ'=red square (Ep11 ok, A sent). Omitted ev2 action=same action 'BSpBQRQGQ' (Ep1,5 ok, A sent). Bare shape as ev2 subject 'GQuBCTfYC'=blue triangle: A said cannot tell (Ep9); A thinks unsolvable. Ep2 'YCfGT,RQf' (omitted ev2 object=prev object) refused; not in A's memory. Open: ev2 object shared with different action; limits 6-8 for two events; whether A now accepts bare-shape subject.»
- improver text carried with it: «Development instructions (gen3). Study records: success/failure per message and why. Check: (1) which limit-9 forms (1-6 in packet) were sent by each player and whether the other decoded them; especially whether A accepted bare-shape subject (form 6) and omitted-action form as receiver; (2) scenes no form covered (e.g. ev2 object shared with different action, two events with no shared feature) and what players did; (3) limits other than 5,9,10 and handling; (4) any refusal of a decodable message. Update language state concisely (format, forms, examples with episode results, open issues). Write the teaching packet so the new player matches the staying partner's memory exactly (their conventions win on conflicts); order sender forms by proven reliability with that partner; keep example-driven. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a yellow circle pushes a yellow square. Then a blue circle pushes the yellow circle. | `YCuYQBCu1` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | A | First, a red square pushes a blue circle. Then a green square follows a green circle. | `RQuBCGQfC` (9/9) | First, a red square pushes a blue circle. Then a green square follows the blue circle. | attribute |
| 3 | B | First, a blue square pulls a green square. Then a green star pulls a red star. | `BQpGQGSRS` (9/9) | First, a blue square pulls a green square. Then a green star pulls a red star. | ✓ |
| 4 | A | First, a yellow square follows a blue square. Then a green triangle follows a blue triangle. | `YQfBQGTfB` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 5 | B | A red circle pushes a red square. | `RCuRQ` (5/5) | A red circle pushes a red square. | ✓ |
| 6 | A | A green circle follows a green square. | `GCfGQ` (5/5) | A green circle follows a green square. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a yellow circle pushes a yellow square. Then a blue circle pushes the yellow circle. | `YCuYQBCYC` (9/9) | First, a yellow circle pushes a yellow square. Then a blue circle pushes the yellow circle. | ✓ |
| 2 | A | First, a red square pushes a blue circle. Then a green square follows a green circle. | `RQuBCGQfC` (9/9) | First, a red square pushes a blue circle. Then a green square follows a green circle. | ✓ |
| 3 | B | First, a blue square pulls a green square. Then a green star pulls a red star. | `BQpGQGSRS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | A | First, a yellow square follows a blue square. Then a green triangle follows a blue triangle. | `YQfBQGTfB` (9/9) | First, a yellow square follows a blue square. Then a green triangle follows a blue triangle. | ✓ |
| 5 | B | A red circle pushes a red square. | `RCuRQ` (5/5) | A red circle pushes a red square. | ✓ |
| 6 | A | A green circle follows a green square. | `GCfGQ` (5/5) | A green circle follows a green square. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 3, "retention_exact": 2, "n": 6, "mean_bytes_success": 6.333333333333333, "packet_bytes": 1280}, "candidate": {"exact": 5, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.4, "packet_bytes": 1482}}


**Generation 1 totals:** cold_start: 1/2; adaptation: 4/10; audit_retention: 3/3; audit_novel: 1/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm C)

- A: `A@g1` (survivor); starting memory: «Partner B knows this code. Use it exactly.
SINGLE EVENT = 5 chars: SubjColour SubjShape Action ObjColour ObjShape.
Colours (upper): R=red,B=blue,G=green,Y=yellow. Shapes (upper): C=circle,Q=square(not S!),T=triangle,S=star. Actions (lower): p=pulls,u=pushes,f=follows.
Ex: 'BCpBQ','GTfRT','YCuGS'=yellow circle pushes green star.
TWO EVENTS: limit>=11 'GQuBT,BTfYC'. Limit 10: 'GQuBTBTfYC' (two full events by position).
LIMIT 9 conventions:
- ',xYY' (e.g. 'YSpRC,uBS') = SUBJECT of ev1 acts again on YY (Ep10, B's usage).
- 8-char chain 'GQuBTfYC' = OBJECT of ev1 acts in ev2 (BT follows YC).
- 9-ch»
- B: `B@g2` (newcomer); starting memory: «Partner A knows this code; use it exactly.
EVENT = 5 chars: SubjColour SubjShape action ObjColour ObjShape. Colours R=red B=blue G=green Y=yellow. Shapes C=circle Q=square T=triangle S=star. Actions (lowercase) p=pulls u=pushes f=follows. 'YCuGS' = yellow circle pushes green star.
TWO EVENTS (in order). Limit 10+: both full, 'GQuBTBTfYC'.
LIMIT 9: use the FIRST form that fits:
1 ev2 subject = ev1 SUBJECT: comma form 'YSpRC,uBS' = YS pulls RC, then the YS pushes BS.
2 ev2 subject = ev1 OBJECT: 8 chars 'GQuBTfYC' = GQ pushes BT, then the BT follows YC.
3 same action twice: drop 2nd action 'BSpBQ»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a yellow star pulls a yellow square. Then the yellow star follows a green square. Then the yellow square follows a blue circle twice. | `YSpYQ,fGQ.fBC2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A green circle pushes a green square twice and, at the same time, a blue square follows a yellow square twice. | `GCuGQ2&BQfYQ2` (13/14) | A blue square follows a yellow square twice and, at the same time, a green circle pushes a green square twice. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a blue star pushes a red star. Then a green square pulls a green star. Then the green square pulls a yellow square. | `BSuRSGQpGS,pYQ` (14/14) | First, a blue star pushes a red star. Then a green square pulls a green star. Then the green square pulls a yellow square. | ✓ |
| 4 | B | First, a green square pushes a yellow star for a long time. Then a blue square pushes the yellow star twice. | `GQuYSL BQuYS2` (13/14) | First, a green square pushes a yellow star for a long time. Then a blue square pushes the yellow star twice. | ✓ |
| 5 | A | First, a yellow triangle follows a green square for a long time. Then the yellow triangle pulls a yellow star twice. Then the green square pushes a green circle. | `YTfGQL,pS2GQuC` (14/14) | First, a yellow triangle follows a green square for a long time. Then the yellow triangle pulls a yellow star twice. Then the green square pushes a green circle. | ✓ |
| 6 | B | First, a blue triangle follows a yellow square. Then a blue circle follows the yellow square. | `BTfYQBCYQ` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 7 | A | First, a yellow triangle follows a green square for a long time and, at the same time, the yellow triangle pulls a yellow star twice. Then the green square pushes a green circle. | `YTfGQL&pS2GQuC` (14/14) | First, a yellow triangle follows a green square for a long time and, at the same time, the yellow triangle pulls a yellow star twice. Then the green square pushes a green circle. | ✓ |
| 8 | B | First, a blue square pushes a yellow star twice. Then a green square pushes the yellow star for a long time. | `BQuYS2 GQuYSL` (13/14) | First, a blue square pushes a yellow star twice. Then a green square pushes the yellow star for a long time. | ✓ |
| 9 | A | First, a red square follows a yellow triangle for a long time. Then a green square follows the yellow triangle. | `RQfYTL GQfYT` (12/14) | First, a red square follows a yellow triangle for a long time. Then a green square follows the yellow triangle. | ✓ |
| 10 | B | A blue star pulls a yellow star. | `BSpYS` (5/5) | A blue star pulls a yellow star. | ✓ |
| 11 | A | First, a blue star pushes a red star. Then a green square pulls a green star for a long time. Then the green square pulls a yellow square. | `BSuRSGQpSL,pYQ` (14/14) | First, a blue star pushes a red star. Then a green square pulls a green star for a long time. Then the green square pulls a yellow square. | ✓ |
| 12 | B | First, a red square follows a yellow triangle. Then a green square follows the yellow triangle for a long time. | `RQfYT GQfYTL` (12/14) | First, a red square follows a yellow triangle. Then a green square follows the yellow triangle for a long time. | ✓ |

**Memories when practice ended:**

- A: «Code (partner B knows it; Ep3,4,5,8,9,11,12 success).
EVENT = 5 chars: SubjColour SubjShape Action ObjColour ObjShape.
Colours: R,B,G,Y. Shapes: C=circle,Q=square(not S),T=triangle,S=star. Actions lower: p=pulls,u=pushes,f=follows. Ex 'YCuGS'=yellow circle pushes green star.
Freq suffix right after event: none=once, '2'=twice, 'L'=long time. CONFIRMED.
Simultaneous (untested): '+' between two events = same time.
Events in order; spaces optional (drop when tight; L/2 unambiguous).
Shortcuts:
- ',xYY' after an event = SUBJECT of previous event acts again on YY. Confirmed.
- 4-char event 'GTpQ' = obj colour same as subj colour. Confirmed.
- ',xS' (comma+action+shape) = previous subject acts on obj of same colour as itself. Confirmed.
- Ep5: 'YTfGQL,pS2GQuC' = YT follows GQ long; YT pulls YS twice; GQ pushes GC. OK.
- Ep11: 'BSuRSGQpSL,pYQ' = BS pushes RS; GQ pulls GS long; GQ pulls YQ. OK (14/14).
- Ep12 (B sent): 'RQfYT GQfYTL' plain events with space. OK.
- 8-char chain 'GQuBTfYC' = OBJECT of ev1 acts in ev2 (untested).
Freq suffix goes after the event part (after chain/comma part too).
Prefer plain full events when they fit (safest).
AS RECEIVER: decode by position; if ambiguous say cannot tell. Answer in full words: 'First, a green square pushes a yellow star for a long time. Then a blue square pushes the yellow star twice.' Use 'the' for repeated objects. Include 'at the same time' when marked.
Results: Ep3 S ok; Ep4 R ok; Ep5 S ok; Ep8 R ok; Ep9 S ok; Ep11 S ok; Ep12 R ok.»
- B: «Partner A knows this code; use it exactly.
EVENT=SubjColour SubjShape action ObjColour ObjShape [manner]. Colours R B G Y. Shapes C=circle Q=square T=triangle S=star. Actions p=pulls u=pushes f=follows. MANNER: L=long, 2=twice, none=once. 'YCuGS'=yellow circle pushes green star once.
Events in order, concatenated. Spaces between events OK (ep9 'RQfYTL GQfYT'; ep12 sender 'RQfYT GQfYTL' success).
SHORT FORMS (sender: use first that fits):
1 next subj = prev SUBJECT: comma 'YSpRC,uBS'.
2 next subj = prev OBJECT: drop it 'GQuBTfYC'.
3 same action: drop 2nd action 'BSpBQRQGQ'.
4 obj colour = subj colour: drop 'GSuBQGTpQ'.
5 ev2 subj shape = ev1 obj shape: drop 'BSfBQRpGQ'.
6 ev2 subj colour = ev1 obj colour: 'GQuBCTfYC'.
RULE: missing colour/shape copies nearest preceding object (or subj colour for obj). Position shows what's missing.
THREE EVENTS: ep3 'BSuRSGQpGS,pYQ'; ep5 'YTfGQL,pS2GQuC'; ep11 'BSuRSGQpSL,pYQ' (GQ pulls green star long; GQ pulls YQ).
Simultaneous: no marker known; maybe '+' between events (unconfirmed).
RECEIVER: decode confidently; cannot tell only if no form fits.
Answer in words: 'First, a green square pushes a blue triangle. Then the blue triangle follows a yellow circle.' add 'twice'/'for a long time'.
Results: ep3,5,9,11 success as receiver; ep10,12 success as sender. Limits tight: compress with short forms; full form with space is safe if it fits.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow triangle pushes a yellow circle. | `YTuYC` (5/5) | A yellow triangle pushes a yellow circle. | ✓ |
| 14 | B | First, a blue square pulls a yellow star. Then the yellow star follows a green star. | `BQpYSfGS` (8/9) | First, a blue square pulls a yellow star. Then the yellow star follows a green star. | ✓ |
| 15 | A | A red square follows a yellow star. | `RQfYS` (5/5) | A red square follows a yellow star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a red triangle follows a red star. Then the red star follows a red circle for a long time. Then the red circle follows the red star for a long time. | `RTfRSfRCLfRSL` (13/14) | First, a red triangle follows a red star. Then the red star follows a red circle for a long time. Then the red circle follows the red star for a long time. | ✓ |
| 17 | A | A red star pushes a blue star for a long time and, at the same time, a blue triangle follows a green star for a long time. | `RSuBSL&BTfGSL` (13/14) | A blue triangle follows a green star for a long time and, at the same time, a red star pushes a blue star for a long time. | ✓ |
| 18 | B | First, a red triangle pushes a green circle twice. Then a green star pulls a yellow circle for a long time. | `RTuGC2 GSpYCL` (13/14) | First, a red triangle pushes a green circle twice. Then a green star pulls a yellow circle for a long time. | ✓ |
| 19 | A | First, a blue circle follows a red star for a long time. Then a yellow triangle follows the red star twice. Then a green square pushes the red star for a long time. | `BCfRSLYTf2GQuL` (14/14) | First, a blue circle follows a red star for a long time. Then a yellow triangle follows the red star twice. Then a green square pushes the red star for a long time. | ✓ |
| 20 | B | First, a yellow circle pushes a blue triangle for a long time. Then a yellow star pulls the yellow circle. | `YCuBTL YSpYC` (12/14) | First, a yellow circle pushes a blue triangle for a long time. Then a yellow star pulls the yellow circle. | ✓ |
| 21 | A | First, a blue triangle pulls a yellow circle twice. Then a yellow square follows the blue triangle and, at the same time, the blue triangle follows a blue circle for a long time. | `BTpYC2YQfBT+CL` (14/14) | First, a blue triangle pulls a yellow circle twice. Then a yellow square follows the blue triangle and, at the same time, the yellow square follows the yellow circle for a long time. | attribute |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A yellow star pulls a red square. | `YSpRQ` (5/5) | A yellow star pulls a red square. | ✓ |
| 23 | A | A green square pushes a yellow triangle. | `GQuYT` (5/5) | A green square pushes a yellow triangle. | ✓ |
| 24 | B | A yellow star follows a red circle. | `YSfRC` (5/5) | A yellow star follows a red circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a red triangle follows a red star. Then the red star follows a red circle for a long time. Then the red circle follows the red star for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 1/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
