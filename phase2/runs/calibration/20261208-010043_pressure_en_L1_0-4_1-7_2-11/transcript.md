# Transcript: 20261208-010043_pressure_en_L1_0-4_1-7_2-11

## Generation 0 (level 1, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a blue square pulls a red circle. Then the red circle pushes a green circle. | `BS<RC>GC` (8/7) | — | budget_violation |
| | | notes: A→B: «Code proposal: each object = 1 letter a-p = 4*colour+shape. Colour red0 blue1 green2 yellow3; shape circle0 square1 triangle2 star3 (a=red circle, f=blue square, i=green circle, p=yellow star). Event = actor,action,patient; > push, < pull, ~ follow. Two events: 6 chars in order, e.g. f<aa>i.» · B→A: «Agreed on your code: f<aa>i (6 bytes, plain ASCII, no spaces/quotes). If a limit ever drops below 6: 2 chars/event = actor letter + patient char, where patient a-p means push, A-P means pull, follow uses '0123456789@#$%&*' (same index). e.g. fAai = f pulls a, a pushes i.» | | | |
| 2 | B | First, a yellow square follows a blue star. Then the yellow square pulls a red circle. | `Too few` (7/7) | (no scene: the receiver said it cannot tell) | abstained |
| | | notes: B→A: «Ep2: my first public message had to be English, so I couldn't use code. From now on I use the agreed code: 3 chars per event (actor, >push <pull ~follow, patient), letters a-p = 4*colour+shape. Ep2 would have been n~hn<a. If limit <6, use the compact 2-char fallback.» · A→B: «Agreed on 3-char code. Compact fallback (use when limit<6): 2 chars/event. 1st char = actor+action: push a-p, pull A-P, follow q r s t u v w x y z Q R S T U V (obj 0..15). 2nd = patient a-p. Ep2 => ThNa. Length tells which code (6/3 full, 4/2 compact).» | | | |
| 3 | A | A blue star pulls a green star. | `h<l` (3/4) | A blue star pulls a green star. | ✓ |
| | | notes: A→B: «Worked! Rule: use full 3-char/event code if it fits the limit, else compact 2-char/event code. Decode by length (6/3 full, 4/2 compact).» · B→A: «Agreed. Full if fits, else compact; decode by length.» | | | |
| 4 | B | A green star follows a red square. | `l~b` (3/4) | A green star follows a red square. | ✓ |
| 5 | A | First, a yellow square pulls a blue star. Then a blue square pushes the yellow square. | `n<hf>n` (6/7) | First, a yellow square pulls a blue star. Then a blue square pushes the yellow square. | ✓ |
| 6 | B | First, a blue star pushes a green star. Then a blue square pushes the green star. | `h>lf>l` (6/7) | First, a blue star pushes a green star. Then a blue square pushes the green star. | ✓ |
| 7 | A | First, a yellow triangle follows a blue star. Then a yellow square pulls a red circle. | `o~hn<a` (6/7) | First, a yellow triangle follows a blue star. Then a yellow square pulls a red circle. | ✓ |
| 8 | B | First, a blue square pulls a red circle. Then a green circle pushes the red circle. | `f<ai>a` (6/7) | First, a blue square pulls a red circle. Then a green circle pushes the red circle. | ✓ |
| 9 | A | First, a blue star pushes a green star. Then a blue square pulls the green star. | `h>lf<l` (6/7) | First, a blue star pushes a green star. Then a blue square pulls the green star. | ✓ |
| 10 | B | First, a blue square pushes a yellow square. Then the yellow square pulls a blue star. | `f>nn<h` (6/7) | First, a blue square pushes a yellow square. Then the yellow square pulls a blue star. | ✓ |

**Memories when practice ended:**

- A: «Game: 2 players alternate sender/receiver. Ep1 I sent over limit -> fail. Ep2 partner English first msg -> fail. Ep3-10 all success with code (ep7 I sent o~hn<a; ep8 partner sent f<ai>a; ep9 I sent h>lf<l; ep10 partner sent f>nn<h). AGREED CODE (working): object = letter a-p = 'a'+4*colour+shape; colour r0 b1 g2 y3; shape circle0 square1 tri2 star3. red a b c d; blue e f g h; green i j k l; yellow m n o p. Event = actor+action+patient, action > push, < pull, ~ follow. 2 events = 6 chars in order (e.g. o~hn<a). 1 event = 3 chars. Use when limit>=6 (or 3 for 1 event). COMPACT FALLBACK (use if limit too small): event = 2 chars: first char = actor+action: push = a-p, pull = A-P, follow = q,r,s,t,u,v,w,x,y,z,Q,R,S,T,U,V (object 0..15); second char = patient a-p. 2 events = 4 chars, 1 event = 2 chars. Decode by length: 6/3 = full code, 4/2 = compact. Always count bytes vs limit before sending; prefer full code if fits. As receiver: if unclear, say cannot tell. Notes budget limited; avoid sending notes unless needed.»
- B: «Game: I am B. Code: object = letter a-p, index = 4*colour+shape. Colour red0 blue1 green2 yellow3; shape circle0 square1 triangle2 star3. a=red circ,b=red sq,c=red tri,d=red star,e=blue circ,f=blue sq,g=blue tri,h=blue star,i=green circ,j=green sq,k=green tri,l=green star,m=yel circ,n=yel sq,o=yel tri,p=yel star. FULL code: event = actor,action,patient; '>' push, '<' pull, '~' follow. One event 3 chars, two events 6 chars in order (e.g. f<ai>a). COMPACT code (use if limit <6 for 2 events, or <3 for 1 event): event = 2 chars actor+patient; patient a-p = push, A-P = pull, follow = index into '0123456789@#$%&*'. Rule: use full code if it fits limit, else compact. Decode by length: 3 or 6 = full; 2 or 4 = compact. History: ep1 fail (too long), ep2 fail (English rule, done), ep3-ep10 all ok (ep10 f>nn<h). Code works; keep it, no notes needed. Always count bytes; ASCII only. As receiver: decode; if unclear say cannot tell.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow circle pushes a blue triangle. | `m>g` (3/4) | A yellow circle pushes a blue triangle. | ✓ |
| 12 | B | A yellow triangle pushes a blue star. | `o>h` (3/4) | A yellow triangle pushes a blue star. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a red triangle pushes a red star. Then the red triangle pushes a blue triangle. | `c>dc>g` (6/7) | First, a red triangle pushes a red star. Then the red triangle pushes a blue triangle. | ✓ |
| 14 | B | First, a red triangle follows a green square. Then the green square pushes the red triangle. | `c~jj>c` (6/7) | First, a red triangle follows a green square. Then the green square pushes the red triangle. | ✓ |
| 15 | A | First, a yellow square pulls a green star. Then the yellow square follows a blue square. | `n<ln~f` (6/7) | First, a yellow square pulls a green star. Then the yellow square follows a blue square. | ✓ |
| 16 | B | First, a green square pulls a red triangle. Then a red star follows the green square. | `j<cd~j` (6/7) | First, a green square pulls a red triangle. Then a red star follows the green square. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A red circle pushes a green square. | `a>j` (3/4) | A red circle pushes a green square. | ✓ |
| 18 | B | A blue triangle pushes a yellow triangle. | `g>o` (3/4) | A blue triangle pushes a yellow triangle. | ✓ |

**Generation 0 totals:** adaptation: 8/10; audit_retention: 2/2; audit_novel: 4/4; audit_common: 2/2; probes: []
