# Transcript: 20261208-120916_A_en_s203_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm A)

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

- A: «Game log & conventions (I am A).
Ep1 (me sender, limit 5): 'YS>YC' -> receiver couldn't tell (fail), but partner then adopted code.
Ep2-8: all success (7 in a row). Ep8 (me receiver): 'RQ>BS' = red square pushes blue star.
Code stable both ways.
Shared 5-byte code: [colour][shape][action][colour][shape], actor first.
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle Q=square T=triangle S=star. (T not yet used.)
Actions: >=pushes <=pulls ~=follows. (~ not yet seen; if partner uses other symbol for follows, note it. If unsure of an unseen symbol, say cannot tell unless meaning is obvious.)
If limit larger, can add plain English or multiple events separated by ';' in order.
As receiver: decode if unambiguous, otherwise say cannot tell. Note any new partner symbols here.
Next episode (9): I am sender.»
- B: «Game log & code.
Ep1 (I receiver): 'YS>YC' = yellow star pushes yellow circle. I said cannot tell -> fail. Lesson: decode compact code confidently.
Ep2 (I send): 'YS<RS' -> success.
Ep3 (I recv): 'BQ<RC' -> success.
Ep4 (I send): 'RQ>BC' -> success.
Ep5 (I recv): 'BS<RS' -> success.
Ep6 (I send): 'YQ>YC' -> success.
Ep7 (I recv): 'BQ<GC' blue square pulls green circle -> success.
Ep8 (I send): 'RQ>BS' red square pushes blue star -> success.
Next (Ep9): I am likely receiver (roles alternate).
CODE (ColourShape ACTION ColourShape, actor first/left, 5 bytes):
Colours: R=red B=blue G=green Y=yellow.
Shapes: C=circle, S=star, Q=square (confirmed). Proposed: T=triangle.
Actions: '>'=pushes, '<'=pulls (confirmed, actor always left). Proposed: '~'=follows.
Multiple events (if ever): join with ',' or ';' in order, if limit allows.
As sender: use code consistently; if limit large, could add English (e.g. 'GT~YC green triangle follows yellow circle').
As receiver: interpret with this code; partner may use other symbols for triangle/follows (e.g. T, ^, =, F) - infer sensibly; only say cannot tell if truly ambiguous.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | A blue square follows a yellow triangle. | `BQfYT` (5/5) | A blue square follows a yellow triangle. | ✓ |
| 10 | B | A red star follows a blue square. | `RSFBQ` (5/5) | A red star follows a blue square. | ✓ |
| 11 | A | A green circle follows a yellow circle. | `GC~YC` (5/5) | A green circle follows a yellow circle. | ✓ |
| 12 | B | A red star follows a blue triangle. | `RS~BT` (5/5) | A red star follows a blue triangle. | ✓ |
| 13 | A | A red triangle pushes a blue triangle. | `RT>BT` (5/5) | A red triangle pushes a blue triangle. | ✓ |
| 14 | B | A yellow circle pushes a blue triangle. | `YC>BT` (5/5) | A yellow circle pushes a blue triangle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | A green square follows a blue triangle. | `GQFBT` (5/5) | A green square follows a blue triangle. | ✓ |
| 16 | B | A blue circle follows a red star. | `BCFRS` (5/5) | A blue circle follows a red star. | ✓ |
| 17 | A | A yellow square pushes a green square. | `YQ>GQ` (5/5) | A yellow square pushes a green square. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | A blue square follows a yellow triangle. | `` (0/5) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm A)

