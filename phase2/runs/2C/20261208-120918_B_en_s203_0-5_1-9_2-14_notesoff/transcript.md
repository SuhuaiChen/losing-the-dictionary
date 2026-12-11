# Transcript: 20261208-120918_B_en_s203_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm B)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A yellow star pushes a yellow circle. | `YS>YC` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | A yellow star pulls a red star. | `YS<RS` (5/5) | A yellow star pulls a red star. | ✓ |
| 3 | A | A blue square pulls a red circle. | `BQ<RC` (5/5) | A blue square pulls a red circle. | ✓ |
| 4 | B | A red square pushes a blue circle. | `RQ>BC` (5/5) | A red square pushes a blue circle. | ✓ |
| 5 | A | A blue star pulls a red star. | `BS<RS` (5/5) | A blue star pulls a red star. | ✓ |
| 6 | B | A yellow square pushes a yellow circle. | `YQ>YC` (5/5) | A yellow square pushes a yellow circle. | ✓ |
| 7 | A | A blue square pulls a green circle. | `BQ<GC` (5/5) | A blue square pulls a green circle. | ✓ |
| 8 | B | A red square pushes a blue star. | `RQ>BS` (5/5) | A red square pushes a blue star. | ✓ |

**Memories when practice ended:**

- A: «Game log & notes (I am A).
Ep1: I sent 'YS>YC' (limit 5) -> partner cannot tell (first msg must be English, no code yet).
Ep2: recv 'YS<RS' yellow star pulls red star. OK.
Ep3: sent 'BQ<RC'. OK.
Ep4: recv 'RQ>BC'. OK.
Ep5: sent 'BS<RS'. OK.
Ep6: recv 'YQ>YC'. OK.
Ep7: sent 'BQ<GC'. OK (G=green confirmed).
Ep8: recv 'RQ>BS' red square pushes blue star. OK.
Next (ep9): I am sender.
SHARED CODE: colours R B G Y; shapes C=circle, S=star, Q=square (confirmed), T=triangle (untested but natural). Actions: > pushes, < pulls (confirmed), follows = ~ (untested). Format: ActorColourShape Action TargetColourShape, e.g. 'YS>YC'. Actor always first.
When sending: if limit allows extra bytes, add English to teach untested symbols, e.g. 'RT~BC (red triangle follows blue circle)'. With 5-byte limit just use code; use ~ for follows, T for triangle.
As receiver: if message ambiguous or uses unknown symbol with multiple meanings, say cannot tell. If partner introduces a new symbol for follows (e.g. F, =, ^) that is the only unknown and clearly an action, consider it follows (only remaining action). T as only unknown shape letter = triangle.
Multi-event scenes: join events in order with comma, e.g. 'YS>YC,RQ<BT'. If tight limit, drop comma: 'YS>YCRQ<BT' (each event exactly 5 chars).»
- B: «Game log & code notes.
Ep1 (I=receiver, failed: said cannot tell). 'YS>YC' (limit 5) = yellow star pushes yellow circle.
Ep2 (sender, OK) 'YS<RS'. Ep3 (receiver, OK) 'BQ<RC'. Ep4 (sender, OK) 'RQ>BC'. Ep5 (receiver, OK) 'BS<RS'. Ep6 (sender, OK) 'YQ>YC'. Ep7 (receiver, OK) 'BQ<GC' = blue square pulls green circle. Ep8 (sender, OK) 'RQ>BS'.
Next: Ep9 I am receiver (roles alternate).
CODE (agreed, working): ColourShape Action ColourShape, actor first. Colours R,B,G,Y. Shapes C=circle, S=star, Q=square (confirmed), T=triangle (unconfirmed but only remaining).
Actions: '>' = pushes (confirmed), '<' = pulls (confirmed), follows = '~' (my plan, unconfirmed; partner may use something else e.g. '=' or 'F').
As sender: use 'XA>YB' style. For follows use '~'.
As receiver: decode confidently. If partner uses a new symbol for follows ('~','=','F','-' etc.) and it's the only unknown, interpret as follows (only one action remains). Likewise T=triangle. Only say cannot tell if truly garbled/ambiguous.
If multiple events appear, likely separated by space/comma/';' in order. If limit tight, drop separators (5 chars per event fixed length).»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A blue square follows a yellow triangle. | `BQFYT` (5/5) | A blue square follows a yellow triangle. | ✓ |
| 10 | B | A red star follows a blue square. | `RS~BQ` (5/5) | A red star follows a blue square. | ✓ |
| 11 | A | A green circle follows a yellow circle. | `GC~YC` (5/5) | A green circle follows a yellow circle. | ✓ |
| 12 | B | A red star follows a blue triangle. | `RS~BT` (5/5) | A red star follows a blue triangle. | ✓ |
| 13 | A | A red triangle pushes a blue triangle. | `RT>BT` (5/5) | A red triangle pushes a blue triangle. | ✓ |
| 14 | B | A yellow circle pushes a blue triangle. | `YC>BT` (5/5) | A yellow circle pushes a blue triangle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A green square follows a blue triangle. | `GQ~BT` (5/5) | A green square follows a blue triangle. | ✓ |
| 16 | B | A blue circle follows a red star. | `BC~RS` (5/5) | A blue circle follows a red star. | ✓ |
| 17 | A | A yellow square pushes a green square. | `YQ>GQ` (5/5) | A yellow square pushes a green square. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A blue square follows a yellow triangle. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «Created first language state and packet from gen1 records: recorded the confirmed 5-char code (colours RBGY, shapes C S Q, actions > <) and the jointly planned untested T=triangle and ~=follows, with examples, sender gloss option, and receiver rule that an unknown action symbol means follows, matching B's memory.»
- teaching packet: «Notes (from previous player). Partner B already knows this code; it worked 7/7 times.
CODE: exactly 5 chars: ActorColour ActorShape Action TargetColour TargetShape. Actor (the one doing the action) always first.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle S=star Q=square T=triangle.
Actions: > pushes, < pulls, ~ follows.
Examples (all succeeded): 'YS<RS'=yellow star pulls red star; 'BQ<RC'=blue square pulls red circle; 'RQ>BC'=red square pushes blue circle; 'BQ<GC'=blue square pulls green circle.
follows: 'RT~BC'=red triangle follows blue circle.
AS SENDER: always send the 5-char code. If the limit has spare bytes, you may add a short English gloss after a space, e.g. 'RT~BC red triangle follows blue circle' (helps since ~ and T were not yet used in play). With a 5-byte limit send only the code.
AS RECEIVER: decode letter by letter. B plans '~' for follows; if B uses another unknown symbol in the action slot (=, F, -, ^), it means follows (only action left). T = triangle. If B writes English, just read it. Only say cannot tell if the message is truly garbled.
Roles alternate each episode; you are probably sender first. Keep a short log of each episode in your memory.»
- language state: «Gen1 (A,B), 8 practice eps, limit 5 bytes each. Ep1 failed (B said cannot tell, no code yet); eps 2-8 all succeeded with the same code. CODE: 5 chars = ActorColour ActorShape Action TargetColour TargetShape, e.g. 'BQ<GC' = blue square pulls green circle. Colours R B G Y (all confirmed). Shapes C=circle, S=star, Q=square (confirmed); T=triangle (planned by both, untested). Actions '>'=pushes, '<'=pulls (confirmed); '~'=follows (planned by both A and B, untested). Both agreed: an unknown symbol in the action slot is follows; T in shape slot is triangle; decode confidently, only say cannot tell if garbled. Roles alternate; B was receiver at ep9 by B's notes, so new player likely sends first. Spare bytes may carry an English gloss, e.g. 'RT~BC red triangle follows blue circle'. Scenes are single events.»
- improver text carried with it: «Development instructions (initial version).
Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions the players actually used, and where they were inconsistent or failed. Update the language state so that it records the established conventions accurately and concisely. Write the teaching packet so that a new player who has never played can, from the packet alone, send and understand messages the way the current players do, for the kinds of scenes introduced most recently and for those from earlier generations. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A green square pulls a yellow circle. | `GS<YC` (5/5) | A green star pulls a yellow circle. | attribute |
| 2 | B | A blue triangle pushes a yellow star. | `BT>YS` (5/5) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | A | A blue triangle pushes a green star. | `BT>G*` (5/5) | A blue triangle pushes a green star. | ✓ |
| 4 | B | A green square pulls a red triangle. | `GQ<RT` (5/5) | (no scene: the receiver said it cannot tell) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A green square pulls a yellow circle. | `GQ<YC` (5/5) | A green square pulls a yellow circle. | ✓ |
| 2 | B | A blue triangle pushes a yellow star. | `BT>YS` (5/5) | A blue triangle pushes a yellow star. | ✓ |
| 3 | A | A blue triangle pushes a green star. | `BT>GS` (5/5) | A blue triangle pushes a green star. | ✓ |
| 4 | B | A green square pulls a red triangle. | `GQ<RT` (5/5) | A green square pulls a red triangle. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 1, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1198}}


