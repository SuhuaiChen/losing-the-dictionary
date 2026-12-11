# Transcript: 20261208-112406_C_en_s201_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm C)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red triangle pulls a green circle. | `RT<GC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A red square follows a yellow circle. | `RSfYC` (5/5) | A red square follows a yellow circle. | ✓ |
| 3 | A | A green circle pushes a blue square. | `GCpBS` (5/5) | A green circle pushes a blue square. | ✓ |
| 4 | B | A red triangle pulls a blue circle. | `RT<BC` (5/5) | A red triangle pulls a blue circle. | ✓ |
| 5 | A | A green square follows a yellow circle. | `GSfYC` (5/5) | A green square follows a yellow circle. | ✓ |
| 6 | B | A yellow square pushes a green triangle. | `YSpGT` (5/5) | A yellow square pushes a green triangle. | ✓ |
| 7 | A | A green circle pushes a blue circle. | `GCpBC` (5/5) | A green circle pushes a blue circle. | ✓ |
| 8 | B | A yellow triangle pushes a green triangle. | `YTpGT` (5/5) | A yellow triangle pushes a green triangle. | ✓ |

**Memories when practice ended:**

- A: «Game log & conventions (I am A).
Ep1 (me sender, limit 5): 'red triangle pulls green circle', sent 'RT<GC'. Failure: partner couldn't tell ('<' unclear then).
Ep2 (me receiver): 'RSfYC' = red square follows yellow circle. Success.
Ep3 (me sender): 'GCpBS' success.
Ep4 (me receiver): 'RT<BC' = red triangle pulls blue circle. Success.
Ep5 (me sender): 'GSfYC' success.
Ep6 (me receiver): 'YSpGT' success.
Ep7 (me sender): 'GCpBC' success.
Ep8 (me receiver): 'YTpGT' = yellow triangle pushes green triangle. Success.
Next ep9: I am sender (roles alternate).
ADOPTED CODE (5 bytes): [Colour][Shape][action][Colour][Shape], actor first. Colours: R=red, B=blue, G=green, Y=yellow. Shapes: C=circle, S=square, T=triangle, star=undecided (S taken; use '*'; watch partner's choice). Actions: p=pushes, f=follows, '<'=pulls (all confirmed). Use '<' for pulls as sender.
If a scene has a star and limit is 5, use '*'.
If limit is larger, use clearer words (e.g. 'red square pulls blue star').
Multi-event scenes: separate events with space or ',' if limit allows, in order.
Receiver rule: if ambiguous/garbled, say cannot tell.»
- B: «Game notes (B). Scene = one event: actor ACTION target. Limit so far 5 bytes.
CODE format: [colour][shape][action][colour][shape]; actor first, target last. 5 bytes.
Confirmed: ep1 partner 'RT<GC' = red triangle PULLS green circle. ep2 I sent 'RSfYC' (success). ep3 partner 'GCpBS' (success). ep4 I sent 'RT<BC' (success). ep5 partner 'GSfYC' (success). ep6 I sent 'YSpGT' (success). ep7 partner 'GCpBC' (success). ep8 I sent 'YTpGT' (success). Next ep9: I am receiver.
Colours: R=red B=blue G=green Y=yellow.
Shapes: T=triangle C=circle S=square (confirmed). Star unconfirmed: plan '*' (if partner uses another letter e.g. 'X'/'A', adopt it).
Actions: '<'=pulls, 'f'=follows, 'p'=pushes (all confirmed).
As receiver: decode confidently by this code; accept plausible variants if unambiguous. Say cannot tell only if truly ambiguous/garbled.
If limit grows or scenes get multiple events, keep same 5-char blocks, separate events with space or ';' in order.
Update table whenever a result reveals a new symbol.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A green triangle follows a green square. | `GTfGS` (5/5) | A green triangle follows a green square. | ✓ |
| 10 | B | A red star pulls a red circle. | `R*<RC` (5/5) | A red star pulls a red circle. | ✓ |
| 11 | A | A yellow triangle pulls a blue star. | `YT<B*` (5/5) | A yellow triangle pulls a blue star. | ✓ |
| 12 | B | A red star follows a yellow circle. | `R*fYC` (5/5) | A red star follows a yellow circle. | ✓ |
| 13 | A | A blue square pushes a blue triangle. | `BSpBT` (5/5) | A blue square pushes a blue triangle. | ✓ |
| 14 | B | A blue square follows a red triangle. | `BSfRT` (5/5) | A blue square follows a red triangle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A yellow star pushes a yellow square. | `Y*pYS` (5/5) | A yellow star pushes a yellow square. | ✓ |
| 16 | B | A yellow triangle follows a yellow star. | `YTfY*` (5/5) | A yellow triangle follows a yellow star. | ✓ |
| 17 | A | A blue square follows a yellow circle. | `BSfYC` (5/5) | A blue square follows a yellow circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A green triangle follows a green square. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Created first language state and teaching packet from gen1: the 5-byte code [Colour][Shape][action][Colour][Shape] with R/B/G/Y, C/S/T, p/f/<, star='*' (both players' plan), examples, and the rule to keep the code at larger limits and for multi-event scenes, matching B's expectations.»
- teaching packet: «Notes for the new player (you replace A; partner B knows this code).
Game: one scene = actor ACTION target. Message limit has been 5 bytes.
CODE, exactly 5 ASCII characters:
[Colour][Shape][action][Colour][Shape], actor first, target last.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle S=square T=triangle *=star (S is square, so star is '*'; B also plans '*').
Actions: p=pushes f=follows <=pulls.
Examples that worked with B:
RSfYC = red square follows yellow circle
GCpBS = green circle pushes blue square
RT<BC = red triangle pulls blue circle
YTpGT = yellow triangle pushes green triangle
GCpBC = green circle pushes blue circle
As sender: always use this code, capitals for colours and shapes, lowercase p/f, '<' for pulls. Use it even if the limit is larger (B expects it). If a scene ever has several events, write one 5-char block per event in order, separated by a space (or ';' if needed).
As receiver: decode by the table. If B uses a different letter for star (e.g. X), adopt it from then on. Accept small unambiguous variants (e.g. 'P'). Only say you cannot tell if the message is truly ambiguous or garbled.
Roles alternate each episode. Keep a short log of results and update the table if a new symbol appears.»
- language state: «Gen1 (A,B), limit 5 bytes, 8 practice eps, 7/8 success. Only failure: ep1 'RT<GC' before '<' was agreed; '<' confirmed from ep4 on. CODE (5 ASCII bytes): [Colour][Shape][action][Colour][Shape], actor first, target last. Colours: R=red B=blue G=green Y=yellow. Shapes: C=circle S=square T=triangle; star never seen, both A and B planned '*' (B will adopt a partner's other letter if needed). Actions: p=pushes f=follows <=pulls. Same colour/shape for both objects works (GCpBC, YTpGT). Plans for later: if limit is larger, B expects the same 5-char code, with multiple events as blocks separated by space or ';' in order. A considered plain English for larger limits (not adopted by B). B's notes: decode confidently and accept plausible unambiguous variants. Roles alternated; B's memory says B is receiver at ep9. Open: star symbol untested.»
- improver text carried with it: «Development instructions (v2).
Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions actually used and where they were inconsistent or failed. Pay special attention to: (1) whether the star symbol '*' was used and understood (it was untested in gen1); (2) any change in message limits or scene types (multiple events, new attributes) and how the players coded them; (3) any symbol the remaining player (who keeps memory) adopted or expects, since the new player must match that player. Update the language state to record established conventions accurately and concisely, including open questions. Write the teaching packet so a new player, from the packet alone, can send and decode messages exactly as the remaining player expects, for the newest scene kinds and earlier ones; include the full symbol table, several verified examples, the sender format, and receiver advice (decode confidently; say cannot tell only when truly ambiguous). Prefer stability: do not change working symbols. Keep every output within its byte limit (packet 1500, state 2000, summary 400, instructions 2500), using plain ASCII where possible.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow square pushes a yellow circle. | `YS>YC` (5/5) | A yellow square pushes a yellow circle. | ✓ |
| 2 | B | A green triangle pushes a blue square. | `GTpBS` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | A | A blue circle follows a green star. | `BCFGS` (5/5) | A blue circle follows a green square. | attribute |
| 4 | B | A red triangle follows a red square. | `RTfRS` (5/5) | (no scene: the receiver said it cannot tell) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow square pushes a yellow circle. | `YSpYC` (5/5) | A yellow square pushes a yellow circle. | ✓ |
| 2 | B | A green triangle pushes a blue square. | `GTpBS` (5/5) | A green triangle pushes a blue square. | ✓ |
| 3 | A | A blue circle follows a green star. | `BCfG*` (5/5) | A blue circle follows a green star. | ✓ |
| 4 | B | A red triangle follows a red square. | `RTfRS` (5/5) | A red triangle follows a red square. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 1, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1237}}


**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm C)