- A: `A@g1` (fresh); starting memory: «»
- B: `B@g1` (fresh); starting memory: «»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue star pulls a yellow star. Then a green circle pulls a red circle. | `pBSYSGCRC` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 2 | B | First, a yellow triangle pushes a yellow circle. Then the yellow circle pulls a yellow square. | `Y:TpsCplS` (9/9) | First, a yellow triangle pushes a yellow circle. Then the yellow circle pulls a yellow square. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | A blue star pushes a blue circle. | `B*>BC` (5/5) | A blue star pushes a blue circle. | ✓ |
| 4 | B | First, a red triangle follows a yellow star. Then a blue square follows the red triangle. | `fRTY*BSRT` (9/9) | First, a red triangle follows a yellow star. Then a blue square follows the red triangle. | ✓ |
| 5 | A | First, a green triangle follows a red star. Then a green star pulls the green triangle. | `GTfR*G*<T` (9/9) | First, a green triangle follows a red star. Then a green star pulls the green triangle. | ✓ |
| 6 | B | First, a blue square follows a green circle. Then a red square pushes the green circle. | `BSfGCRS>C` (9/9) | First, a blue square follows a green circle. Then a red square pushes the green circle. | ✓ |
| 7 | A | First, a blue star follows a blue circle. Then a green square follows a red circle. | `fB*BCGSRC` (9/9) | First, a blue star follows a blue circle. Then a green square follows a red circle. | ✓ |
| 8 | B | First, a green star pulls a green triangle. Then the green triangle follows a red star. | `G*<GTTfR*` (9/9) | First, a green star pulls a green triangle. Then the green triangle follows a red star. | ✓ |
| 9 | A | A red circle pulls a red triangle. | `RC<RT` (5/5) | A red circle pulls a red triangle. | ✓ |
| 10 | B | First, a blue square follows a green circle. Then the green circle pushes a red square. | `BSfGCC>RS` (9/9) | First, a blue square follows a green circle. Then the green circle pushes a red square. | ✓ |
| 11 | A | First, a blue star pushes a blue circle. Then a green square follows a red circle. | `B*>CGSfRC` (9/9) | First, a blue star pushes a red circle. Then a green square follows the red circle. | attribute |
| 12 | B | First, a red triangle follows a yellow star. Then a blue square follows a blue circle. | `fRTY*BSBC` (9/9) | First, a red triangle follows a yellow star. Then a blue square follows a blue circle. | ✓ |

**Memories when practice ended:**