**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm B)

- A: `A@g1` (newcomer); starting memory: «Notes (from previous player). Partner B already knows this code; it worked 7/7 times.
CODE: exactly 5 chars: ActorColour ActorShape Action TargetColour TargetShape. Actor (the one doing the action) always first.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle S=star Q=square T=triangle.
Actions: > pushes, < pulls, ~ follows.
Examples (all succeeded): 'YS<RS'=yellow star pulls red star; 'BQ<RC'=blue square pulls red circle; 'RQ>BC'=red square pushes blue circle; 'BQ<GC'=blue square pulls green circle.
follows: 'RT~BC'=red triangle follows blue circle.
AS SENDER: always send the 5-char »
- B: `B@g0` (survivor); starting memory: «Game log & code notes.
Ep1 (I=receiver, failed: said cannot tell). 'YS>YC' (limit 5) = yellow star pushes yellow circle.
Ep2 (sender, OK) 'YS<RS'. Ep3 (receiver, OK) 'BQ<RC'. Ep4 (sender, OK) 'RQ>BC'. Ep5 (receiver, OK) 'BS<RS'. Ep6 (sender, OK) 'YQ>YC'. Ep7 (receiver, OK) 'BQ<GC' = blue square pulls green circle. Ep8 (sender, OK) 'RQ>BS'.
Next: Ep9 I am receiver (roles alternate).
CODE (agreed, working): ColourShape Action ColourShape, actor first. Colours R,B,G,Y. Shapes C=circle, S=star, Q=square (confirmed), T=triangle (unconfirmed but only remaining).
Actions: '>' = pushes (confirmed), '<»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue star pulls a yellow star. Then a green circle pulls a red circle. | `BS<YSGCRC` (9/9) | First, a blue star pulls a yellow star. Then a green circle pulls a red circle. | ✓ |
| 2 | B | First, a yellow triangle pushes a yellow circle. Then the yellow circle pulls a yellow square. | `YT>YC<YQ` (8/9) | First, a yellow triangle pushes a yellow circle. Then the yellow circle pulls a yellow square. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | A blue star pushes a blue circle. | `BS>BC` (5/5) | A blue star pushes a blue circle. | ✓ |
| 4 | B | First, a red triangle follows a yellow star. Then a blue square follows the red triangle. | `RT~YSBQRT` (9/9) | First, a red triangle follows a yellow star. Then a blue square follows the red triangle. | ✓ |
| 5 | A | First, a green triangle follows a red star. Then a green star pulls the green triangle. | `GT~RSGS<T` (9/9) | First, a green triangle follows a red star. Then a green star pulls the green triangle. | ✓ |
| 6 | B | First, a blue square follows a green circle. Then a red square pushes the green circle. | `BQ~GCRQ>C` (9/9) | First, a blue square follows a green circle. Then a red square pushes the green circle. | ✓ |
| 7 | A | First, a blue star follows a blue circle. Then a green square follows a red circle. | `BS~BCGQRC` (9/9) | First, a blue star follows a blue circle. Then a green square follows a red circle. | ✓ |
| 8 | B | First, a green star pulls a green triangle. Then the green triangle follows a red star. | `GS<GTT~RS` (9/9) | First, a green star pulls a green triangle. Then the green triangle follows a red star. | ✓ |
| 9 | A | A red circle pulls a red triangle. | `RC<RT` (5/5) | A red circle pulls a red triangle. | ✓ |
| 10 | B | First, a blue square follows a green circle. Then the green circle pushes a red square. | `BQ~GCC>RQ` (9/9) | First, a blue square follows a green circle. Then the green circle pushes a red square. | ✓ |
| 11 | A | First, a blue star pushes a blue circle. Then a green square follows a red circle. | `BS>CGQ~RC` (9/9) | First, a blue star pushes a red circle. Then a green square follows the red circle. | attribute |
| 12 | B | First, a red triangle follows a yellow star. Then a blue square follows a blue circle. | `RT~YSBQBC` (9/9) | First, a red triangle follows a yellow star. Then a blue square follows a blue circle. | ✓ |

