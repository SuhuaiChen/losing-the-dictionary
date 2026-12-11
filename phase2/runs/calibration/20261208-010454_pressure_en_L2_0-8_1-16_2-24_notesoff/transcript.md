# Transcript: 20261208-010454_pressure_en_L2_0-8_1-16_2-24_notesoff

## Generation 0 (level 2, arm A)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | `R* push Y* lng&YC fol YT` (24/24) | A red star pushes a yellow star for a long time and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| 2 | B | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | `Y* fol GS 2x, Y* push RT` (24/24) | First, a yellow star follows a green square twice. Then the yellow star pushes a red triangle. | ✓ |
| 3 | A | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | `YTplB*2x,Y*foGTlg,R*plGT` (24/24) | First, a yellow triangle pulls a blue star twice. Then a yellow star follows a green triangle for a long time. Then a red star pulls the green triangle. | ✓ |
| 4 | B | A yellow triangle pulls a green triangle. | `YTplGT` (6/8) | A yellow triangle pulls a green triangle. | ✓ |
| 5 | A | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | `BSplGS,GSpsGT,GSpsYT2x` (22/24) | First, a blue square pulls a green square. Then the green square pushes a green triangle. Then the green square pushes a yellow triangle twice. | ✓ |
| 6 | B | A yellow circle follows a yellow triangle and, at the same time, a red star pushes a yellow star twice. | `YCfoYT&R*psY*2x` (15/24) | A red star pushes a yellow star twice and, at the same time, a yellow circle follows a yellow triangle. | ✓ |
| 7 | A | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | `Y*foGS,Y*psRT2x` (15/24) | First, a yellow star follows a green square. Then the yellow star pushes a red triangle twice. | ✓ |
| 8 | B | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | `Y*foGTlg,YTplB*2x,R*plGT` (24/24) | First, a yellow star follows a green triangle for a long time. Then a yellow triangle pulls a blue star twice. Then a red star pulls the green triangle. | ✓ |
| 9 | A | First, a red square follows a green square. Then a red star pulls the green square. | `RSfoGS,R*plGS` (13/16) | First, a red square follows a green square. Then a red star pulls the green square. | ✓ |
| 10 | B | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | `BSplGS,GSpsGT&GSpsYT2x` (22/24) | First, a blue square pulls a green square. Then the green square pushes a green triangle and, at the same time, the green square pushes a yellow triangle twice. | ✓ |

**Memories when practice ended:**

- A: «Game notes (I am A). Roles alternate; odd eps I send, even I receive. Limits so far: 24,24,24,8,24,24,24,24,16,24 bytes (ep4 limit 8, ep9 16). Tight limits possible.
Ep1 (sent, ok): «R* push Y* lng&YC fol YT».
Ep3 (sent, ok 24/24): «YTplB*2x,Y*foGTlg,R*plGT».
Ep4 (recv, ok): «YTplGT» (6/8).
Ep5 (sent, ok): «BSplGS,GSpsGT,GSpsYT2x».
Ep6 (recv, ok): «YCfoYT&R*psY*2x».
Ep7 (sent, ok): «Y*foGS,Y*psRT2x».
Ep8 (recv, ok 24/24): «Y*foGTlg,YTplB*2x,R*plGT».
Ep9 (sent, ok 13/16): «RSfoGS,R*plGS».
Ep10 (recv, ok 22/24): «BSplGS,GSpsGT&GSpsYT2x».
Shared code (confirmed, both use it): object = colour R/B/G/Y + shape C circle,S square,T triangle,* star. Actions: pl=pull, fo=follow, ps=push. Manner after event: lg=long, 2x=twice, none=once. Order: ','=then, '&'=simultaneous. No spaces.
Format: ActorActionTargetManner e.g. YTplB*2x. Repeated objects rewritten in full. Ambiguous msg -> say cannot tell.
If tighter needed: '2x'->'2', 'lg'->'~' (untested; each saves 1 byte). 3 events all with manner = 26 bytes > 24: then use '2'/'~'. Keep 2-letter actions to avoid push/pull ambiguity; 1-letter actions only as last resort.»
- B: «Game notes (I am B). Roles alternate: odd eps I receive, even eps I send.
Shared code (works, eps 1-10 all success):
- Colours R,B,G,Y. Shapes C=circle,S=square,T=triangle,*=star. Object=colour+shape e.g. 'Y*','GS'.
- Format: actor action target duration.
- Spaced style actions: push, pull, fol. Durations: once unmarked; '2x' twice; 'lng' long.
- ',' = then; '&' = same time.
Compact style (preferred): no spaces. Action codes: ps (or pu)=push, pl=pull, fo=follows; durations: 2x twice, lg long, none once. Event = 6 bytes (+2 if duration), separators 1 byte.
Ep1 (partner): 'R* push Y* lng&YC fol YT' ok.
Ep2 (me): 'Y* fol GS 2x, Y* push RT' ok.
Ep3 (partner): 'YTplB*2x,Y*foGTlg,R*plGT' ok.
Ep4 (me, limit 8): 'YTplGT' ok.
Ep5 (partner, limit 24): 'BSplGS,GSpsGT,GSpsYT2x' ok.
Ep6 (me, limit 24): 'YCfoYT&R*psY*2x' ok. '&' events order-free for receiver.
Ep7 (partner, limit 24): 'Y*foGS,Y*psRT2x' ok.
Ep8 (me, limit 24): 'Y*foGTlg,YTplB*2x,R*plGT' ok (exactly 24).
Ep9 (partner, limit 16): 'RSfoGS,R*plGS' ok.
Ep10 (me, limit 24): 'BSplGS,GSpsGT&GSpsYT2x' ok (22). Mixed ',' and '&' fine: '&' binds the adjacent events.
Limits vary per episode (8-24 seen); always count bytes. Max 3 events compact w/ all durations = 26 bytes; if limit tighter, abbreviate: drop 'x' in 2x -> '2', 'lg'->'L' (untested; as receiver interpret these that way too).
Receiver rule: if ambiguous, say cannot tell.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 11 | A | A yellow triangle follows a red star. | `YTfoR*` (6/8) | A yellow triangle follows a red star. | ✓ |
| 12 | B | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | `BCfoYT,GTplBC` (13/16) | First, a blue circle follows a yellow triangle. Then a green triangle pulls the blue circle. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | `YTfoYS2x,R*plYT,YTpsG*2x` (24/24) | First, a yellow triangle follows a yellow square twice. Then a red star pulls the yellow triangle. Then the yellow triangle pushes a green star twice. | ✓ |
| 14 | B | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | `B*foRT&RSfoRT2x,RSplRT` (22/24) | First, a blue star follows a red triangle and, at the same time, a red square follows the red triangle twice. Then the red square pulls the red triangle. | ✓ |
| 15 | A | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | `GSfoY*lg,R*plY*` (15/24) | First, a green square follows a yellow star for a long time. Then a red star pulls the yellow star. | ✓ |
| 16 | B | First, a red circle follows a red square twice. Then the red square pushes a green circle. | `RCfoRS2x,RSpsGC` (15/24) | First, a red circle follows a red square twice. Then the red square pushes a green circle. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 17 | A | A blue star pulls a yellow triangle. | `B*plYT` (6/8) | A blue star pulls a yellow triangle. | ✓ |
| 18 | B | A blue star pushes a green star. | `B*psG*` (6/8) | A blue star pushes a green star. | ✓ |

**Generation 0 totals:** adaptation: 10/10; audit_retention: 2/2; audit_novel: 4/4; audit_common: 2/2; probes: []