- A: `A@g1` (newcomer); starting memory: «Notes for the new player (you replace A; partner B knows this code).
Game: one scene = actor ACTION target. Message limit has been 5 bytes.
CODE, exactly 5 ASCII characters:
[Colour][Shape][action][Colour][Shape], actor first, target last.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle S=square T=triangle *=star (S is square, so star is '*'; B also plans '*').
Actions: p=pushes f=follows <=pulls.
Examples that worked with B:
RSfYC = red square follows yellow circle
GCpBS = green circle pushes blue square
RT<BC = red triangle pulls blue circle
YTpGT = yellow triangle pushes green tria»
- B: `B@g0` (survivor); starting memory: «Game notes (B). Scene = one event: actor ACTION target. Limit so far 5 bytes.
CODE format: [colour][shape][action][colour][shape]; actor first, target last. 5 bytes.
Confirmed: ep1 partner 'RT<GC' = red triangle PULLS green circle. ep2 I sent 'RSfYC' (success). ep3 partner 'GCpBS' (success). ep4 I sent 'RT<BC' (success). ep5 partner 'GSfYC' (success). ep6 I sent 'YSpGT' (success). ep7 partner 'GCpBC' (success). ep8 I sent 'YTpGT' (success). Next ep9: I am receiver.
Colours: R=red B=blue G=green Y=yellow.
Shapes: T=triangle C=circle S=square (confirmed). Star unconfirmed: plan '*' (if partner u»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a red triangle pulls a red star. Then a blue circle pushes the red star. | `RT<R* BCp` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a green circle follows a red star. Then a red triangle pushes the green circle. | `GCfR*;RTp` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | A blue square follows a green triangle. | `BSfGT` (5/5) | A blue square follows a green triangle. | ✓ |
| 4 | B | First, a green star follows a yellow triangle. Then the yellow triangle pulls a blue star. | `G*fYT<B*` (8/9) | First, a green star follows a yellow triangle. Then the yellow triangle pulls a blue star. | ✓ |
| 5 | A | First, a yellow triangle pushes a blue circle. Then the yellow triangle pushes a blue star. | `YTpBC1pB*` (9/9) | First, a yellow triangle pushes a blue circle. Then the yellow triangle pushes a blue star. | ✓ |
| 6 | B | First, a red triangle follows a green circle. Then the green circle pushes a blue star. | `RTfGCpB*` (8/9) | First, a red triangle follows a green circle. Then the green circle pushes a blue star. | ✓ |
| 7 | A | First, a yellow triangle pushes a blue circle. Then a blue star pushes the yellow triangle. | `YTpBCB*p1` (9/9) | First, a yellow triangle pushes a blue circle. Then a blue star pushes the yellow triangle. | ✓ |
| 8 | B | First, a yellow triangle follows a blue circle. Then a green square pulls a green circle. | `YTfBCGS<C` (9/9) | First, a yellow triangle follows a blue circle. Then a green square pulls the blue circle. | attribute |
| 9 | A | First, a green star pushes a yellow triangle. Then the yellow triangle pulls a blue star. | `G*pYT<B*` (8/9) | First, a green star pushes a yellow triangle. Then the yellow triangle pulls a blue star. | ✓ |
| 10 | B | A yellow square pulls a blue triangle. | `YS<BT` (5/5) | A yellow square pulls a blue triangle. | ✓ |
| 11 | A | First, a yellow triangle follows a blue circle. Then the blue circle pulls a green circle. | `YTfBC<GC` (8/9) | First, a yellow triangle follows a blue circle. Then the blue circle pulls a green circle. | ✓ |
| 12 | B | First, a green circle pushes a blue star. Then a red triangle follows the green circle. | `GCpB*RTf1` (9/9) | First, a green circle pushes a blue star. Then a red triangle follows the green circle. | ✓ |

**Memories when practice ended:**

- A: «Notes (I am A; partner B knows this code).
Game: scene = 1 or 2 events, actor ACTION target. Limits seen: 5, 9 bytes.
BLOCK CODE: [Colour][Shape][action][Colour][Shape], actor first, target last.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle S=square T=triangle *=star.
Actions: p=pushes f=follows <=pulls.
Examples worked: RSfYC, GCpBS, RT<BC, YTpGT, GCpBC, BSfGT, YS<BT.
TWO EVENTS:
- CHAIN (ep4,6,9,11 ok): if e1 target = e2 actor, 8 chars XYaZWbUV: e1 = XY a ZW, e2 = ZW b UV. Ex: RTfGCpB* ; G*pYT<B* ; YTfBC<GC.
- REFERENCE DIGITS (ep5,7,12 ok): in 2nd block, digit 1 = e1 actor, 2 = e1 target, replaces colour+shape. Ex: YTpBC1pB* (e2 actor = e1 actor); YTpBCB*p1 (e2 target = e1 actor); GCpB*RTf1 (ep12); RCpBSGT<2.
- No shared object: two 5-char blocks, 10 chars; add space if limit allows. If limit 9 and no shared object, can't fit plainly; best effort only.
As sender: capitals for colours/shapes, lowercase p/f, '<' pulls. Shared object = digit/chain; prefer chain when e1 target = e2 actor.
As receiver: decode by table; accept unambiguous variants; adopt B's new conventions if decodable. Cannot tell only if truly ambiguous/garbled.
Roles alternate. Log: ep3 send ok, ep4 recv ok, ep5 send ok, ep6 recv ok, ep7 send ok, ep8 recv, ep9 send ok, ep10 recv ok, ep11 send ok, ep12 recv ok (GCpB*RTf1). Next ep13: I am sender.»
- B: «Game notes (B). Scene = one or two events (in order): actor ACTION target. Single-event limit 5 bytes; two-event limit 9 bytes.
CODE: [colour][shape][action][colour][shape]; actor first, target last. 5 bytes per event.
Colours: R=red B=blue G=green Y=yellow. Shapes: T=triangle C=circle S=square *=star. Actions: '<'=pulls, 'f'=follows, 'p'=pushes. Accept 'P' or '>' variants if unambiguous.
History: old partner ep1-8 all success. New partner: ep3-12 all success. ep9 partner chain 'G*pYT<B*' ok. ep10 I sent 'YS<BT' ok. ep11 partner chain 'YTfBC<GC' ok. ep12 I sent 'GCpB*RTf1' ok.
TWO-EVENT COMPRESSION (confirmed):
- Chain (event2 actor = event1 target): C1S1 a1 C2S2 a2 C3S3 (8).
- Back-ref digits: '1' = event1 actor, '2' = event1 target.
- Same actor twice: XXaYY 1 a ZZ (9), e.g. 'YTpBC1pB*'.
- Target acts on event1 actor: XXaYY a 1 (7).
- New actor acts on event1 actor: XXaYY ZZ a 1 (9), e.g. 'GCpB*RTf1'.
- New actor acts on event1 target: XXaYY ZZ a 2 (8).
- Other combos: digits in actor/target slots likewise.
- Unrelated objects: 10 bytes needed; if limit 9, impossible losslessly; best effort.
As receiver: parse left to right; tokens are colour+shape pairs, action chars, or digits; after event1 (5 chars), event2 = actor (pair or digit, or implicit event1 target if starts with action) + action + target (pair or digit).
Roles alternate: ep13 I am likely receiver.
As receiver: decode confidently; say cannot tell only if truly ambiguous/garbled/over limit.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red star pushes a yellow triangle. | `R*pYT` (5/5) | A red star pushes a yellow triangle. | ✓ |
| 14 | B | A yellow circle pulls a blue star. | `YC<B*` (5/5) | A yellow circle pulls a blue star. | ✓ |
| 15 | A | A blue star pulls a red triangle. | `B*<RT` (5/5) | A blue star pulls a red triangle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a green square pulls a green triangle. Then a red triangle follows a blue square. | `GS<TRTfBS` (9/9) | First, a green square pulls a green triangle. Then a red triangle follows a blue square. | ✓ |
| 17 | A | First, a red triangle follows a blue circle. Then a blue square follows a yellow triangle. | `RTfBCBSYT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 18 | B | First, a green triangle pulls a red circle. Then the red circle follows a red triangle. | `GT<RCfRT` (8/9) | First, a green triangle pulls a red circle. Then the red circle follows a red triangle. | ✓ |
| 19 | A | First, a yellow star pushes a yellow circle. Then a red star pushes a yellow square. | `Y*pCR*pYS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 20 | B | First, a yellow star pushes a yellow triangle. Then a red star follows a green circle. | `Y*pTR*fGC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 21 | A | First, a green square pushes a yellow star. Then a green triangle pushes a red circle. | `GSpY*GTRC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A yellow star pushes a yellow square. | `Y*pYS` (5/5) | A yellow star pushes a yellow square. | ✓ |
| 23 | A | A yellow triangle follows a yellow star. | `YTfY*` (5/5) | A yellow triangle follows a yellow star. | ✓ |
| 24 | B | A blue square follows a yellow circle. | `BSfYC` (5/5) | A blue square follows a yellow circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a green square pulls a green triangle. Then a red triangle follows a blue square. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Added full two-event rules (chain, digits 1/2, explicit pair=new object) with verified examples, since new player replaces B and must decode A. Banned separators (ep1/ep2 failures). Added tentative 9-byte case-trick for unrelated-object scenes (ep8 failure). Shortened packet to fit limit.»
- teaching packet: «Notes for new player (you replace B; partner A knows this code). A sends first.
Scene = 1 event, or 2 events in order. Limits: 1 event 5 bytes, 2 events 9.
OBJECT = Colour+Shape. R=red B=blue G=green Y=yellow; C=circle S=square T=triangle *=star.
ACTIONS p=pushes f=follows <=pulls.
EVENT = Actor action Target, 5 chars: RSfYC = red square follows yellow circle.
TWO EVENTS: e1 (5 chars) then e2, NO space or ';'. In e2: digit 1 = e1 actor, 2 = e1 target (same object). An explicit pair = a new object. If e2 starts with an action, its actor is the e1 target (chain).
Verified with A:
G*pYT<B* = G* pushes YT; then YT pulls B*.
YTfBC<GC = YT follows BC; then BC pulls GC.
YTpBC1pB* = YT pushes BC; then YT pushes B*.
YTpBCB*p1 = YT pushes BC; then B* pushes YT.
GCpB*RTf1 = GC pushes B*; then RT follows GC.
Also valid: RT<R*BCp2 (then BC pushes R*); YTfBCp1 (then BC pushes YT).
Sender: chain if e2 actor = e1 target, else digits. Never add separators at limit 9.
No shared object (needs 10): if limit>=10 use two blocks with a space. At limit 9: e2 = actor pair + target pair, no action; all caps = pushes, e2 actor colour lowercase = follows, e2 target colour lowercase = pulls. Ex YTfBCGSgC = YT follows BC; then GS pulls GC. (A may not know this.)
Receiver: parse left to right, answer confidently. Say cannot tell only if it does not parse to one scene.
Roles alternate.»
- language state: «Gen2 (A stays; B leaves). Limits: 1 event 5B, 2 events 9B. 12 eps: 9/12 ok. Fails: ep1 'RT<R* BCp' and ep2 'GCfR*;RTp' (pre-practice; separators wasted bytes, no digit for shared object). Ep8 'YTfBCGS<C' (unrelated objects, 10B needed) was misread as the BC. CODE: object=Colour+Shape; R B G Y; C S T *=star (confirmed ok). Actions p=pushes f=follows <=pulls. Event=Actor a Target (5). TWO EVENTS, no separator: digit 1=e1 actor, 2=e1 target; explicit pair in e2=new object; e2 starting with action = chain, actor is e1 target. Verified: G*fYT<B*, RTfGCpB*, YTfBC<GC, G*pYT<B* (chain); YTpBC1pB*, YTpBCB*p1, GCpB*RTf1 (digits). Documented by B, not tested: XXaYYa1 (7), XXaYYZZa2 (8). A's memory: unrelated at 9 = best effort, no convention; A is sender at ep13. NEW (gen2 dev, untested, A unaware): unrelated at limit 9: e2 as 4 chars actor pair+target pair, no action char; all caps=pushes, e2 actor colour lowercase=follows, e2 target colour lowercase=pulls. Open: whether A will learn/accept it; identical-looking distinct objects handled by explicit pair=new object.»
- improver text carried with it: «Development instructions (v3).
Study this generation's records: successes, failures and why, and what players wrote. Identify conventions actually used and where they failed. Pay special attention to: (1) two-event scenes at limit 9: chain (e2 starts with action = e2 actor is e1 target), digits 1/2 (=e1 actor/target), explicit pair = new object; check whether all variants (XXaYYa1, XXaYYZZa2, XXaYY1a2) were used and understood; (2) unrelated-object two-event scenes at limit 9 (need 10 chars): a tentative case trick was taught (e2 = 4 chars, no action char; all caps=pushes, e2 actor colour lowercase=follows, e2 target colour lowercase=pulls). Record whether the remaining player understood or adopted it; if not, decide whether to keep, drop, or replace it with whatever the remaining player does; (3) pre-practice episodes (no feedback): separators like space or ';' at limit 9 caused failures; check they no longer occur; (4) any symbol the remaining player (who keeps memory) adopted or expects, since the new player must match that player; note who sends first next generation. Update the language state accurately and concisely, including open questions. Write the teaching packet so a new player, from the packet alone, can send and decode exactly as the remaining player expects, for all scene kinds: full symbol table, parse rules, several verified examples, sender format, receiver advice (decode confidently; say cannot tell only when truly ambiguous). Prefer stability: do not change working symbols. Keep every output within byte limits (packet 1500, state 2000, summary 400, instructions 2500), plain ASCII where possible; aim for the packet at most 1400 bytes to leave margin (count newlines).»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a blue star follows a yellow circle. Then a green triangle pushes the yellow circle. | `B*fYC GTp` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | A | First, a red square follows a yellow triangle. Then the yellow triangle follows a green square. | `RSfYTfGS` (8/9) | First, a red square follows a yellow triangle. Then the yellow triangle follows a green square. | ✓ |
| 3 | B | First, a blue triangle follows a green circle. Then a yellow triangle follows the green circle. | `BTfGC;YTf` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | A | First, a yellow triangle follows a yellow circle. Then a blue star follows the yellow triangle. | `YTfYCB*f1` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 5 | B | A blue star follows a blue square. | `B*fBS` (5/5) | A blue star follows a blue square. | ✓ |
| 6 | A | A red square pushes a yellow circle. | `RSpYC` (5/5) | A red square pushes a yellow circle. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a blue star follows a yellow circle. Then a green triangle pushes the yellow circle. | `B*fYCGTp2` (9/9) | First, a blue star follows a yellow circle. Then a green triangle pushes the yellow circle. | ✓ |
| 2 | A | First, a red square follows a yellow triangle. Then the yellow triangle follows a green square. | `RSfYTfGS` (8/9) | First, a red square follows a yellow triangle. Then the yellow triangle follows a green square. | ✓ |
| 3 | B | First, a blue triangle follows a green circle. Then a yellow triangle follows the green circle. | `BTfGCYTf2` (9/9) | First, a blue triangle follows a green circle. Then a yellow triangle follows the green circle. | ✓ |
| 4 | A | First, a yellow triangle follows a yellow circle. Then a blue star follows the yellow triangle. | `YTfYCB*f1` (9/9) | First, a yellow triangle follows a yellow circle. Then a blue star follows the yellow triangle. | ✓ |
| 5 | B | A blue star follows a blue square. | `B*fBS` (5/5) | A blue star follows a blue square. | ✓ |
| 6 | A | A red square pushes a yellow circle. | `RSpYC` (5/5) | A red square pushes a yellow circle. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 3, "retention_exact": 2, "n": 6, "mean_bytes_success": 6.0, "packet_bytes": 1237}, "candidate": {"exact": 6, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.5, "packet_bytes": 1376}}


