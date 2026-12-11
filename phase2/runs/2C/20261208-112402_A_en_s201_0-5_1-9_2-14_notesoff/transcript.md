# Transcript: 20261208-112402_A_en_s201_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm A)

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

- A: «Game log & code notes (I am A).
Ep1 (I sent): 'RT<GC' (5B) -> FAIL, code not yet shared then.
Ep2 (recv): 'RSfYC' = red square follows yellow circle -> SUCCESS.
Ep3 (sent): 'GCpBS' -> SUCCESS.
Ep4 (recv): 'RT<BC' = red triangle pulls blue circle -> SUCCESS.
Ep5 (sent): 'GSfYC' -> SUCCESS.
Ep6 (recv): 'YSpGT' -> SUCCESS.
Ep7 (sent): 'GCpBC' -> SUCCESS.
Ep8 (recv): 'YTpGT' = yellow triangle pushes green triangle -> SUCCESS.
Next: Ep9 I send (roles alternate).
SHARED CODE (5 bytes/event): ColourLetter+ShapeLetter, action char, ColourLetter+ShapeLetter. Actor first, then target.
Colours R=red B=blue G=green Y=yellow. Shapes C=circle S=square T=triangle; star unconfirmed -> use '*' (1 byte) if needed, or 'A' if partner uses it; note partner's choice.
Actions: p=pushes, f=follows, '<'=pulls (all confirmed).
If byte limit bigger, spell plain English (e.g. 'red star pulls green circle') - safest; or code plus hint.
Multi-event scenes: separate events with ',' in order (if limit allows; else concatenate 5-byte blocks).
As receiver: decode only if exactly one scene fits, else say cannot tell. Record new partner conventions here.»
- B: «Game: 1 event per scene, limit 5 bytes. Format: [colour][shape][action][colour][shape], actor first. Colours R B G Y. Shapes C=circle, T=triangle, S=square, star=* (my choice, unconfirmed by partner; partner may use other). Actions: p=pushes, <=pulls, f=follows. History: ep1 partner «RT<GC» = red triangle pulls green circle; I said cannot tell (too strict) - failed. Ep2 I sent «RSfYC» success. Ep3 partner «GCpBS» success. Ep4 I sent «RT<BC» success. Ep5 partner «GSfYC» success. Ep6 I sent «YSpGT» success. Ep7 partner «GCpBC» success. Ep8 I sent «YTpGT» success. Convention fully confirmed both ways for p, <, f. As receiver: decode this convention readily; only say cannot tell if genuinely ambiguous. If partner uses unknown star symbol, infer star if it is the only non-C/T/S shape char. Results: ep1 fail, ep2-8 success. Roles alternate: odd eps I receive, even eps I send. Ep9 I am likely receiver.»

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

**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm A)

