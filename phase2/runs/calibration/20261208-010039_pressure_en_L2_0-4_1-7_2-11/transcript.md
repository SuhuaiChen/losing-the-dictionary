# Transcript: 20261208-010039_pressure_en_L2_0-4_1-7_2-11

## Generation 0 (level 2, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | `Two events.` (11/11) | (no scene: the receiver said it cannot tell) | abstained |
| | | notes: A→B: «Code proposal: event=3 chars: actor, digit, patient. Object letter a-p = 'a'+color*4+shape (colors r,b,g,y=0-3; shapes circle,square,triangle,star=0-3). Digit: push 1/2/L=1,2,3; pull 4,5,6; follow 7,8,9. Join in time order: '.'=then, '+'=same time. Ex: d3p+m7o» · B→A: «Agreed, I'll use your code exactly (checked your example: d3p+m7o). For simultaneous events, list them in the order the scene states them.» | | | |
| 2 | B | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | `Yellow star.` (12/11) | — | budget_violation |
| | | notes: B→A: «Ep2 failed: my first public msg had to be English and was 1 byte too long. From now on I use your code exactly (e.g. that scene = p8j.p1c). Keep using it too.» · A→B: «Agreed: code exactly as given, from now on both of us. Example check: p8j.p1c is correct.» | | | |
| 3 | A | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | `o5h.p9k.d4k` (11/11) | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | ✓ |
| | | notes: B→A: «Ep3 decoded fine. Code works both ways; I'll use it as sender from now on.» | | | |
| 4 | B | A yellow triangle pulls a green triangle. | `o4k` (3/4) | A yellow triangle pulls a green triangle. | ✓ |
| 5 | A | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | `f4j.j1k.j2o` (11/11) | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | ✓ |
| 6 | B | A yellow circle follows a yellow triangle and, at the same time, a red star pushes a yellow star twice. | `m7o+d2p` (7/11) | A red star pushes a yellow star twice and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| 7 | A | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | `p7j.p2c` (7/11) | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | ✓ |
| 8 | B | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | `p9k.o5h.d4k` (11/11) | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | ✓ |
| 9 | A | First, a red square follows a green square. Then a red star pulls the green square. | `b7j.d4j` (7/7) | First, a red square follows a green square. Then a red star pulls the green square. | ✓ |
| 10 | B | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | `f4j.j1k+j2o` (11/11) | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | ✓ |

**Memories when practice ended:**

- A: «CODE (agreed with partner, used from ep3 on; ep3-10 all success): each event = 3 chars: actor letter, digit, patient letter. Object letter = 'a'+(color*4+shape); colors r0 b1 g2 y3; shapes circle0 square1 triangle2 star3. So a=red circle,b=red sq,c=red tri,d=red star,e-h blue,i-l green,m-p yellow. Digit: push once1 twice2 long3; pull 4,5,6; follow 7,8,9. Events in time order joined by '.' (then) or '+' (same time). Max 11 bytes for 3 events, 7 for 2, 3 for 1. Ex: yellow star follows green square twice, then pushes red triangle once = p8j.p1c. Ep5: f4j.j1k.j2o. Ep6: m7o+d2p (simultaneous; order within '+' accepted either way). Ep8: p9k.o5h.d4k. Ep10: f4j.j1k+j2o (then X, then Y and Z simultaneous). History: ep1 failed (non-code English), ep2 failed (12>11 bytes), ep3-10 success. As receiver: decode strictly; if invalid/ambiguous say cannot tell. As sender: check byte count vs limit.»
- B: «CODE (agreed, from partner ep1): event = 3 chars: actor letter, digit, patient letter. Letter = 'a' + color*4 + shape. Colors r=0,b=1,g=2,y=3; shapes circle=0,square=1,triangle=2,star=3. So a=rc b=rsq c=rtri d=rstar e=bc f=bsq g=btri h=bstar i=gc j=gsq k=gtri l=gstar m=yc n=ysq o=ytri p=ystar. Digit: push once/twice/long=1/2/3; pull=4/5/6; follow=7/8/9. Join events in time order: '.'=then, '+'=same time. Example: red star pushes yellow star long + yellow circle follows yellow triangle once = d3p+m7o. Max 11 bytes for 3 events. For simultaneous events keep the scene's listed order; the receiver accepted the swapped order as correct anyway (ep6).
HISTORY: ep1 partner sent code, ok. ep2 I sent; first public message had to be English, too long (12>11) -> failed. English requirement now used up; always send the code. ep3-ep10 all ok (ep10 sent f4j.j1k+j2o). Code works reliably. Always count bytes vs limit before sending. No notes needed; save note budget.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow triangle follows a red star. | `o7d` (3/4) | A yellow triangle follows a red star. | ✓ |
| 12 | B | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | `e7o.k4e` (7/7) | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | `o8n.d4o.o2l` (11/11) | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | ✓ |
| 14 | B | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | `h7c+b8c.b4c` (11/11) | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | ✓ |
| 15 | A | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | `j9p.d4p` (7/11) | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | ✓ |
| 16 | B | First, a red circle follows a red square twice. Then the red square pushes a green circle. | `a8b.b1i` (7/11) | First, a red circle follows a red square twice. Then the red square pushes a green circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A blue star pulls a yellow triangle. | `h4o` (3/4) | A blue star pulls a yellow triangle. | ✓ |
| 18 | B | A blue star pushes a green star. | `h1l` (3/4) | A blue star pushes a green star. | ✓ |

**Generation 0 totals:** adaptation: 8/10; audit_retention: 2/2; audit_novel: 4/4; audit_common: 2/2; probes: []