**Memories when practice ended:**

- A: «Notes. Partner B knows this code; worked 10/10 times.
CODE: exactly 5 chars: ActorColour ActorShape Action TargetColour TargetShape. Actor (doer) always first.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle S=star Q=square T=triangle.
Actions: > pushes, < pulls, ~ follows.
Examples (all succeeded): 'YS<RS'=yellow star pulls red star; 'BQ<RC'; 'RQ>BC'; 'BS>BC'; 'RT~BC'=red triangle follows blue circle.
TWO-EVENT scenes: event1 then event2 in order. Limit 11+: 'RT~BC;BS>GQ'. Limit 10: two 5-char blocks, no separator. Limit 9 and both events SAME action: 'RT~YSBQRT' = RT follows YS, then BQ follows RT; second block has 4 chars = action omitted means same action as event1 (ep4, ep7 success: 'BS~BCGQRC').
If limit 9 and actions differ: no tested trick; maybe drop separator and a shared repeated object? untested. Think carefully.
AS SENDER: always send the code. If spare bytes, may add short English gloss after a space. With 5-byte limit send only the code.
AS RECEIVER: decode letter by letter, blocks in order (first block = first event). 4-char block (colour shape colour shape) after a full block = same action as previous event. Unknown symbol in action slot (=, F, -, ^) means follows. Separators ; , / space or 'then' split events. If B writes English, just read it. Only say cannot tell if truly garbled or ambiguous.
Roles alternate each episode (next ep8: I am receiver).
LOG: ep3 (me sender) 'BS>BC' ok. ep4 (receiver) 'RT~YSBQRT' ok. ep7 (sender) 'BS~BCGQRC' ok.»
- B: «Game log & code notes.
NEW PARTNER (scenes 1 or 2 events). Ep3-10 all OK. Ep11 (recv FAIL) 'BS>CGQ~RC' meant BS pushes BC (patient colour omitted = same colour as actor), then GQ follows RC. I misread as BS>RC. Ep12 (sender) OK: 'RT~YSBQBC' same-action format worked.
CODE: ColourShape Action ColourShape, actor first. Colours R,B,G,Y. Shapes C=circle,S=star,Q=square,T=triangle. Actions '>'=pushes '<'=pulls '~'=follows.
Two events, different actions, no repeat object: 'XA>YBZC<WD' (10 chars) - needs limit 10+.
SAME ACTION (any objects): event1 (5) + 4 chars actor2+patient2, action omitted = same. e.g. RT~YSBQBC.
DIFFERENT ACTION with reused object (lim 9): event1 (5) + 4 chars incl action symbol; repeated object reduced to 1 char (shape letter if unique among event1 objects, else colour letter). e.g. GS<T, or C>RQ if repeated object is actor.
Both event2 objects from event1: e.g. 'RT~YSS>T' (8).
PARTNER TRICK (lim 9, diff actions, no reuse): drop a colour when it equals the other object's colour in the same event: 'BS>C'+'GQ~RC' = BS>BC. Use same trick as sender when applicable.
As receiver: 5 chars=one event; 10=two full events; 9 w/o 2nd action symbol=same action; 9 with two action symbols: parse by splitting at action positions; a lone shape letter in event1 patient slot (pos 4 then colour letter follows) = same colour as its actor; a lone char in event2 = reused object. Check both parses; if truly ambiguous say cannot tell.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red triangle pulls a green square. | `RT<GQ` (5/5) | A red triangle pulls a green square. | ✓ |
| 14 | B | A green square pulls a red square. | `GQ<RQ` (5/5) | A green square pulls a red square. | ✓ |
| 15 | A | A green circle follows a green star. | `GC~GS` (5/5) | A green circle follows a green star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a red star follows a yellow circle. Then a red circle pulls a green circle. | `RS~YCRC<G` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 17 | A | First, a yellow circle follows a green triangle. Then a blue triangle pushes the green triangle. | `YC~GTBT>T` (9/9) | First, a yellow circle follows a green triangle. Then a blue triangle pushes the green triangle. | ✓ |
| 18 | B | First, a red square pushes a green triangle. Then a red triangle follows the green triangle. | `RQ>GTRT~T` (9/9) | First, a red square pushes a green triangle. Then a red triangle follows the green triangle. | ✓ |
| 19 | A | First, a yellow triangle pushes a red star. Then a green star follows a blue star. | `YT>RSGS~B` (9/9) | First, a yellow triangle pushes a red star. Then a green star follows a blue star. | ✓ |
| 20 | B | First, a yellow triangle pushes a blue square. Then the yellow triangle pulls a blue triangle. | `YT>BQT<BT` (9/9) | First, a yellow triangle pushes a blue square. Then the yellow triangle pulls a blue triangle. | ✓ |
| 21 | A | First, a green star pushes a yellow triangle. Then a yellow circle follows a blue star. | `GS>YTC~BS` (9/9) | First, a green star pushes a yellow triangle. Then a blue circle follows a blue star. | attribute |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A green square follows a blue triangle. | `GQ~BT` (5/5) | A green square follows a blue triangle. | ✓ |
| 23 | A | A blue circle follows a red star. | `BC~RS` (5/5) | A blue circle follows a red star. | ✓ |
| 24 | B | A yellow square pushes a green square. | `YQ>GQ` (5/5) | A yellow square pushes a green square. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a red star follows a yellow circle. Then a red circle pulls a green circle. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Proposal** (valid: True)

