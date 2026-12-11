# Transcript: 20261208-114603_C_en_s202_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm C)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A green star pushes a red circle. | `G*>Ro` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A yellow circle pulls a blue triangle. | `YC<BT` (5/5) | A yellow circle pulls a blue triangle. | ✓ |
| 3 | A | A green square pushes a blue square. | `GS>BS` (5/5) | A green square pushes a blue square. | ✓ |
| 4 | B | A yellow circle follows a blue square. | `YCFBS` (5/5) | A yellow circle follows a blue square. | ✓ |
| 5 | A | A yellow square pulls a blue triangle. | `YS<BT` (5/5) | A yellow square pulls a blue triangle. | ✓ |
| 6 | B | A yellow star pushes a red circle. | `Y*>RC` (5/5) | A yellow star pushes a red circle. | ✓ |
| 7 | A | A yellow circle follows a red square. | `YCFRS` (5/5) | A yellow circle follows a red square. | ✓ |
| 8 | B | A green square pushes a blue circle. | `GS>BC` (5/5) | A green square pushes a blue circle. | ✓ |

**Memories when practice ended:**

- A: «Game notes (I am A). Ep1: sent 'G*>Ro' (limit 5) -> FAIL, no shared code yet. Ep2: recv 'YC<BT' OK. Ep3: sent 'GS>BS' OK. Ep4: recv 'YCFBS' OK. Ep5: sent 'YS<BT' OK. Ep6: recv 'Y*>RC' OK. Ep7: sent 'YCFRS' OK. Ep8: recv 'GS>BC' green square pushes blue circle OK. CODE (shared, all confirmed): 5 bytes [actor colour][actor shape][action][target colour][target shape]. Colours uppercase: R red, B blue, G green, Y yellow. Shapes: C circle, T triangle, S square, * star. Actions: > pushes, < pulls, F follows. Roles alternate; odd eps I send, even I receive (next ep9: I send). As receiver: decode with this code; if unknown/ambiguous symbol, must say cannot tell. Multi-event scenes: join events with ',' in order if limit allows (unconfirmed; if limit bigger, may append plain English to teach).»
- B: «GAME NOTES (I am B). Roles alternate; A sends on odd eps, I send on even.
Ep1 (recv): A sent 'G*>Ro' (limit 5) = green star pushes red circle. I said cannot tell -> fail.
Ep2-8: all SUCCESS using code below (both directions). Ep8 I sent 'GS>BC' = green square pushes blue circle.
A uses F and C like me now.
CODE (5 bytes: actor colour, actor shape, action, target colour, target shape):
- Colours: R red, B blue, G green, Y yellow.
- Shapes: C circle (A once used o), T triangle, S square, * star.
- Actions: > pushes, < pulls, F follows (all confirmed). Accept ~ as follows too.
RECEIVER: accept o/C circle, * star, S/# square, T/^ triangle. Decode confidently when symbols fit uniquely.
SENDER: use 'YC<BT' style; star '*', square 'S', follows 'F'. Update when A shows new symbols. If longer limits/multi-event scenes appear, join events with ',' in order.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A yellow circle pushes a blue star. | `YC>B*` (5/5) | A yellow circle pushes a blue star. | ✓ |
| 10 | B | A red circle pushes a red star. | `RC>R*` (5/5) | A red circle pushes a red star. | ✓ |
| 11 | A | A green square pulls a yellow triangle. | `GS<YT` (5/5) | A green square pulls a yellow triangle. | ✓ |
| 12 | B | A red circle pushes a green square. | `RC>GS` (5/5) | A red circle pushes a green square. | ✓ |
| 13 | A | A yellow triangle pushes a blue star. | `YT>B*` (5/5) | A yellow triangle pushes a blue star. | ✓ |
| 14 | B | A red triangle pulls a red circle. | `RT<RC` (5/5) | A red triangle pulls a red circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A red circle pushes a red square. | `RC>RS` (5/5) | A red circle pushes a red square. | ✓ |
| 16 | B | A yellow circle pulls a red square. | `YC<RS` (5/5) | A yellow circle pulls a red square. | ✓ |
| 17 | A | A red circle pulls a green triangle. | `RC<GT` (5/5) | A red circle pulls a green triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A yellow circle pushes a blue star. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «First real state: recorded the shared 5-byte code (colour,shape,action,colour,shape; R/B/G/Y, C/T/S/*, >/</F) confirmed by 7 successes, role alternation, B's tolerated variants, and comma plan for multi-event scenes. Packet teaches the new player this code with examples so they match B from episode 1, avoiding the ep1-style failure.»
- teaching packet: «GAME NOTES (I am the new player, replacing A; partner B already knows this code). Each scene: one object does something to another. Message = 5 bytes in this order: [actor colour][actor shape][action][target colour][target shape]. Actor = the one doing the action (first in the sentence). Colours: R red, B blue, G green, Y yellow. Shapes: C circle, T triangle, S square, * star. Actions: > pushes, < pulls, F follows. Examples (all worked with B): 'YC<BT' = yellow circle pulls blue triangle. 'Y*>RC' = yellow star pushes red circle. 'YCFRS' = yellow circle follows red square. 'GS>BC' = green square pushes blue circle. SENDING: always use exactly these symbols (uppercase letters, '*' for star, 'F' for follows); never invent new ones (an early message using 'o' for circle failed). RECEIVING: decode by position with the table; B may occasionally use o=circle, #=square, ^=triangle, ~=follows - accept these. If a symbol is unknown or the scene is truly ambiguous, say you cannot tell. Roles alternate; B expects my seat to send on odd episodes and B on even. If a scene ever has several events or the limit is larger, write each event as above, in order, joined by ',' (e.g. 'YC<BT,GS>BC'). Record new conventions B shows here.»
- language state: «Conventions (gen 1, 7/8 success; only fail was ep1 before code existed). Message = exactly 5 ASCII bytes, order: [actor colour][actor shape][action][target colour][target shape]. Colours: R red, B blue, G green, Y yellow. Shapes: C circle, T triangle, S square, * star. Actions: > pushes, < pulls, F follows. Examples confirmed: YC<BT, GS>BS, YCFBS, YS<BT, Y*>RC, YCFRS, GS>BC. Roles alternate: A sent odd episodes, B even (B's memory expects the A seat to send odd eps). B also tolerates as receiver: o=circle, #=square, ^=triangle, ~=follows; but canonical symbols are C S T * > < F. Untested plan in both memories: if multi-event scenes or longer limits appear, write events in order joined by ','; extra bytes may carry plain English. Ambiguity risk: none in canonical code (colour letters R B G Y and shape letters C T S * are disjoint by position).»
- improver text carried with it: «Development instructions. Study this generation's records: which messages succeeded, which failed and why, and what the players wrote in memory. Identify conventions actually used and any inconsistencies or failures, especially in the first episodes of the new player (these show whether the packet worked). Keep the established 5-byte code (actor colour, actor shape, action, target colour, target shape; R/B/G/Y; C/T/S/*; > < F) unless records show B changed it; never change symbols the continuing partner relies on. Update the language state accurately and concisely, noting which conventions are confirmed vs untested (e.g. ',' joining for multi-event scenes, behaviour under different byte limits). If new scene types (more events, new attributes, different limits) appeared, record how they were handled and design a minimal extension compatible with the existing code. Write the teaching packet so a new player who has never played can, from the packet alone, send and understand messages exactly as the continuing partner does, for the newest scene types and earlier ones; include worked examples, role alternation, and receiver tolerance for variants the partner uses. Keep every output within its byte limit with margin.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pulls a blue circle. | `R*LBO` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A green square pulls a red star. | `GS<R*` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | A | A yellow circle follows a yellow square. | `YCFYS` (5/5) | A yellow circle follows a yellow square. | ✓ |
| 4 | B | A red square pulls a green star. | `RS<G*` (5/5) | (no scene: the receiver said it cannot tell) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pulls a blue circle. | `R*<BC` (5/5) | A red star pulls a blue circle. | ✓ |
| 2 | B | A green square pulls a red star. | `GS<R*` (5/5) | A green square pulls a red star. | ✓ |
| 3 | A | A yellow circle follows a yellow square. | `YCFYS` (5/5) | A yellow circle follows a yellow square. | ✓ |
| 4 | B | A red square pulls a green star. | `RS<G*` (5/5) | A red square pulls a green star. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 1, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1232}}


**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm C)

- A: `A@g1` (newcomer); starting memory: «GAME NOTES (I am the new player, replacing A; partner B already knows this code). Each scene: one object does something to another. Message = 5 bytes in this order: [actor colour][actor shape][action][target colour][target shape]. Actor = the one doing the action (first in the sentence). Colours: R red, B blue, G green, Y yellow. Shapes: C circle, T triangle, S square, * star. Actions: > pushes, < pulls, F follows. Examples (all worked with B): 'YC<BT' = yellow circle pulls blue triangle. 'Y*>RC' = yellow star pushes red circle. 'YCFRS' = yellow circle follows red square. 'GS>BC' = green squar»
- B: `B@g0` (survivor); starting memory: «GAME NOTES (I am B). Roles alternate; A sends on odd eps, I send on even.
Ep1 (recv): A sent 'G*>Ro' (limit 5) = green star pushes red circle. I said cannot tell -> fail.
Ep2-8: all SUCCESS using code below (both directions). Ep8 I sent 'GS>BC' = green square pushes blue circle.
A uses F and C like me now.
CODE (5 bytes: actor colour, actor shape, action, target colour, target shape):
- Colours: R red, B blue, G green, Y yellow.
- Shapes: C circle (A once used o), T triangle, S square, * star.
- Actions: > pushes, < pulls, F follows (all confirmed). Accept ~ as follows too.
RECEIVER: accept o/»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a yellow square pushes a yellow star. Then a red triangle pulls the yellow square. | `YS>Y*RT<1` (9/9) | First, a yellow square pushes a yellow star. Then a red triangle pulls the yellow square. | ✓ |
| 2 | B | First, a blue star follows a red star. Then a yellow triangle pushes a blue square. | `BFR*YT>BS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | A green triangle pulls a blue star. | `GT<B*` (5/5) | A green triangle pulls a blue star. | ✓ |
| 4 | B | First, a yellow star follows a yellow triangle. Then a blue star pushes the yellow star. | `Y*FYTB*>1` (9/9) | First, a yellow star follows a yellow triangle. Then a blue star pushes the yellow star. | ✓ |
| 5 | A | A green circle pushes a green square. | `GC>GS` (5/5) | A green circle pushes a green square. | ✓ |
| 6 | B | First, a red square follows a yellow circle. Then the yellow circle pushes a blue star. | `RSFYC2>B*` (9/9) | First, a red square follows a yellow circle. Then the yellow circle pushes a blue star. | ✓ |
| 7 | A | First, a green circle pulls a yellow star. Then a red star pulls the green circle. | `GC<Y*R*<1` (9/9) | First, a green circle pulls a yellow star. Then a red star pulls the green circle. | ✓ |
| 8 | B | First, a red triangle follows a green circle. Then a red square pulls a yellow star. | `RTFGCS<Y*` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 9 | A | First, a green circle pushes a yellow star. Then a red star pulls the green circle. | `GC>Y*R*<1` (9/9) | First, a green circle pushes a yellow star. Then a red star pulls the green circle. | ✓ |
| 10 | B | First, a red triangle follows a green circle. Then a red square pulls the red triangle. | `RTFGCRS<1` (9/9) | First, a red triangle follows a green circle. Then a red square pulls the red triangle. | ✓ |
| 11 | A | First, a yellow circle follows a red square. Then the yellow circle pushes a blue star. | `YCFRS1>B*` (9/9) | First, a yellow circle follows a red square. Then the yellow circle pushes a blue star. | ✓ |
| 12 | B | First, a blue star pushes a yellow star. Then the yellow star follows a yellow triangle. | `B*>Y*2FYT` (9/9) | First, a blue star pushes a yellow star. Then the yellow star follows a yellow triangle. | ✓ |

**Memories when practice ended:**

- A: «GAME NOTES (I replaced A; partner B knows this code). Event = 5 bytes: [actor colour][actor shape][action][target colour][target shape]. Actor = doer (first in sentence). Colours: R red, B blue, G green, Y yellow. Shapes: C circle, T triangle, S square, * star. Actions: > pushes, < pulls, F follows. Examples (all worked): 'YC<BT' yellow circle pulls blue triangle. 'Y*>RC' yellow star pushes red circle. 'YCFRS' yellow circle follows red square. SENDING: use exactly these symbols (uppercase, '*' star, 'F' follows); never invent new ones (early 'o' failed). RECEIVING: decode by position; B may use o=circle, #=square, ^=triangle, ~=follows - accept. If unknown symbol or truly ambiguous, say cannot tell. Roles alternate: my seat sends on odd episodes, B on even. TWO EVENTS: events in order, no comma/space. BACK-REFERENCE (confirmed many times): object repeated from event 1 replaced by digit: '1' = event-1 actor, '2' = event-1 target; digit can be actor or target of event 2. Ex: 'Y*FYTB*>1' = yellow star follows yellow triangle, then blue star pushes yellow star. 'RSFYC2>B*' = red square follows yellow circle, then yellow circle pushes blue star. Ep10 (B sent, ok): 'RTFGCRS<1'. Ep11 (I sent, ok): 'YCFRS1>B*'. Ep12 (B sent, ok): 'B*>Y*2FYT' = blue star pushes yellow star, then yellow star follows yellow triangle. Use when limit 9 and an object repeats; if limit 8 and both repeat, e.g. 'Y*FYT2>1'. Record new conventions B shows here.»
- B: «GAME NOTES (I am B). Roles alternate; A sends on odd eps, I send on even.
NEW PARTNER log: Ep3 recv 'GT<B*' OK. Ep4 sent 'Y*FYTB*>1' OK. Ep5 recv 'GC>GS' OK. Ep6 sent 'RSFYC2>B*' OK. Ep7 recv 'GC<Y*R*<1' OK. Ep8 sent 'RTFGCS<Y*' FAIL: dropped a colour. Never drop info. Ep9 recv 'GC>Y*R*<1' OK. Ep10 sent 'RTFGCRS<1' OK (RS pulls RT). Ep11 recv 'YCFRS1>B*' OK. Ep12 sent 'B*>Y*2FYT' OK.
Partner style: event2 written actor+action+target, digit replaces repeated object, e.g. 'R*<1' = red star pulls event-1 actor; '1>B*' = event-1 actor pushes blue star.
CODE (5 bytes per event: actor colour, actor shape, action, target colour, target shape):
- Colours: R red, B blue, G green, Y yellow.
- Shapes: C circle, T triangle, S square, * star.
- Actions: > pushes, < pulls, F follows. Accept ~ as follows too.
RECEIVER: accept o/C circle, * star, S/# square, T/^ triangle. Decode confidently when symbols fit uniquely. If 4 colour-shape pairs but only one action symbol, missing action is likely follows.
SENDER: use 'YC<BT' style.
TWO EVENTS: join in order with ',' e.g. 'GT<B*,B*>RC' (11 bytes). If limit 10, drop comma. If limit 9, replace a repeated object in event 2 with digit: 1 = event-1 actor, 2 = event-1 target. If limit 8 and both repeat, 'GT<B*2>1'.
LIMIT 9 WITH 4 DISTINCT OBJECTS: if one event is follows, omit its F (adjacent pairs = follows), e.g. 'RTGCRS<Y*'. If no follows, no known fix; still send all colours/shapes.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow circle pulls a blue square. | `YC<BS` (5/5) | A yellow circle pulls a blue square. | ✓ |
| 14 | B | A yellow square follows a red triangle. | `YSFRT` (5/5) | A yellow square follows a red triangle. | ✓ |
| 15 | A | A green circle pulls a yellow square. | `GC<YS` (5/5) | A green circle pulls a yellow square. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a green square follows a green triangle. Then the green square follows a red triangle. | `GSFGT1FRT` (9/9) | First, a green square follows a green triangle. Then the green square follows a red triangle. | ✓ |
| 17 | A | First, a green square follows a yellow circle. Then a blue star pushes the green square. | `GSFYCB*>1` (9/9) | First, a green square follows a yellow circle. Then a blue star pushes the green square. | ✓ |
| 18 | B | First, a blue triangle pushes a red triangle. Then the red triangle pulls a yellow star. | `BT>RT2<Y*` (9/9) | First, a blue triangle pushes a red triangle. Then the red triangle pulls a yellow star. | ✓ |
| 19 | A | First, a red circle pushes a green triangle. Then the green triangle pushes a red star. | `RC>GT2>R*` (9/9) | First, a red circle pushes a green triangle. Then the green triangle pushes a red star. | ✓ |
| 20 | B | First, a red circle pulls a yellow triangle. Then a blue circle pushes the yellow triangle. | `RC<YTBC>2` (9/9) | First, a red circle pulls a yellow triangle. Then a blue circle pushes the yellow triangle. | ✓ |
| 21 | A | First, a yellow star pulls a blue star. Then a red circle follows a yellow square. | `Y*<B*RCFS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A red circle pushes a red square. | `RC>RS` (5/5) | A red circle pushes a red square. | ✓ |
| 23 | A | A yellow circle pulls a red square. | `YC<RS` (5/5) | A yellow circle pulls a red square. | ✓ |
| 24 | B | A red circle pulls a green triangle. | `RC<GT` (5/5) | A red circle pulls a green triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a green square follows a green triangle. Then the green square follows a red triangle. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Rewrote a shorter packet for the B seat (sends even episodes). Taught A's confirmed two-event format (no separator, digit back-references 1/2) with real examples. Banned dropping info, which caused both failures. Added an omit-F rule for 4 distinct objects at limit 9, marked untested. Kept receiver tolerance and all of A's symbols.»
- teaching packet: «GAME NOTES (I replace B; partner A knows this code). Roles alternate: A sends odd episodes, I send even.
EVENT = 5 bytes: [actor colour][actor shape][action][target colour][target shape]. The actor is the doer. Colours: R red, B blue, G green, Y yellow. Shapes: C circle, T triangle, S square, * star. Actions: > pushes, < pulls, F follows. Example: 'YC<BT' = yellow circle pulls blue triangle.
TWO EVENTS: write them in order with no comma (accept a comma if A uses one). If an event-1 object appears again in event 2, write a digit in its place: 1 = event-1 actor, 2 = event-1 target. Examples that worked:
'Y*FYTB*>1' = Y* follows YT, then B* pushes the Y*.
'RSFYC2>B*' = RS follows YC, then the YC pushes B*.
'B*>Y*2FYT' = B* pushes Y*, then the Y* follows YT.
'GC<Y*R*<1' = GC pulls Y*, then R* pulls the GC.
Both objects repeat (limit 8): 'Y*FYT2>1'.
NEVER drop a colour or shape: 'RTFGCS<Y*' and 'BFR*YT>BS' failed. If there are 4 different objects at limit 9 and one event is follows, omit that F: 'RTGCRS<Y*' = RT follows GC, then RS pulls Y*.
RECEIVING: decode by position; a digit is a back-reference. Accept o=circle, #=square, ^=triangle, ~=follows. If there are 4 colour-shape pairs and only one action symbol, the event with no symbol is follows. Otherwise, if unclear, say you cannot tell.»
- language state: «Gen 2 (10/12 ok). B is replaced at gen 3; A continues. Event = 5 ASCII bytes [actor colour][actor shape][action][target colour][target shape]. Colours R B G Y; shapes C T S *; actions > push, < pull, F follow. Roles: A sends odd episodes, the B seat sends even ones. CONFIRMED two-event format: events in order with no separator. A repeated object in event 2 is replaced by a digit, 1 = event-1 actor, 2 = event-1 target, in either the actor or target slot. Examples: YS>Y*RT<1, Y*FYTB*>1, RSFYC2>B*, GC<Y*R*<1, RTFGCRS<1, YCFRS1>B*, B*>Y*2FYT. Limit 8 with both objects repeated: Y*FYT2>1 (in A's memory, untested). Comma joining is in old notes but was never used; accept it. FAILURES: 4 distinct objects at limit 9 need 10 bytes. Ep2 BFR*YT>BS and ep8 RTFGCS<Y* dropped info, and A said cannot tell. Proposed fix, untested and unknown to A: if one event is follows, omit its F (the event with no action symbol is follows), e.g. RTGCRS<Y*. No fix yet for the no-follows case. Tolerated variants: o circle, # square, ^ triangle, ~ follows.»
- improver text carried with it: «Development instructions. Study this generation's records: which messages succeeded, which failed and why, and what players wrote in memory. Pay particular attention to the new player's first episodes, which show whether the packet worked. Keep the established code unchanged: 5 bytes per event (actor colour, actor shape, action, target colour, target shape); R/B/G/Y; C/T/S/*; > < F. For two events, write them in order with no separator, and replace a repeated event-1 object in event 2 with a digit (1 = event-1 actor, 2 = event-1 target). Never change symbols the continuing partner relies on. Check the case of 4 distinct objects at limit 9. It needs 10 bytes, and the omit-F trick (when one event is follows) is untested. Record whether A understood it, or what A sent instead in such scenes. Adopt whatever A actually does and teach receivers to decode it. If no workable fix emerges, keep the rule never to drop info. Update the language state concisely, marking conventions as confirmed or untested. Write the teaching packet for the seat being replaced, stating its correct sending parity. Include worked examples from real successful messages and receiver tolerance for the partner's variants. Keep every output well within its byte limit: aim for a packet of at most 1300 bytes and count bytes before replying.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a yellow circle follows a blue star. Then the yellow circle follows a red square. | `YCFB*,FRS` (9/9) | First, a yellow circle follows a blue star. Then the yellow circle follows a red square. | ✓ |
| 2 | A | First, a green star pulls a yellow star. Then a blue circle pulls a yellow circle. | `G*<Y*BCYC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | B | First, a yellow triangle pulls a yellow star. Then a green triangle follows a red triangle. | `YT<*GTFRT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | A | First, a yellow circle pushes a yellow square. Then the yellow circle pulls a blue circle. | `YC>YS1<BC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 5 | B | A red star follows a red triangle. | `R*FRT` (5/5) | A red star follows a red triangle. | ✓ |
| 6 | A | A red star pushes a green triangle. | `R*>GT` (5/5) | A red star pushes a green triangle. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a yellow circle follows a blue star. Then the yellow circle follows a red square. | `YCFB*1FRS` (9/9) | First, a yellow circle follows a blue star. Then the yellow circle follows a red square. | ✓ |
| 2 | A | First, a green star pulls a yellow star. Then a blue circle pulls a yellow circle. | `G*<Y*BCYC` (9/9) | First, a green star pulls a yellow star. Then a blue circle follows a yellow circle. | relation |
| 3 | B | First, a yellow triangle pulls a yellow star. Then a green triangle follows a red triangle. | `YT<Y*GTRT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | A | First, a yellow circle pushes a yellow square. Then the yellow circle pulls a blue circle. | `YC>YS1<BC` (9/9) | First, a yellow circle pushes a yellow square. Then the yellow circle pulls a blue circle. | ✓ |
| 5 | B | A red star follows a red triangle. | `R*FRT` (5/5) | A red star follows a red triangle. | ✓ |
| 6 | A | A red star pushes a green triangle. | `R*>GT` (5/5) | A red star pushes a green triangle. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 3, "retention_exact": 2, "n": 6, "mean_bytes_success": 6.333333333333333, "packet_bytes": 1232}, "candidate": {"exact": 4, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.0, "packet_bytes": 1305}}


**Generation 1 totals:** cold_start: 1/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm C)

- A: `A@g1` (survivor); starting memory: «GAME NOTES (I replaced A; partner B knows this code). Event = 5 bytes: [actor colour][actor shape][action][target colour][target shape]. Actor = doer (first in sentence). Colours: R red, B blue, G green, Y yellow. Shapes: C circle, T triangle, S square, * star. Actions: > pushes, < pulls, F follows. Examples (all worked): 'YC<BT' yellow circle pulls blue triangle. 'Y*>RC' yellow star pushes red circle. 'YCFRS' yellow circle follows red square. SENDING: use exactly these symbols (uppercase, '*' star, 'F' follows); never invent new ones (early 'o' failed). RECEIVING: decode by position; B may us»
- B: `B@g2` (newcomer); starting memory: «GAME NOTES (I replace B; partner A knows this code). Roles alternate: A sends odd episodes, I send even.
EVENT = 5 bytes: [actor colour][actor shape][action][target colour][target shape]. The actor is the doer. Colours: R red, B blue, G green, Y yellow. Shapes: C circle, T triangle, S square, * star. Actions: > pushes, < pulls, F follows. Example: 'YC<BT' = yellow circle pulls blue triangle.
TWO EVENTS: write them in order with no comma (accept a comma if A uses one). If an event-1 object appears again in event 2, write a digit in its place: 1 = event-1 actor, 2 = event-1 target. Examples that»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow triangle pushes a green circle twice and, at the same time, the yellow triangle follows a red square twice. | `YT>GCx2=1FRSx2` (14/14) | A yellow triangle follows a red square twice and, at the same time, the yellow triangle pushes a green circle twice. | ✓ |
| 2 | B | First, a green star follows a green square twice. Then a red star pulls a blue circle for a long time and, at the same time, a green triangle follows a yellow square. | `G*S2R*<BC+GTYS` (14/14) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a blue triangle follows a red square for a long time. Then a red circle pulls a yellow star. Then the blue triangle follows a yellow circle. | `BTFRSLRC<Y*1YC` (14/14) | First, a blue triangle follows a red square for a long time. Then a red circle pulls a yellow star. Then the blue triangle follows a yellow circle. | ✓ |
| 4 | B | First, a blue star pushes a red square and, at the same time, a yellow square pushes a green circle twice. Then the yellow square pulls a yellow circle. | `YS>GCx2=B*>RS` (13/14) | A blue star pushes a red square and, at the same time, a yellow square pushes a green circle twice. | wrong_event_count |
| 5 | A | A yellow circle follows a green square. | `YCFGS` (5/5) | A yellow circle follows a green square. | ✓ |
| 6 | B | First, a red circle pulls a yellow star. Then a blue triangle follows a red square for a long time. Then the blue triangle follows a yellow circle. | `RC<Y*BTRSLBTYC` (14/14) | First, a red circle pulls a yellow star. Then a blue triangle follows a red square for a long time. Then the blue triangle follows a yellow circle. | ✓ |
| 7 | A | First, a green square pushes a yellow circle for a long time and, at the same time, a red circle follows a blue circle twice. Then a green triangle follows a yellow square. | `GS>YClrcbcGTYS` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 8 | B | First, a blue star pushes a red square and, at the same time, a yellow square pushes a green circle for a long time. Then the yellow square pulls a yellow circle. | `ys>gcB*>RS1<YC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 9 | A | First, a green circle pushes a yellow triangle twice. Then a red circle pushes a yellow square. Then a yellow star pushes a green square. | `>GCYTWRCYSY*GS` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 10 | B | First, a green square pushes a yellow circle for a long time. Then a red circle follows a blue circle twice. Then a green triangle follows a yellow square. | `GS>YCLrcbcGTYS` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 11 | A | First, a green circle pushes a yellow triangle. Then a red circle pushes a yellow square twice. Then a yellow star pushes a green square. | `>GCYTRCYSWY*GS` (14/14) | First, a green circle pushes a yellow triangle. Then a red circle pushes a yellow square twice. Then a yellow star pushes a green square. | ✓ |
| 12 | B | First, a red square pushes a green circle. Then the red square pushes a green star. | `>RSGC1G*` (8/9) | First, a red square pushes a green circle. Then the red square pushes a green star. | ✓ |

**Memories when practice ended:**

- A: «GAME NOTES (partner B). Event = 5 bytes: [actor colour][actor shape][action][target colour][target shape]. Colours R B G Y. Shapes C circle, T triangle, S square, * star. Actions > pushes, < pulls, F follows. MANNER SUFFIX: none=once, L=long, W=twice (B also uses x2). SIMULTANEOUS: '=' between two events. BACK-REF: digit = earlier object: 1=e1 actor, 2=e1 target, 3=e2 actor, 4=e2 target. Order = order written. B CONVENTIONS: 4-char event (no action) = follows unless leading action prefix. LOWERCASE EVENT = twice when L used elsewhere (Ep10 'GS>YCLrcbcGTYS': I refused = FAIL; rc follows bc twice). PREFIX TRICK WORKS: leading single action symbol applies to all action-less events. Ep11 (I, OK, limit 14) '>GCYTRCYSWY*GS'. Ep12 (B, OK, limit 9) '>RSGC1G*' = RS pushes GC; then RS(1) pushes G* (back-ref + target = 3 chars). Ep3 (I, OK): 'BTFRSLRC<Y*1YC'. Ep5 (I, OK): 'YCFGS'. Ep6 (B, OK): 'RC<Y*BTRSLBTYC'. Ep7 (I, FAIL): invented lowercase codes. SENDING tight limits: if all events share action, use leading action prefix + 4-char events, back-refs digits to save bytes; else 4-char = follows; lowercase = twice; L long; W twice. RECEIVING: decode by position; accept o=circle, #=square, ^=triangle, ~=follows. Apply known B conventions confidently; refuse only if truly unparseable/ambiguous. Roles alternate: I send odd episodes, B even.»
- B: «GAME NOTES (partner A knows code). A sends odd episodes, I send even.
EVENT = 5 bytes: [actor colour][actor shape][action][target colour][target shape]. Colours R B G Y. Shapes C circle, T triangle, S square, * star. Actions > pushes, < pulls, F follows. 'YC<BT' = yellow circle pulls blue triangle.
Events in order, no separator. Repeated object -> digit: 1 = event-1 actor, 2 = event-1 target.
MANNER: suffix L = long. No suffix = once. Twice: 'W' suffix (1 byte) or 'x2'.
SIMULTANEOUS: '=' between two events = same time.
Shared action prefix: if all events have same action, put it once at start, events become 4 bytes. Ep11 OK: '>GCYTRCYSWY*GS' = all push. Ep12 OK: '>RSGC1G*' = RS>GC, then RS>G* (digit works in prefix mode).
Omit F when needed: missing action = follows (but not with prefix mode).
Ep6 OK: 'RC<Y*BTRSLBTYC'. Ep3 OK: 'BTFRSLRC<Y*1YC'.
NEVER drop a colour/shape. NEVER omit an event. Count bytes before sending.
LOWERCASE IS NOT A SHARED CODE: ep7/ep10 lowercase tricks failed. Use only known markers: L, W (twice), =, digits, missing F, action prefix.
RECEIVING: decode by position; leading action symbol = action for all events; digit = back-ref; L = long; W/x2 = twice; '=' = simultaneous. Accept o=circle, #=square, ^=triangle, ~=follows. Missing action = follows. If only one reading plausible, answer.
Score: ep1-3 ok?, ep4 fail, ep5 ok, ep6 ok, ep7 fail, ep10 fail, ep11 ok, ep12 ok.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A yellow square pushes a red circle. | `YS>RC` (5/5) | A yellow square pushes a red circle. | ✓ |
| 14 | B | First, a blue circle follows a blue square. Then the blue square follows a yellow square. | `FBCBS2YS` (8/9) | First, a blue circle follows a blue square. Then the blue square follows a yellow square. | ✓ |
| 15 | A | A blue triangle follows a red square. | `BTFRS` (5/5) | A blue triangle follows a red square. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | A yellow triangle pulls a red triangle for a long time and, at the same time, the red triangle pushes a blue triangle twice. | `YT<RTL=2>BTW` (12/14) | A red triangle pushes a blue triangle twice and, at the same time, a yellow triangle pulls the red triangle for a long time. | ✓ |
| 17 | A | First, a yellow triangle pushes a red star twice. Then the yellow triangle follows a green circle. Then the yellow triangle follows a red circle twice. | `YT>R*W1GC1RCW` (13/14) | First, a yellow triangle pushes a red star twice. Then the yellow triangle follows a green circle. Then the yellow triangle follows a red circle twice. | ✓ |
| 18 | B | A yellow triangle pulls a red star for a long time and, at the same time, a blue circle pushes a red square twice. | `YT<R*L=BC>RSW` (13/14) | A blue circle pushes a red square twice and, at the same time, a yellow triangle pulls a red star for a long time. | ✓ |
| 19 | A | First, a yellow square follows a yellow star twice. Then a blue circle follows the yellow square for a long time. | `YSFY*WBCFYSL` (12/14) | First, a yellow square follows a yellow star twice. Then a blue circle follows the yellow square for a long time. | ✓ |
| 20 | B | First, a green triangle follows a blue square. Then a red circle follows a blue triangle. Then a blue circle pushes the green triangle for a long time. | `GTBSRCBTBC>1L` (13/14) | First, a green triangle follows a blue square. Then a red circle follows a blue triangle. Then a blue circle pushes the green triangle for a long time. | ✓ |
| 21 | A | First, a blue circle pushes a yellow circle twice. Then a red triangle pushes the yellow circle. | `BC>YCWRT>YC` (11/14) | First, a blue circle pushes a yellow circle twice. Then a red triangle pushes the yellow circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A red circle pushes a red square. | `RC>RS` (5/5) | A red circle pushes a red square. | ✓ |
| 23 | A | A yellow circle pulls a red square. | `YC<RS` (5/5) | A yellow circle pulls a red square. | ✓ |
| 24 | B | A red circle pulls a green triangle. | `RC<GT` (5/5) | A red circle pulls a green triangle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | A red triangle pushes a blue triangle twice and, at the same time, a yellow triangle pulls the red triangle for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 1/2; adaptation: 5/10; audit_retention: 3/3; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