- A: «Code (shared with partner, works): object = colour letter R/B/G/Y + shape C=circle S=square T=triangle *=star. Actions: f=follows, >=pushes, <=pulls. Single event infix: «B*>BC» = blue star pushes blue circle (5B); «RC<RT» (ep9). Two events, same action: one prefix action letter + 8 chars, e.g. «fRTY*BSBC» = red triangle follows yellow star, then blue square follows blue circle (ep12, 9B). Two events, different actions: infix actor+action+target per event; a repeated object may be written as shape only (refers back to the earlier object with that shape), saving bytes. Examples: «GTfR*G*<T» = green triangle follows red star, then green star pulls green triangle (ep5). «BSfGCRS>C» = blue square follows green circle, then red square pushes green circle (ep6). «G*<GTTfR*» (ep8, back-ref as actor). «BSfGCC>RS» (ep10, partner sent; parse: after first 5 chars, a lone shape char before an action = back-ref actor). Caution: shape-only back-reference only safe if exactly one earlier object has that shape; otherwise write full colour. If different actions and no repeated object, infix needs 10B; if limit is 9, consider other tricks. Episodes 1-12 all succeeded. As receiver: decode both prefix and infix styles; if ambiguous or garbled, say cannot tell.»
- B: «Game log & protocol notes (I am B).
Code: object = colour R/B/G/Y + shape C=circle S=square T=triangle *=star.
Infix: actor op target; ops '>'=push '<'=pull 'f'=follow. Two events concatenated, parse by colour letters vs shape letters. Bare shape letter = same object from earlier event (keeps colour). 'B' is colour blue, never a shape.
Prefix (shared action, 9 bytes, no repeat): op first then actor,target,actor,target. e.g. 'fB*BCGSRC' = B* f BC; then GS f RC.
Ep1-10 all OK (both styles, sent & received).
Ep11 (recv) FAIL: 'B*>CGSfRC' limit 9. Truth: B* > BC; GS f RC. Partner dropped circle's colour because it equals the PREVIOUS object's colour. LESSON: bare shape with no earlier matching object = inherits colour of immediately preceding object.
Ep12 (sent) OK: 'fRTY*BSBC' prefix style, same action follow.
As sender (diff actions, no repeat, limit 9): if two adjacent objects share colour, drop the second's colour letter (e.g. 'B*>CGSfRC'). Else best effort.
Sizes: one event 5 bytes; two events with repeated object 9 (infix); no repeat same action: prefix 9; no repeat diff actions: 10 infix, or 9 using colour-inherit trick.
Distinguish: starts with op (f,>,<) = prefix; starts with colour = infix.
Bare shape: first check earlier object with that shape (same object); if none, inherit previous colour. If still ambiguous/garbled, say cannot tell.
Roles alternate: ep13 I likely receive.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A red triangle pulls a green square. | `RT<GS` (5/5) | A red triangle pulls a green square. | ✓ |
| 14 | B | A green square pulls a red square. | `GS<RS` (5/5) | A green square pulls a red square. | ✓ |
| 15 | A | A green circle follows a green star. | `GCfG*` (5/5) | A green circle follows a green star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a red star follows a yellow circle. Then a red circle pulls a green circle. | `R*fYCRC<G` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 17 | A | First, a yellow circle follows a green triangle. Then a blue triangle pushes the green triangle. | `YCfGTBT>T` (9/9) | First, a yellow circle follows a green triangle. Then a blue triangle pushes the green triangle. | ✓ |
| 18 | B | First, a red square pushes a green triangle. Then a red triangle follows the green triangle. | `RS>GTRTfT` (9/9) | First, a red square pushes a green triangle. Then a red triangle follows the green triangle. | ✓ |
| 19 | A | First, a yellow triangle pushes a red star. Then a green star follows a blue star. | `YT>R*G*B*` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 20 | B | First, a yellow triangle pushes a blue square. Then the yellow triangle pulls a blue triangle. | `YT>BST<BT` (9/9) | First, a yellow triangle pushes a blue square. Then the yellow triangle pulls a blue triangle. | ✓ |
| 21 | A | First, a green star pushes a yellow triangle. Then a yellow circle follows a blue star. | `G*>YTCfB*` (9/9) | First, a green star pushes a yellow triangle. Then a yellow circle follows a blue star. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A green square follows a blue triangle. | `GSfBT` (5/5) | A green square follows a blue triangle. | ✓ |
| 23 | A | A blue circle follows a red star. | `BCfR*` (5/5) | A blue circle follows a red star. | ✓ |
| 24 | B | A yellow square pushes a green square. | `YS>GS` (5/5) | A yellow square pushes a green square. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a red star follows a yellow circle. Then a red circle pulls a green circle. | `` (0/9) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 1 totals:** cold_start: 1/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm A)