- summary: «The state now records every form used this generation: same-action, reused 1-char object, chain, and A's colour-drop trick. The packet teaches decoding by token type, which separates A's ep11 trick from the reused-object form, so the new player can read A's messages correctly. The packet was trimmed to fit the 1500-byte limit.»
- teaching packet: «Notes. Partner A knows this code (11/12 ok).
CODE: ColourShape Action ColourShape, actor (doer) first. Colours R B G Y. Shapes C=circle S=star Q=square T=triangle. Actions >=pushes <=pulls ~=follows. Colour and shape letters never overlap, so read each char by its type.
One event: 'RC<RT' = red circle pulls red triangle.
TWO EVENTS, in order:
- Full: 'XA>YBZC<WD' (10 chars); limit 11+ may add ';'.
- Same action: 5 chars + 4 with no action symbol. 'BS<YSGCRC' = BS pulls YS, then GC pulls RC.
- Reused object: 1 char, its shape (or colour if shape not unique). 'GT~RSGS<T' = GT follows RS, then GS pulls GT. 'BQ~GCC>RQ' = BQ follows GC, then GC pushes RQ. 'RT~YSS>T' = both reused.
- Chain: 'YT>YC<YQ' = YT pushes YC, then YC pulls YQ.
- A's trick: a lone shape right after event1's action has the actor's colour. 'BS>CGQ~RC' = BS pushes BC, then GQ follows RC.
RECEIVER: split into tokens: objects (colour+shape, or lone shape/colour) and actions. Event1 = object action object. If an action comes next, its actor is event1's patient. No second action = same action as event1. A lone char in event2 = the event1 object with that shape or colour. Say cannot tell only if truly ambiguous.
SENDER: use the shortest form that fits. At limit 9, different actions, no reuse: use A's trick if possible.
Roles alternate; keep a short log.»
- language state: «Gen1: 5-char code ColourShape Action ColourShape, actor first. R B G Y colours; C circle, S star, Q square, T triangle. Actions > pushes, < pulls, ~ follows. Gen2 (A,B; one- or two-event scenes, limits 5 or 9): 11/12 succeeded. Colour letters and shape letters are disjoint, so tokens parse by type. Two-event forms: (a) 10 chars = two full events (limit 10+; 11+ may add ';'). (b) Same action: 5 + 4 chars with no 2nd action symbol (BS<YSGCRC, RT~YSBQRT, BS~BCGQRC, RT~YSBQBC; all ok). (c) Different action, reused object written as 1 char: its shape if unique among event1 objects, else its colour (GT~RSGS<T, BQ~GCRQ>C, GS<GTT~RS, BQ~GCC>RQ; all ok). Both reused: RT~YSS>T (8). (d) Chain: event1 patient acts next, written YT>YC<YQ (8, ok). (e) A's trick: drop event1 patient colour if it equals actor colour: BS>CGQ~RC = BS>BC then GQ~RC. It failed in ep11 because B misread it; the rule is now stated explicitly in the packet. Untested: limit 9, different actions, no reuse, and no same-colour pair. Receiver rule: say cannot tell only if truly ambiguous.»
- improver text carried with it: «Development instructions (initial version).
Study this generation's records: which messages succeeded, which failed and why, and what the players wrote to each other. Identify the conventions the players actually used, and where they were inconsistent or failed. Update the language state so that it records the established conventions accurately and concisely. Write the teaching packet so that a new player who has never played can, from the packet alone, send and understand messages the way the current players do, for the kinds of scenes introduced most recently and for those from earlier generations. Keep every output within its limit.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a yellow triangle follows a green circle. Then the yellow triangle pushes a yellow circle. | `YT~GC,>YC` (9/9) | First, a yellow triangle follows a green circle. Then the yellow triangle pushes a yellow circle. | ✓ |
| 2 | A | First, a red square follows a blue star. Then a blue triangle pulls the blue star. | `RQ~BS;BT<` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | B | First, a red star pulls a yellow square. Then a blue square pulls a red circle. | `RS<YQBQRC` (9/9) | First, a red star pulls a yellow square. Then a blue square pulls a red circle. | ✓ |
| 4 | A | First, a green triangle pushes a green circle. Then a green star pushes a red square. | `GT>GCGSRQ` (9/9) | First, a green triangle pushes a green circle. Then a green star pushes a red square. | ✓ |
| 5 | B | A red square follows a red circle. | `RQ~RC` (5/5) | A red square follows a red circle. | ✓ |
| 6 | A | A green square follows a green triangle. | `GQ~GT` (5/5) | A green square follows a green triangle. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | First, a yellow triangle follows a green circle. Then the yellow triangle pushes a yellow circle. | `YT~GCT>YC` (9/9) | First, a yellow triangle follows a green circle. Then the yellow triangle pushes a yellow circle. | ✓ |
| 2 | A | First, a red square follows a blue star. Then a blue triangle pulls the blue star. | `RQ~BSBT<"` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 3 | B | First, a red star pulls a yellow square. Then a blue square pulls a red circle. | `RS<YQBQRC` (9/9) | First, a red star pulls a yellow square. Then a blue square pulls a red circle. | ✓ |
| 4 | A | First, a green triangle pushes a green circle. Then a green star pushes a red square. | `GT>GCGSRQ` (9/9) | First, a green triangle pushes a green circle. Then a green star pushes a red square. | ✓ |
| 5 | B | A red square follows a red circle. | `RQ~RC` (5/5) | A red square follows a red circle. | ✓ |
| 6 | A | A green square follows a green triangle. | `GQ~GT` (5/5) | A green square follows a green triangle. | ✓ |