- A: `A@g1` (fresh); starting memory: «»
- B: `B@g1` (fresh); starting memory: «»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a red triangle pulls a red star. Then a blue circle pushes the red star. | `RT<RS<BC` (8/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a green circle follows a red star. Then a red triangle pushes the green circle. | `GCfRS;RTp` (9/9) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | A blue square follows a green triangle. | `BSfGT` (5/5) | A blue square follows a green triangle. | ✓ |
| 4 | B | First, a green star follows a yellow triangle. Then the yellow triangle pulls a blue star. | `G*fYT<B*` (8/9) | First, a green star follows a yellow triangle. Then the yellow triangle pulls a blue star. | ✓ |
| 5 | A | First, a yellow triangle pushes a blue circle. Then the yellow triangle pushes a blue star. | `YTpBC;pB*` (9/9) | First, a yellow triangle pushes a blue circle. Then the yellow triangle pushes a blue star. | ✓ |
| 6 | B | First, a red triangle follows a green circle. Then the green circle pushes a blue star. | `RTfGCpB*` (8/9) | First, a red triangle follows a green circle. Then the green circle pushes a blue star. | ✓ |
| 7 | A | First, a yellow triangle pushes a blue circle. Then a blue star pushes the yellow triangle. | `YTpBC;B*p` (9/9) | First, a yellow triangle pushes a blue circle. Then a blue star pushes the yellow triangle. | ✓ |
| 8 | B | First, a yellow triangle follows a blue circle. Then a green square pulls a green circle. | `YTfBCGS<C` (9/9) | First, a yellow triangle follows a blue circle. Then a green square pulls the blue circle. | attribute |
| 9 | A | First, a green star pushes a yellow triangle. Then the yellow triangle pulls a blue star. | `G*pYT<B*` (8/9) | First, a green star pushes a yellow triangle. Then the yellow triangle pulls a blue star. | ✓ |
| 10 | B | A yellow square pulls a blue triangle. | `YS<BT` (5/5) | A yellow square pulls a blue triangle. | ✓ |
| 11 | A | First, a yellow triangle follows a blue circle. Then the blue circle pulls a green circle. | `YTfBC<GC` (8/9) | First, a yellow triangle follows a blue circle. Then the blue circle pulls a green circle. | ✓ |
| 12 | B | First, a green circle pushes a blue star. Then a red triangle follows the green circle. | `GCpB*;RTf` (9/9) | First, a green circle pushes a blue star. Then a red triangle follows the green circle. | ✓ |

**Memories when practice ended:**

- A: «Agreed code (confirmed ep3-12 success). Event = actor ColourShape + action + target ColourShape. Colours: R red, B blue, G green, Y yellow. Shapes: C circle, S square, T triangle, * star. Actions: f follows, p pushes, < pulls. Single event 5 bytes, e.g. «YS<BT» = YS pulls BT (ep10), «BSfGT» (ep3). Two events: (a) CHAIN: event1 target = event2 actor, 8 bytes: «G*pYT<B*» = G* pushes YT, THEN YT pulls B*. Confirmed ep6,9,11. (b) SAME ACTOR (ep5): «YTpBC;pB*» = YT pushes BC, THEN YT pushes B* (';' then action+target, actor omitted). (c) EVENT2 TARGET = EVENT1 ACTOR (ep7, ep12): «YTpBC;B*p» = YT pushes BC, THEN B* pushes YT; ep12 «GCpB*;RTf» = GC pushes B*, THEN RT follows GC. Rule after ';': starts with action => same actor; ends with action => target is event1 actor. (d) EP8 LESSON: «YTfBCGS<C» = YT follows BC, THEN GS pulls GC. Bare shape without colour (target) = same colour as its own event's actor. Use when no shared object and limit 9. If no shared object and colours differ and limit 9, no agreed way; risky. Not yet agreed: same target (event2 target = event1 target); write full events if limit allows. No shared object with room: concatenate two full 5-char events (10 bytes). Ep4-12 limit 9 for two events. As receiver: decode same scheme; if ambiguous, say cannot tell.»
- B: «Game notes (I am B). Roles alternate each episode; ep13 I am likely receiver.
Code: colour letter + shape letter + action + colour + shape. E.g. 'BSfGT' = blue square follows green triangle (5 bytes).
Colours: R=red, B=blue, G=green, Y=yellow. Shapes: C=circle, S=square, T=triangle, *=star.
Actions: f=follows, p=pushes, '<'=pulls (both use these). Accept p/>=push, l/<=pull.
Two-event compression:
(a) Chain: event2 actor = event1 object: 'G*pYT<B*' = G* pushes YT, then YT pulls B*. Worked ep4, ep6, ep9, ep11.
(b) Same actor (partner ep5): 'YTpBC;pB*' = YT pushes BC, then YT pushes B*.
(c) Event2 object = event1 actor (partner ep7, me ep12): 'YTpBC;B*p' = YT pushes BC, then B* pushes YT. Ep12 'GCpB*;RTf' worked.
(d) Other overlaps (event2 object = event1 object) untested; prefer full concat if limit allows.
(e) Otherwise full concat 'RCfGTBSpYC' (10 bytes).
Ep8 FAIL (send): no overlap, limit 9, I sent 'YTfBCGS<C' dropping a colour; partner read lone shape letter as the earlier same-shape object. So omitted colour = same object as earlier. Never drop letters for a new object. No-overlap 2 events need 10 bytes; if limit 9, no reliable code yet - don't risk without precedent.
As receiver: if ambiguous, say cannot tell. Lone shape letter = earlier object with that shape.
Results: ep3 S(recv), ep4 S(send), ep5 S(recv), ep6 S(send chain), ep7 S(recv rule c), ep8 F(send, limit too tight), ep9 S(recv chain), ep10 S(send single), ep11 S(recv chain), ep12 S(send rule c).»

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
| 17 | A | First, a red triangle follows a blue circle. Then a blue square follows a yellow triangle. | `RTfBCSfYT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 18 | B | First, a green triangle pulls a red circle. Then the red circle follows a red triangle. | `GT<RCfRT` (8/9) | First, a green triangle pulls a red circle. Then the red circle follows a red triangle. | ✓ |
| 19 | A | First, a yellow star pushes a yellow circle. Then a red star pushes a yellow square. | `Y*pCR*pYS` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 20 | B | First, a yellow star pushes a yellow triangle. Then a red star follows a green circle. | `Y*pTR*fGC` (9/9) | First, a yellow star pushes a yellow triangle. Then a red star follows a green circle. | ✓ |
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

**Generation 1 totals:** cold_start: 0/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 3/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm A)

- A: `A@g2` (fresh); starting memory: «»
- B: `B@g2` (fresh); starting memory: «»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue square pushes a green star twice. Then a yellow star follows the blue square and, at the same time, the blue square follows a blue circle. | `BSpGS2.YSfBS` (12/14) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a green star pushes a blue star. Then a green square pushes the blue star for a long time. | `gS>bS,gSq>bS~` (13/14) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square twice. | `yTfbT1prS2fbQ2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 4 | B | A green triangle follows a red circle for a long time and, at the same time, a yellow circle pushes the green triangle. | `gTfrCL=yCp1` (11/14) | (no scene: the receiver said it cannot tell) | abstained |
| 5 | A | First, a green circle pulls a blue square twice. Then a blue circle pulls the green circle. | `gClbQ2 bClgC1` (13/14) | First, a green circle pulls a blue square twice. Then a blue circle pulls the green circle. | ✓ |
| 6 | B | First, a green square pulls a yellow square. Then the yellow square pushes a red triangle. | `gQlyQ2prT` (9/9) | First, a green square pulls a yellow square twice. Then the green square pushes a red triangle. | attribute |
| 7 | A | A yellow triangle pushes a red square twice and, at the same time, a yellow star pulls a blue square. | `yTprQ2=ySlbQ1` (13/14) | A yellow star pulls a blue square and, at the same time, a yellow triangle pushes a red square twice. | ✓ |
| 8 | B | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square. | `yTfbT1prS2fbQ1` (14/14) | First, a yellow triangle follows a blue triangle. Then the yellow triangle pushes a red star. Then the blue triangle follows a blue square. | ✓ |
| 9 | A | A yellow circle pushes a green triangle for a long time and, at the same time, the green triangle follows a red circle. | `yCpgTL=gTfrC1` (13/14) | A green triangle follows a red circle and, at the same time, a yellow circle pushes the green triangle for a long time. | ✓ |
| 10 | B | A green star pushes a green square. | `gSpgQ` (5/5) | A green star pushes a green square. | ✓ |
| 11 | A | First, a yellow triangle pushes a red square twice. Then a yellow star pulls a blue square. | `yTprQ2 ySlbQ1` (13/14) | First, a yellow triangle pushes a red square twice. Then a yellow star pulls a blue square. | ✓ |
| 12 | B | First, a blue circle pulls a green circle. Then the green circle pulls a blue square twice. | `bClgC1 gClbQ2` (13/14) | First, a blue circle pulls a green circle. Then the green circle pulls a blue square twice. | ✓ |

**Memories when practice ended:**

- A: «Code (shared with partner, confirmed ep5,7,8,11,12): colour r/b/g/y, shape C=circle Q=square T=triangle S=star, action p=push l=pull f=follow, manner 1=once 2=twice L=long. Event = actor colour+shape, action, target colour+shape, manner, e.g. 'gClbQ2'. Sequential events separated by space (ep5 'gClbQ2 bClgC1', ep11 'yTprQ2 ySlbQ1', ep12 recv 'bClgC1 gClbQ2' success). '=' joins simultaneous events (partner ep4 'gTfrCL=yCp1'; me ep7 'yTprQ2=ySlbQ1' success). Omission: missing target = first-mentioned object of previous event (ep4 'yCp1' target gT); missing actor = same actor as previous.
Ep6 lesson (failed as receiver): partner sent 'gQlyQ2prT' for 'gQ pulls yQ once; then yQ pushes rT once'. Partner uses: manner omitted = once; digit right before an action letter = object ref by mention order (1=first object, 2=second) as actor, no space needed.
Ep8 receiver success: 'yTfbT1prS2fbQ1' = yT follows bT; then yT pushes rS; then bT follows bQ (all once). Parsed as object-refs: yTfbT,1prS,2fbQ,(trailing 1). Ambiguity between manner digit and object-ref digit exists; pick parse that yields consistent scene. When digit then action letter, prefer object-ref reading.
History: ep3 send fail; ep4 recv fail; ep5 send ok; ep6 recv fail; ep7 send ok; ep8 recv ok; ep11 send ok; ep12 recv ok.
As sender: full events space-separated when bytes allow (6B/event +1 sep), explicit manner; if tight, drop spaces, omit manner=once, or use object-ref convention. Track new partner conventions here.»
- B: «Partner's code: compact tokens. Object = colour letter (r,b,g,y) + shape letter (T=triangle, S=star, Q=square, C=circle). Verbs: p=pushes, l=pulls, f=follows. Event = subject verb object count. Events in order. Count after object: 1=once, 2=twice, L=long time (ep9: 'yCpgTL=gTfrC1' = yC pushes gT long time, simultaneously gT follows rC once). Missing count = once (ep3, ep10 'gSpgQ' success in 5 bytes). '=' between events = SIMULTANEOUS (ep7, ep9). Adjacent or space-separated = sequential (ep11 'yTprQ2 ySlbQ1', ep12 'bClgC1 gClbQ2' success). A digit BEFORE a verb = subject ref by order of first appearance (1=first object). Event with no subject = same subject as previous. Ep8 SUCCESS as sender: 'yTfbT1prS2fbQ1' = yT f bT once; yT p rS; '2' = ref obj2 (bT) as subject of next, final count 1. Adjacency: count digit first, then optional ref digit. LESSON (ep6 fail): when using a ref digit, ALWAYS write count first (e.g. 'gQlyQ12prT'). 'L' and '=' safe now. Safest when sending: full subject objects per event if bytes allow; omit count '1' or spaces when bytes tight. As receiver, apply scheme boldly; digit right after object = count, second digit = ref.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red square pushes a yellow triangle. | `rQpyT` (5/5) | A red square pushes a yellow triangle. | ✓ |
| 14 | B | First, a blue square pushes a red square. Then the blue square follows the red square. | `bQprQ1frQ` (9/9) | First, a blue square pushes a red square. Then the blue square follows the red square. | ✓ |
| 15 | A | A yellow square pulls a green circle. | `yQlgC` (5/5) | A yellow square pulls a green circle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | A blue circle pushes a blue square for a long time and, at the same time, a red star pulls a red triangle twice. | `bCpbQL=rSlrT2` (13/14) | A blue circle pushes a blue square for a long time and, at the same time, a red star pulls a red triangle twice. | ✓ |
| 17 | A | First, a blue circle pulls a yellow triangle. Then the blue circle follows a blue triangle twice. | `bClyT1 bCfbT2` (13/14) | First, a blue circle pulls a yellow triangle. Then the blue circle follows a blue triangle twice. | ✓ |
| 18 | B | First, a yellow circle follows a yellow square twice. Then a yellow star pulls the yellow square. Then a blue square pulls a green star twice. | `yCfQ2SlQbQlgS2` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 19 | A | First, a blue square pulls a yellow triangle and, at the same time, a yellow square pulls the yellow triangle twice. Then a green star follows the yellow triangle. | `yQlyT2=bQlTgSf` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 20 | B | First, a red triangle pulls a green triangle. Then the red triangle pulls a red circle twice. | `rTlgT rTlrC2` (12/14) | First, a red triangle pulls a green triangle. Then the red triangle pulls a red circle twice. | ✓ |
| 21 | A | First, a blue square pulls a blue circle for a long time. Then a green square pushes the blue circle. | `bQlbCL gQpbC1` (13/14) | First, a blue square pulls a blue circle for a long time. Then a green square pushes the blue circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A yellow star pushes a yellow square. | `ySpyQ` (5/5) | A yellow star pushes a yellow square. | ✓ |
| 23 | A | A yellow triangle follows a yellow star. | `yTfyS` (5/5) | A yellow triangle follows a yellow star. | ✓ |
| 24 | B | A blue square follows a yellow circle. | `bQfyC` (5/5) | A blue square follows a yellow circle. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | A red star pulls a red triangle twice and, at the same time, a blue circle pushes a blue square for a long time. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 0/2; adaptation: 7/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
