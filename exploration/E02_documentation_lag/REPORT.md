# E02: does language evolution outpace documentation?

**Verdict: pilot signal met in both communities.** An outside observer given the packet the G2 players actually
inherited decoded **0/4 and 2/5** of the level-2 messages. Given a packet the same fixed coach wrote from G2's own
practice records, it decoded **4/4 and 4/5**. Base messages were decodable either way. Cost: $0.89 of $4,
including the two p1 proposals.

## 1. What it builds on, and the question

- **Phase 2's observer:** with the packet, G0 messages 16/16 but G2 messages 3/16.
- **Reader-1 annotation:** the packet described the G2 devices "yes" in 8 of 32 items.
- **The open question:** is the drop caused by stale documentation, or by harder scenes?

## 2. What was run

- **Observer:** Opus, never part of the game, with Phase 2E's observer prompt. One fresh call per message; it may
  answer "cannot tell".
- **Test messages:** per community, the 8 actual G2 audit messages that the community's own receiver had decoded
  exactly:
  - C1: 4 level-2, 1 level-1, 3 level-0;
  - C2: 5 level-2, 3 level-0.
  - None appears in the G2 history or the inherited packet.
- **Arms:**

| Arm | Observer receives | Context bytes (max) C1 / C2 |
|---|---|---|
| A | Message only | 185 / 185 |
| B | + the packet the G2 newcomer inherited ("stale"; written after G1 in C1, after G0 in C2) | 1,718 / 1,472 |
| C | + an updated packet: the original controller's M0 `propose()` at the end of G2, from G2's cold-start and practice records only (generated before any test call) | 1,748 / 1,758 |
| D | + G2's 12 cold-start and practice records (scene, message, outcome) | 2,156 / 2,277 |

- **Deviation D1:** C1's first proposal was over the cap (1,546 B after the controller's retry), so C1's arm C uses
  the second proposal from the same procedure (`design/deviations.json`).
- **Run:** `runs/20261210-005022_e02_observer`.

## 3. Results

| | A message only | B stale packet | **C updated packet** | D G2 records |
|---|---|---|---|---|
| C1, level 2 | 1/4 | **0/4** | **4/4** | 4/4 |
| C1, levels 0–1 | 0/4 | 4/4 | 4/4 | 4/4 |
| C2, level 2 | 1/5 | **2/5** | **4/5** | 3/5 (1 wrong) |
| C2, level 0 | 0/3 | 3/3 | 3/3 | 3/3 |
| Total | 2/16 | 9/16 | **15/16** | 14/16 |

- Every failure in A, B and C was an abstention ("cannot tell"), never a wrong scene.
- The single wrong answer is D's, reading `BQ<RSRS<YT~BQ2` from raw records.

## 4. What happened (item by item)

**C1** (`BCPPPBS&RXLLRT`, `BCLYT1FFBT`, `RTLGT1LLRC`, `BSLLLBCGSP2`)
- In G2 the community added:
  - a doubled action letter = twice (`LL`);
  - a tripled one = for a long time (`PPP`);
  - `&` = at the same time;
  - digit back-references inside three-event messages.
- The stale packet, written after G1, describes only 5-letter events, two-event concatenation and digits 1/2. The
  observer with it abstained on all four level-2 messages.
- The updated packet states exactly these devices: *"Frequency in action letter: P once, PP twice, PPP for a long
  time … '&' between two blocks = at the same time."* With it, the observer decoded 4/4.

**C2**
- The community selector had kept a **G0-level** packet: it describes only single 5-character events. "Partner B
  already knows this code" is addressed to the player who had already left.
- With it, the observer still decoded `RS>RC∞ BQ<RC` and `BT~GC2+YQ~YCL`: `∞`, `2` and `+` are guessable.
- It could not decode `BQ<RSRS<YT~BQ2` or `YQ<RC2+RQ~GQ2`.
- The updated packet documents the manner slot ("none=once, 2=twice, L=long (B also reads the 3-byte infinity
  sign)"), `+` for simultaneity and three compression shortcuts. With it: 4/5.
- **`RT>RCYQ<"RTGC2` failed in every arm.** It uses a `"` (ditto) that appears once in the G2 practice records and
  in no packet. Only the original partner decoded it.

**Audit of what the update changed:**
- In both communities it **adds new mappings** (C1: 4 devices; C2: manner, simultaneity, 3 shortcuts) and
  **removes stale bookkeeping** ("Partner B already knows").
- It is a substantive update, not a rewording.

## 5. Alternative explanations and limits

- **The test messages were chosen as items the original receiver decoded.** They are interpretable for an insider;
  the observer is an outsider.
- **The updated packet was written from records of the same G2 language,** but not from these messages: no test
  message or answer is in the coach's context, which the tests verify.
- **D is not a matched intervention:** it is longer and unedited.
- **The context-length difference between B and C is small** (30 B and 286 B), so length does not explain the gain.
- **Small samples:** 9 level-2 messages in total, one observer model, two communities. A single message (`"`)
  shows that even a current packet lags behind a convention used only once.

## 6. Recommendation: **replicate, then extend**

- The effect is large and in the predicted direction in both communities.
- **Next:** test *maintained* documentation in a live lineage (the coach writes a packet every block and the
  selector can choose the current one), together with the stale-packet collapse seen in the Haiku 3X G3.
- That connects E02 to E03 and to the selection problem in E07.