**Generation 1 totals:** cold_start: 0/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 2/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm C)

- A: `A@g1` (survivor); starting memory: «Notes (I am A; partner B knows this code).
Game: scene = 1 or 2 events, actor ACTION target. Limits seen: 5, 9 bytes.
BLOCK CODE: [Colour][Shape][action][Colour][Shape], actor first, target last.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle S=square T=triangle *=star.
Actions: p=pushes f=follows <=pulls.
Examples worked: RSfYC, GCpBS, RT<BC, YTpGT, GCpBC, BSfGT, YS<BT.
TWO EVENTS:
- CHAIN (ep4,6,9,11 ok): if e1 target = e2 actor, 8 chars XYaZWbUV: e1 = XY a ZW, e2 = ZW b UV. Ex: RTfGCpB* ; G*pYT<B* ; YTfBC<GC.
- REFERENCE DIGITS (ep5,7,12 ok): in 2nd block, digit 1 = e1 actor, 2 = »
- B: `B@g2` (newcomer); starting memory: «Notes for new player (you replace B; partner A knows this code). A sends first.
Scene = 1 event, or 2 events in order. Limits: 1 event 5 bytes, 2 events 9.
OBJECT = Colour+Shape. R=red B=blue G=green Y=yellow; C=circle S=square T=triangle *=star.
ACTIONS p=pushes f=follows <=pulls.
EVENT = Actor action Target, 5 chars: RSfYC = red square follows yellow circle.
TWO EVENTS: e1 (5 chars) then e2, NO space or ';'. In e2: digit 1 = e1 actor, 2 = e1 target (same object). An explicit pair = a new object. If e2 starts with an action, its actor is the e1 target (chain).
Verified with A:
G*pYT<B* = G* p»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue square pushes a green star twice. Then a yellow star follows the blue square and, at the same time, the blue square follows a blue circle. | `BSppG*Y*f1+fBC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a green star pushes a blue star. Then a green square pushes the blue star for a long time. | `G*pB*GSp2 long` (14/14) | First, a green star pushes a blue star. Then a green square pushes the blue star for a long time. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square twice. | `YTfBT1pR*2ffBS` (14/14) | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square twice. | ✓ |
| 4 | B | A green triangle follows a red circle for a long time and, at the same time, a yellow circle pushes the green triangle. | `GTfRClong+YCp1` (14/14) | A green triangle follows a red circle for a long time and, at the same time, a yellow circle pushes the green triangle. | ✓ |
| 5 | A | First, a green circle pulls a blue square twice. Then a blue circle pulls the green circle. | `GC<<BSBC<1` (10/14) | First, a green circle pulls a blue square twice. Then a blue circle pulls the green circle. | ✓ |
| 6 | B | First, a green square pulls a yellow square. Then the yellow square pushes a red triangle. | `GS<YSpRT` (8/9) | First, a green square pulls a yellow square. Then the yellow square pushes a red triangle. | ✓ |
| 7 | A | A yellow triangle pushes a red square twice and, at the same time, a yellow star pulls a blue square. | `YTppRS+Y*<BS` (12/14) | A yellow star pulls a blue square and, at the same time, a yellow triangle pushes a red square twice. | ✓ |
| 8 | B | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square. | `YTfBT1pR*2fBS` (13/14) | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square. | ✓ |
| 9 | A | A yellow circle pushes a green triangle for a long time and, at the same time, the green triangle follows a red circle. | `YCpGTlong+2fRC` (14/14) | A green triangle follows a red circle and, at the same time, a yellow circle pushes the green triangle for a long time. | ✓ |
| 10 | B | A green star pushes a green square. | `G*pGS` (5/5) | A green star pushes a green square. | ✓ |
| 11 | A | First, a yellow triangle pushes a red square twice. Then a yellow star pulls a blue square. | `YTppRSY*<BS` (11/14) | First, a yellow triangle pushes a red square twice. Then a yellow star pulls a blue square. | ✓ |
| 12 | B | First, a blue circle pulls a green circle. Then the green circle pulls a blue square twice. | `BC<GC<<BS` (9/14) | First, a blue circle pulls a green circle. Then the green circle pulls a blue square twice. | ✓ |

**Memories when practice ended:**

- A: «Notes (I am A). New partner B since reset; scenes 1-3 events, manner once/twice/long, two may be simultaneous. Roles alternate.
BLOCK CODE: [Colour][Shape][action][Colour][Shape], actor first, target last.
Colours: R=red B=blue G=green Y=yellow. Shapes: C=circle S=square T=triangle *=star.
Actions: p=pushes f=follows <=pulls.
MANNER: single action char = once; doubled = twice (ff, pp, <<). Long: word 'long' after the block (GTfRClong). ~ after action (f~) as fallback if bytes tight (untested).
SIMULTANEOUS: '+' between two blocks = at same time (ep7: YTppRS+Y*<BS; ep9: YCpGTlong+2fRC worked). Default concatenation = sequential order.
REFERENCE DIGITS: 1 = e1 actor, 2 = e1 target, 3 = e2 new object; replaces colour+shape. Ex: YTpBC1pB*; 2fRC = e1 target follows RC. B uses this too (ep8 B sent YTfBT1pR*2fBS = YT f BT, YT p R*, BT f BS).
CHAIN: if prev target = next actor, write XYaZWbUV (B used: GS<YSpRT; ep12 BC<GC<<BS = BC pulls GC, then GC pulls BS twice).
No shared object: plain 5-char blocks concatenated (ep11 YTppRSY*<BS ok).
As receiver: decode by table; accept unambiguous variants; adopt B's conventions. Cannot tell only if truly ambiguous/garbled.
Log: ep3-ep12 all success (ep7 +, ep8 digits, ep9 long+sim+digit 14/14, ep10 recv single, ep11 send 2 seq, ep12 recv chain+twice 9/14). Next ep13: I am sender. Limits vary 5-14 bytes; exact fit common, count bytes carefully; save with chain/digits.»
- B: «Notes (I am B; partner A knows code). Roles alternate.
Scene = 1-3 events in order. Limits seen: 1 ev 5 bytes, 2 ev 9-14, 3 ev 14.
OBJECT = Colour+Shape. R=red B=blue G=green Y=yellow; C=circle S=square T=triangle *=star.
ACTIONS p=pushes f=follows <=pulls.
EVENT = Actor action Target: RSfYC = red square follows yellow circle. Once = single action char.
TWICE = doubled action char: GC<<BS = GC pulls BS twice.
LONG TIME = literal 'long' appended after event (ep9: YCpGTlong = YC pushes GT long). Shorter alt idea: tripled char ppp (unverified).
SIMULTANEOUS: '+' between events = at same time (ep7: YTppRS+Y*<BS). No separator = sequential. Order within simultaneous pair seems not to matter.
MULTI EVENTS: concatenated. In later events: digit 1 = e1 actor, 2 = e1 target. Explicit pair = new object. If event starts with action, actor = previous target (chain).
Verified:
G*pYT<B* = G* pushes YT; YT pulls B*.
YTpBC1pB* = YT pushes BC; YT pushes B*.
YTpBCB*p1 = YT pushes BC; B* pushes YT.
GC<<BSBC<1 = GC pulls BS twice; BC pulls GC.
YTfBT1pR*2fBS = YT follows BT; YT pushes R*; BT follows BS.
YCpGTlong+2fRC = YC pushes GT long; same time GT follows RC.
YTppRSY*<BS = YT pushes RS twice; then Y* pulls BS (ep11).
Sender: minimize bytes, check limit; chain/digits to reuse objects; '+' for simultaneous; 'long' costs 4 bytes, plan for it.
Receiver: parse left to right, answer confidently; say cannot tell only if no unique parse.
Record: ep3,5,6,7,8,9,11 successes.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red square pushes a yellow triangle. | `RSpYT` (5/5) | A red square pushes a yellow triangle. | ✓ |
| 14 | B | First, a blue square pushes a red square. Then the blue square follows the red square. | `BSpRS1f2` (8/9) | First, a blue square pushes a red square. Then the blue square follows the red square. | ✓ |
| 15 | A | A yellow square pulls a green circle. | `YS<GC` (5/5) | A yellow square pulls a green circle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | A blue circle pushes a blue square for a long time and, at the same time, a red star pulls a red triangle twice. | `BCpppBS+R*<<RT` (14/14) | A blue circle pushes a blue square for a long time and, at the same time, a red star pulls a red triangle twice. | ✓ |
| 17 | A | First, a blue circle pulls a yellow triangle. Then the blue circle follows a blue triangle twice. | `BC<YT1ffBT` (10/14) | First, a blue circle pulls a yellow triangle. Then the blue circle follows a blue triangle twice. | ✓ |
| 18 | B | First, a yellow circle follows a yellow square twice. Then a yellow star pulls the yellow square. Then a blue square pulls a green star twice. | `YCffS*<2BS<<G*` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 19 | A | First, a blue square pulls a yellow triangle and, at the same time, a yellow square pulls the yellow triangle twice. Then a green star follows the yellow triangle. | `BS<+YS<<YTG*f2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 20 | B | First, a red triangle pulls a green triangle. Then the red triangle pulls a red circle twice. | `RT<GT1<<RC` (10/14) | First, a red triangle pulls a green triangle. Then the red triangle pulls a red circle twice. | ✓ |
| 21 | A | First, a blue square pulls a blue circle for a long time. Then a green square pushes the blue circle. | `BS<BClongGSp2` (13/14) | First, a blue square pulls a blue circle for a long time. Then a green square pushes the blue circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A yellow star pushes a yellow square. | `Y*pYS` (5/5) | A yellow star pushes a yellow square. | ✓ |
| 23 | A | A yellow triangle follows a yellow star. | `YTfY*` (5/5) | A yellow triangle follows a yellow star. | ✓ |
| 24 | B | A blue square follows a yellow circle. | `BSfYC` (5/5) | A blue square follows a yellow circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | A red star pulls a red triangle twice and, at the same time, a blue circle pushes a blue square for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 1/2; adaptation: 10/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