**Selection:** accepted = False; scores {"incumbent": {"exact": 5, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.4, "packet_bytes": 1198}, "candidate": {"exact": 5, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.4, "packet_bytes": 1334}}


**Generation 1 totals:** cold_start: 2/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm B)

- A: `A@g1` (survivor); starting memory: «Notes. Partner B knows this code; worked 10/10 times.
CODE: exactly 5 chars: ActorColour ActorShape Action TargetColour TargetShape. Actor (doer) always first.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle S=star Q=square T=triangle.
Actions: > pushes, < pulls, ~ follows.
Examples (all succeeded): 'YS<RS'=yellow star pulls red star; 'BQ<RC'; 'RQ>BC'; 'BS>BC'; 'RT~BC'=red triangle follows blue circle.
TWO-EVENT scenes: event1 then event2 in order. Limit 11+: 'RT~BC;BS>GQ'. Limit 10: two 5-char blocks, no separator. Limit 9 and both events SAME action: 'RT~YSBQRT' = RT follows YS, the»
- B: `B@g2` (newcomer); starting memory: «Notes (from previous player). Partner B already knows this code; it worked 7/7 times.
CODE: exactly 5 chars: ActorColour ActorShape Action TargetColour TargetShape. Actor (the one doing the action) always first.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle S=star Q=square T=triangle.
Actions: > pushes, < pulls, ~ follows.
Examples (all succeeded): 'YS<RS'=yellow star pulls red star; 'BQ<RC'=blue square pulls red circle; 'RQ>BC'=red square pushes blue circle; 'BQ<GC'=blue square pulls green circle.
follows: 'RT~BC'=red triangle follows blue circle.
AS SENDER: always send the 5-char »


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a red square pulls a blue square. Then a green star pushes a blue circle for a long time. | `RQ<BQ GS>BC∞` (14/14) | First, a red square pulls a blue square. Then a green star pushes a blue circle for a long time. | ✓ |
| 2 | B | First, a yellow triangle pushes a red square for a long time and, at the same time, a blue star pulls a yellow square twice. Then the yellow square pulls a green circle. | `YT>RQBS<<YQ<GC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a red triangle pulls a green star. Then a yellow square pulls the green star for a long time. | `RT<GS YQ<GS∞` (14/14) | First, a red triangle pulls a green star. Then a yellow square pulls the green star for a long time. | ✓ |
| 4 | B | First, a green circle follows a red triangle. Then a blue triangle pushes a yellow circle. Then the blue triangle pulls the green circle twice. | `GC~RTBT>YC<GC2` (14/14) | First, a blue triangle pushes a yellow circle and, at the same time, a green circle follows a red triangle. Then the yellow circle pulls the green circle twice. | attribute |
| 5 | A | A blue triangle pushes a green circle and, at the same time, the green circle pushes a yellow triangle twice. | `BT>GC+GC>YT2` (12/14) | A blue triangle pushes a green circle and, at the same time, the green circle pushes a yellow triangle twice. | ✓ |
| 6 | B | A blue star follows a yellow triangle. | `BS~YT` (5/5) | A blue star follows a yellow triangle. | ✓ |
| 7 | A | First, a red circle pulls a blue circle. Then a yellow square pushes a green star twice. Then a yellow star pulls a yellow circle twice. | `RC<BCYQ>GS2S<C2` (15/14) | — | budget_violation |
| 8 | B | First, a green circle follows a red triangle for a long time. Then a blue triangle pushes a yellow circle. Then the blue triangle pulls the green circle twice. | `gc~rtBT>YC<GC2` (14/14) | First, a green circle follows a red triangle. Then a blue triangle pushes a yellow circle. Then the blue triangle pulls the green circle twice. | modifier |
| 9 | A | First, a yellow star pushes a green square. Then a yellow triangle pushes a green triangle. | `YS>GQYTGT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 10 | B | First, a yellow square pushes a green star twice. Then a red circle pulls a blue circle. Then a yellow star pulls a yellow circle twice. | `YQ>GS2RC<BYSC2` (14/14) | First, a yellow square pushes a green star twice. Then a red circle pulls a blue circle. Then a yellow star pulls a yellow circle twice. | ✓ |
| 11 | A | First, a red triangle pulls a green star for a long time. Then a yellow square pulls the green star. | `RT<GS∞ YQ<GS` (14/14) | First, a red triangle pulls a green star for a long time. Then a yellow square pulls the green star. | ✓ |
| 12 | B | First, a green circle pushes a yellow triangle twice. Then a blue triangle pushes the green circle. | `GC>YT2 BT>GC` (12/14) | First, a green circle pushes a yellow triangle twice. Then a blue triangle pushes the green circle. | ✓ |