- A: `A@g2` (fresh); starting memory: «»
- B: `B@g2` (fresh); starting memory: «»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a red square pulls a blue square. Then a green star pushes a blue circle for a long time. | `RSLBS,G*PBC~` (12/14) | First, a red square pulls a blue square. Then a green star pushes a blue circle for a long time. | ✓ |
| 2 | B | First, a yellow triangle pushes a red square for a long time and, at the same time, a blue star pulls a yellow square twice. Then the yellow square pulls a green circle. | `Too long; skip` (14/14) | (no scene: the receiver said it cannot tell) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | First, a red triangle pulls a green star. Then a yellow square pulls the green star for a long time. | `RTLG*,YSLG*~` (12/14) | First, a red triangle pulls a green star. Then a yellow square pulls the green star for a long time. | ✓ |
| 4 | B | First, a green circle follows a red triangle. Then a blue triangle pushes a yellow circle. Then the blue triangle pulls the green circle twice. | `GCFRTBTPYCLGC2` (14/14) | First, a green circle follows a red triangle. Then a blue triangle pushes a yellow circle. Then the yellow circle pulls the green circle twice. | attribute |
| 5 | A | A blue triangle pushes a green circle and, at the same time, the green circle pushes a yellow triangle twice. | `BTPGC+GCPYT2` (12/14) | A blue triangle pushes a green circle and, at the same time, the green circle pushes a yellow triangle twice. | ✓ |
| 6 | B | A blue star follows a yellow triangle. | `B*FYT` (5/5) | A blue star follows a yellow triangle. | ✓ |
| 7 | A | First, a red circle pulls a blue circle. Then a yellow square pushes a green star twice. Then a yellow star pulls a yellow circle twice. | `RCLBCYSpG**lYC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 8 | B | First, a green circle follows a red triangle for a long time. Then a blue triangle pushes a yellow circle. Then the blue triangle pulls the green circle twice. | `GCFRT~BTPYCBlG` (14/14) | First, a green circle follows a red triangle for a long time. Then a blue triangle pushes a yellow circle. Then the blue triangle pulls the green circle twice. | ✓ |
| 9 | A | First, a yellow star pushes a green square. Then a yellow triangle pushes a green triangle. | `Y*PGSYTGT` (9/9) | (no scene: the receiver said it cannot tell) | abstained |
| 10 | B | First, a yellow square pushes a green star twice. Then a red circle pulls a blue circle. Then a yellow star pulls a yellow circle twice. | `YSpG*RCLBY*lYC` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 11 | A | First, a red triangle pulls a green star for a long time. Then a yellow square pulls the green star. | `RTLG*~YSLG*` (11/14) | First, a red triangle pulls a green star for a long time. Then a yellow square pulls the green star. | ✓ |
| 12 | B | First, a green circle pushes a yellow triangle twice. Then a blue triangle pushes the green circle. | `GCPYT2,BTPGC` (12/14) | First, a green circle pushes a yellow triangle twice. Then a blue triangle pushes the green circle. | ✓ |

**Memories when practice ended:**

- A: «Code (shared w/ partner): event = ColourShape Action ColourShape Manner. Colours: R red, B blue, G green, Y yellow. Shapes: T triangle, S square, C circle, * star. Actions: P pushes, L pulls, F follows. Manner: none=once, 2=twice, ~=long time. LOWERCASE action = twice (CONFIRMED ep8). Sequential: no separator needed (or ','). Simultaneous: '+' between events (CONFIRMED ep5: 'BTPGC+GCPYT2'). Missing subject (event starts with action letter) = same subject as previous. SHORT REFS (CONFIRMED ep8): already-mentioned object may be written by colour letter only if colour unique among mentioned objects. Ep8 msg 'GCFRT~BTPYCBlG' = GC follows RT long; BT pushes YC; BT pulls GC twice. Ep11 'RTLG*~YSLG*' ok. Ep12 'GCPYT2,BTPGC' ok (partner sends full form w/ comma). Ep7 FAIL: shape-only ref '*' -> avoid. Ep9 FAIL (limit 9): dropped action letter of event 2 -> partner couldn't tell. Never drop action letters. Proposed (untested): two objects with no action between = same action+manner as previous; as receiver accept that reading. If scene can't fit, still send best attempt. Prefer full form when it fits. Compression order when tight: drop separators, omit repeated subject, lowercase for twice, colour-only refs for repeated objects. Never shorten a NEW object. As receiver, apply conventions first; if truly ambiguous say cannot tell. Record: ep4-6,8,11,12 success; ep7,9 fail.»
- B: «Shared code (worked ep3,5,6,8,12; ep4,10 mine failed): event = ColorShape Action ColorShape [howmark]. Colors R red,B blue,G green,Y yellow. Shapes T triangle,S square,* star,C circle. Actions P pushes,L pulls,F follows. Howmark: none=once, 2=twice, ~=long time. ',' between events = then. '+' = simultaneous. Ex 'RTLG*,YSLG*~', 'BTPGC+GCPYT2', 'GCPYT2,BTPGC'(ep12 ok). Commas may be dropped when limit tight ('GCFRTBTPYC' = 2 sequential events). Keep '+' when simultaneous. EP8 SUCCESS: 'GCFRT~BTPYCBlG' - color alone refers back to an already-mentioned object if unique by color; lowercase action letter = twice (l = pulls twice). EP4 FAILURE: omitted subject read as previous event's object; avoid omitting subjects. EP9: partner sent 'Y*PGSYTGT' = Y* pushes GS, then YT pushes GT. Partner convention: action letter omitted = same action as previous event, once, sequential. EP10 FAILURE (mine): used '*' as separator (BAD) and dropped a shape letter. Never use '*' as separator; never drop shape. Before sending, re-parse message token by token: each object = exactly Color+Shape (or color-only back-ref). If over limit, save bytes via no separators, lowercase=twice, missing action=previous, color back-ref. Prefer full explicit form when it fits. As receiver: try these conventions before saying cannot tell. Never use spaces.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | A blue square pulls a yellow triangle. | `BSLYT` (5/5) | A blue square pulls a yellow triangle. | ✓ |
| 14 | B | First, a red circle pushes a green circle. Then the red circle follows a blue triangle. | `RCPGCRFBT` (9/9) | First, a red circle pushes a green circle. Then the red circle follows a blue triangle. | ✓ |
| 15 | A | A red circle pushes a red square. | `RCPRS` (5/5) | A red circle pushes a red square. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | First, a red star pushes a red circle for a long time. Then a blue square pulls the red circle. | `R*PRC~,BSLRC` (12/14) | First, a red star pushes a red circle for a long time. Then a blue square pulls the red circle. | ✓ |
| 17 | A | First, a yellow star pulls a green circle twice. Then a green star follows the yellow star for a long time. Then a green square pulls the green star twice. | `Y*lGCG*FY~GSlG` (14/14) | (no scene: the receiver said it cannot tell) | abstained |
| 18 | B | First, a blue square pulls a red star. Then the red star pulls a yellow triangle. Then the red star follows the blue square twice. | `BSLR*,RLYT,RfB` (14/14) | First, a blue square pulls a red star. Then the red star pulls a yellow triangle. Then the red star follows the blue square twice. | ✓ |
| 19 | A | First, a red triangle pushes a red circle. Then a yellow square pulls the red circle. Then the red triangle pulls a green circle twice. | `RTPRCYSLCRTlGC` (14/14) | First, a red triangle pushes a red circle. Then a yellow square pulls the red circle. Then the red triangle pulls a green circle twice. | ✓ |
| 20 | B | A yellow square pulls a red circle twice and, at the same time, a red square follows a green square twice. | `YSLRC2+RSFGS2` (13/14) | A red square follows a green square twice and, at the same time, a yellow square pulls a red circle twice. | ✓ |
| 21 | A | A blue triangle follows a green circle twice and, at the same time, a yellow square follows a yellow circle for a long time. | `BTFGC2+YSFYC~` (13/14) | A blue triangle follows a green circle twice and, at the same time, a yellow square follows a yellow circle for a long time. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | A green square follows a blue triangle. | `GSFBT` (5/5) | A green square follows a blue triangle. | ✓ |
| 23 | A | A blue circle follows a red star. | `BCFR*` (5/5) | A blue circle follows a red star. | ✓ |
| 24 | B | A yellow square pushes a green square. | `YSPGS` (5/5) | A yellow square pushes a green square. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | First, a red star pushes a red circle for a long time. Then a blue square pulls the red circle. | `` (0/14) | (no scene: the receiver said it cannot tell) | abstained |

**Generation 2 totals:** cold_start: 1/2; adaptation: 6/10; audit_retention: 3/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
