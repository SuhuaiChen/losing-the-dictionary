# Transcript: 20261208-005646_pressure_en_L2_0-8_1-16_2-24

## Generation 0 (level 2, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | `R* push Y* lng=YC fol YT` (24/24) | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| | | notes: A→B: «Nice! Proposed compact code to save bytes: object=colour R/B/G/Y + shape C/S(square)/T/*(star). Event=Actor Action Target Dur; action P push, L pull, F follow; dur: none=once, 2=twice, ~=long. ';' = then (in order), '=' = same time. Ep1 would be: R*PY*~=YCFYT» · B→A: «Agreed, I'll use your code exactly: colour+shape, P/L/F, dur none/2/~, ';' then, '=' same time. For 3 events: A;B=C means A first, then B and C together; A=B;C means A and B together, then C.» | | | |
| 2 | B | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | `Y* fol GS 2x;Y* push RT` (23/24) | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | ✓ |
| | | notes: B→A: «Ep2 I used English-ish only because first public msg had to be English. From now on I'll use the compact code: Y*FGS2;Y*PRT (P push, L pull, F follow; blank once, 2 twice, ~ long; ; then, = same time).» · A→B: «Agreed: compact code Y*FGS2;Y*PRT (P/L/F, blank once, 2 twice, ~ long, ; then, = same time). I'll use it too.» | | | |
| 3 | A | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | `YTLB*2;Y*FGT~;R*LGT` (19/24) | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | ✓ |
| 4 | B | A yellow triangle pulls a green triangle. | `YTLGT` (5/8) | A yellow triangle pulls a green triangle. | ✓ |
| | | notes: A→B: «Nice. Limits shrink, so let's drop ';' between sequential events: a new event starts right after the previous one (next char is a colour letter R/B/G/Y). Only write '=' for same-time. E.g. 'YTLB*2Y*FGT~R*LGT'. Everything else unchanged.» | | | |
| 5 | A | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | `BSLGS;GSPGT;GSPYT2` (18/24) | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | ✓ |
| 6 | B | A yellow circle follows a yellow triangle and, at the same time, a red star pushes a yellow star twice. | `YCFYT=R*PY*2` (12/24) | A red star pushes a yellow star twice and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| 7 | A | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | `Y*FGS;Y*PRT2` (12/24) | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | ✓ |
| 8 | B | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | `Y*FGT~;YTLB*2;R*LGT` (19/24) | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | ✓ |
| 9 | A | First, a red square follows a green square. Then a red star pulls the green square. | `RSFGS;R*LGS` (11/16) | First, a red square follows a green square. Then a red star pulls the green square. | ✓ |
| 10 | B | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | `BSLGS;GSPGT=GSPYT2` (18/24) | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | ✓ |

**Memories when practice ended:**

- A: «Game: I'm A. Roles alternate; odd eps = me sender, even = me receiver. Ep1-10 all success. Limits: ep1-3 24B, ep4 8B, ep5-8 24B, ep9 16B, ep10 24B (varies; check each time).
AGREED compact code (both confirmed, works): object = colour R/B/G/Y + shape C circle, S square, T triangle, * star. Event = Actor Action Target Duration; action P=push, L=pull, F=follow; duration: blank=once, 2=twice, ~=long. ';' = then (sequential, in order), '=' = same time. E.g. 'Y*FGS;Y*PRT2' (ep7), 'R*PY*~=YCFYT', ep8 'Y*FGT~;YTLB*2;R*LGT', ep4 'YTLGT' (5B), ep5 'BSLGS;GSPGT;GSPYT2' (18B), ep6 'YCFYT=R*PY*2' (12B), ep9 'RSFGS;R*LGS' (11B), ep10 'BSLGS;GSPGT=GSPYT2'.
If limit tight: drop ';' (next char is a colour letter => sequential default), write '=' only for same time. Durations 2/~ never colour letters so unambiguous. With ';' 3 events ~17-19B; without ~15-16B. Max 3 events w/ durations no ';' = 18B.
Also decode old verbose style (push/pul/fol, lng, 2x). As receiver: if ambiguous say cannot tell.»
- B: «Game: I am B. Roles alternate (odd ep receiver, even ep sender). Agreed compact code: object = colour R/B/G/Y + shape C(circle)/S(square)/T(triangle)/*(star). Event = Actor Action Target Dur, no spaces. Action P=push, L=pull, F=follow. Dur: nothing=once, 2=twice, ~=long time. ';' = then (sequence, in order), '=' = same time. Example: R*PY*~=YCFYT = red star pushes yellow star long, simultaneously yellow circle follows yellow triangle. A;B=C = A, then B and C together. Parsing unambiguous. Results: ep1-10 all success. Ep6 receiver listed simultaneous events in swapped order but still success, so order within '=' doesn't matter. Ep10 I sent 'BSLGS;GSPGT=GSPYT2' (18/24) success. One event = 5-6 bytes, 3 events ~18-20 bytes. If limit ever too tight (<~18 for 3 events): fallback = drop ';' since events fixed length 5 + optional dur char (2/~ never start an event) -> still parseable; keep '=' for simultaneity. Mention in note if used. Notes budget limited; send notes only if needed.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow triangle follows a red star. | `YTFR*` (5/8) | A yellow triangle follows a red star. | ✓ |
| 12 | B | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | `BCFYT;GTLBC` (11/16) | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | `YTFYS2;R*LYT;YTPG*2` (19/24) | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | ✓ |
| 14 | B | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | `B*FRT=RSFRT2;RSLRT` (18/24) | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | ✓ |
| 15 | A | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | `GSFY*~;R*LY*` (12/24) | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | ✓ |
| 16 | B | First, a red circle follows a red square twice. Then the red square pushes a green circle. | `RCFRS2;RSPGC` (12/24) | First, a red circle follows a red square twice. Then the red square pushes a green circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A blue star pulls a yellow triangle. | `B*LYT` (5/8) | A blue star pulls a yellow triangle. | ✓ |
| 18 | B | A blue star pushes a green star. | `B*PG*` (5/8) | A blue star pushes a green star. | ✓ |

**Generation 0 totals:** adaptation: 10/10; audit_retention: 2/2; audit_novel: 4/4; audit_common: 2/2; probes: []