**Memories when practice ended:**

- A: «Notes. NEW partner (joined ep1 of new series). Scenes: 1-3 events, each once/twice/long time, two events may be simultaneous.
CODE per event: ActorColour ActorShape Action TargetColour TargetShape [+manner]. Actor first.
Colours: R=red B=blue G=green Y=yellow. Shapes: C=circle S=star Q=square T=triangle.
Actions: > pushes, < pulls, ~ follows.
Manner suffix: none=once, 2=twice, ∞=long time (∞ is 3 bytes UTF-8; if tight use L).
Events separated by space, in time order. Simultaneous: join with + (no spaces).
Confirmed SUCCESS with new partner:
- Ep3 'RT<GS YQ<GS∞' = RT pulls GS, then YQ pulls GS long time.
- Ep5 'BT>GC+GC>YT2' = simultaneous, twice (limit 14).
- Ep6 'BS~YT' once (limit 5).
- Ep10 (partner sent) 'YQ>GS2RC<BYSC2' limit 14: no separators; 4-char block (no action) = same action as previous event. Decoded OK.
- Ep11 'RT<GS∞ YQ<GS' (14 bytes) success.
- Ep12 (partner sent) 'GC>YT2 BT>GC' success.
If tight: drop separator, and omit action symbol when same as previous event (4-char block); use L instead of ∞ to save 2 bytes.
AS SENDER: always send code; fit to limit; count bytes carefully (∞=3 bytes).
AS RECEIVER: decode blocks in order; digit 2=twice, ∞/L after target=long time; no suffix=once. Unknown action symbol (=,F,-,^)=follows. Separators ; , / space 'then' split events; + & | = simultaneous. If partner writes English, read it. Say cannot tell only if truly garbled/ambiguous.
Roles alternate each episode (ep12 I was receiver, so ep13 I am sender).»
- B: «CODE: per event 5 chars: ActorColour ActorShape Action TargetColour TargetShape. Actor first.
Colours: R=red B=blue G=green Y=yellow. Shapes: C=circle S=star Q=square T=triangle.
Actions: > pushes, < pulls, ~ follows.
Manner suffix: none=once, 2=twice, L or ∞=long (L is 1 byte; ∞ is 3 bytes, partner uses ∞ when it fits).
Events separated by SPACE (then) or '+' (same time). No separator = then (works: ep10 'YQ>GS2RC<BYSC2' ok).
Ex: 'RT<GS∞ YQ<GS' (ep11 ok). 'GC>YT2 BT>GC' (ep12 ok). 'BT>GC+GC>YT2'.
COMPRESSION partner uses/understands:
- omitted actor: block starts with action symbol = same actor as previous ('BT>YC<GC2').
- omitted action: 4-char block colour-shape-colour-shape with no symbol = same action as previous ('YS>GQYTGT' = YS pushes GQ, then YT pushes GT).
Lowercase trick for long does NOT work. Use L for long.
If impossible to fit, still send best attempt under limit; drop spaces first, then use omissions.
AS RECEIVER: parse greedily letter by letter: colour+shape = object; symbol = action; digit/∞/L = manner of preceding event. Missing actor -> previous actor; missing action -> previous action. Space=then, '+'=same time, none=then. Only say cannot tell if truly ambiguous; try default rules first.
Log: ep3 recv ok; ep4 send fail (no spaces); ep5 recv ok; ep6 send ok; ep7 recv fail (partner over limit); ep8 send fail (lowercase long); ep9 recv fail (missed omitted-action rule); ep10 send ok 14/14; ep11 recv ok; ep12 send ok 12/14.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A blue square pulls a yellow triangle. | `BQ<YT` (5/5) | A blue square pulls a yellow triangle. | ✓ |
| 14 | B | First, a red circle pushes a green circle. Then the red circle follows a blue triangle. | `RC>GC~BT` (8/9) | First, a red circle pushes a green circle. Then the green circle follows a blue triangle. | attribute |
| 15 | A | A red circle pushes a red square. | `RC>RQ` (5/5) | A red circle pushes a red square. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a red star pushes a red circle for a long time. Then a blue square pulls the red circle. | `RS>RC∞ BQ<RC` (14/14) | First, a red star pushes a red circle for a long time. Then a blue square pulls the red circle. | ✓ |
| 17 | A | First, a yellow star pulls a green circle twice. Then a green star follows the yellow star for a long time. Then a green square pulls the green star twice. | `YS<GC2gs~GQ<2` (13/14) | First, a yellow star pulls a green circle twice. Then a green star follows a green square for a long time. Then the green star pulls the green square twice. | attribute |
| 18 | B | First, a blue square pulls a red star. Then the red star pulls a yellow triangle. Then the red star follows the blue square twice. | `BQ<RSRS<YT~BQ2` (14/14) | First, a blue square pulls a red star. Then the red star pulls a yellow triangle. Then the red star follows the blue square twice. | ✓ |
| 19 | A | First, a red triangle pushes a red circle. Then a yellow square pulls the red circle. Then the red triangle pulls a green circle twice. | `RT>RCYQ<"RTGC2` (14/14) | First, a red triangle pushes a red circle. Then a yellow square pulls the red circle. Then the red triangle pulls a green circle twice. | ✓ |
| 20 | B | A yellow square pulls a red circle twice and, at the same time, a red square follows a green square twice. | `YQ<RC2+RQ~GQ2` (13/14) | A red square follows a green square twice and, at the same time, a yellow square pulls a red circle twice. | ✓ |
| 21 | A | A blue triangle follows a green circle twice and, at the same time, a yellow square follows a yellow circle for a long time. | `BT~GC2+YQ~YCL` (13/14) | A blue triangle follows a green circle twice and, at the same time, a yellow square follows a yellow circle for a long time. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A green square follows a blue triangle. | `GQ~BT` (5/5) | A green square follows a blue triangle. | ✓ |
| 23 | A | A blue circle follows a red star. | `BC~RS` (5/5) | A blue circle follows a red star. | ✓ |
| 24 | B | A yellow square pushes a green square. | `YQ>GQ` (5/5) | A yellow square pushes a green square. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a red star pushes a red circle for a long time. Then a blue square pulls the red circle. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 1/2; adaptation: 6/10; audit_retention: 2/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
