# E10: Does incomplete inheritance cause grammatical change?

**Spend:** $5.65 of $10 (five arms, 69 Opus calls each). 0 provider refusals, 0 API errors, 1 memory rewrite
rejected over the 2,500-byte cap (S-N).

**Gate (frozen signal: "a pre-inventoried device substituted with mutual uptake in both stale arms while kept in
both updated arms"):** **met** for two devices, *for-a-long-time* and *simultaneous*, on one community and one block.
G2.2 was not run, so persistence beyond G2.1 is **untested**.

## Question and prior work

- **E03 (Batch 1):**
  - A newcomer given the stale G1-era packet, and who also sent first, introduced `x2`, `~` and `=`.
  - The survivor adopted them and banned doubled letters.
  - The practice arm kept `PP`, `PPP` and `&`.
  - Stale documentation and first-sender role were confounded.
- **E02:** an outside observer decoded 2/9 of the newest G2 messages with the stale packet and 8/9 with a current one.
- **Here:** a 2×2 of packet (current U vs stale S) × first sender (newcomer N vs survivor S), plus a no-replacement
  practice control P.
- **Shared conditions across all five arms:**
  - the same C1 end-of-G2 state and the same block seed as E03 (identical scenes);
  - 2 cold-start games, then 10 practice games with feedback and memory rewrites;
  - the frozen audit (3 retention, 6 novel level-2, 3 common, 1 missing-message probe);
  - a 14-byte budget and Opus in every role.

## What each agent actually started with (observation; this matters for interpretation)

The pre-play device inventory is in `../design/batch2_frozen.json`. Reading the actual prompts adds one thing the
inventory did not record: **the survivor's own end-of-G2 memory documents only part of the G2 code.**

| Device (G2 form) | Current packet (U) | Stale packet (S) | Survivor B's memory | Departed A's memory (P arm only) |
|---|---|---|---|---|
| twice = doubled action letter `PP` | yes | no | **yes** | yes |
| long time = tripled `PPP` | yes | no | **no** ("Long-time marker not yet seen; if sending, maybe tripled letter?") | yes |
| simultaneous = `&` | yes | no | **no** | yes |
| reuse digits 1/2 | yes | yes | yes | yes |

So in the S arms, **no living participant had `PPP` or `&` written down**. These conventions lived only in the
departed player's memory and in the coach's current packet. `PP` lived in the survivor's memory.

## Results

### Performance (observation)

| Arm | Cold start | Practice | Novel audit | Retention | Mean practice bytes | Cost |
|---|---|---|---|---|---|---|
| U-N | 2/2 | 10/10 | 3/6 | 3/3 | 10.8 | $1.07 |
| U-S | 2/2 | 10/10 | 3/6 | 3/3 | 10.8 | $1.08 |
| P | 2/2 | 10/10 | 3/6 | 3/3 | 11.1 | $1.08 |
| S-N | **1/2** | **9/10** | 3/6 | 3/3 | 12.4 | $1.22 |
| S-S | **1/2** | 10/10 | 3/6 | 3/3 | 11.9 | $1.20 |

- All arms fail the same three 3-event novel items, mostly messages with lowercase action letters
  (`BSPGT1pYC&2fGX`), a form none of the documentation defines. P fails them too, so this is a pre-existing limit
  of the G2 code, not an effect of transmission.
- The stale arms lost one cold-start game each and spent 1.1–1.6 more bytes per message. Otherwise communication
  did not collapse.

### Practice message sequences (observation)

✗ marks a failed game.

```
U-N  A:BXPPGCBCPYS B:BXLGXYSPPP2 A:GCPPBX&RSF2 B:RCFFBS&YXP2 A:YTPPGTBSLLL2 B:RXFBS A:BSLLLGTYTPP2 B:GCPPPBX&RSF2 ...
U-S  B:BXPPGCBCPYS A:BXLGXYSPPP2 B:GCPPBX&RSF2 A:RCFFBS&YXP2 B:YTPPGTBSLLL2 A:RXFBS B:BSLLLGTYTPP2 A:GCPPPBX&RSF2 ...
P    A:BXPPGCBCPYS B:BXLGX YSP2long A:GCPPBX&RSF2 B:RCFFBS&YXP2 A:YTPPGTBSLLL2 ... (rest identical to U-N)
S-N  A:BXPGC x2 BCPYS  B:BXLGXYSPPP2✗  A:GCPBX x2 =RSF2  B:RCFBS x2 =YXP2  A:YTPGTx2 BSL2 ~  B:RXFBS
     A:BSLGT ~ YTP2x2  B:GCPBX ~ =RSF2  A:YCFGSx2RTPYXx2  B:RTPYX2FGX  A:RCFBS =YXP2x2  B:YCFFGS =RTPPYX✗
S-S  B:BXPPGC BCPYS✗  A:BXLGXYSPGXlong  B:GCPPBX=RSFBX  A:RCFFBS=YXPBS  B:YTPPGTBSL2long  A:RXFBS
     B:BSLGTlongYTPP2  A:GCPBXlong=RSF2  B:YCFFGSRTPPYX  A:RTPYX2FGX  B:RCFBS=YXPPBS  A:YCFFGS=RTPPYX
```

- **U-N and U-S produced the same 24 messages in the same order** (practice and audit, apart from one audit
  message), whoever sent them.
- With the current packet, newcomer and survivor are interchangeable encoders: the language is fully shared from
  the first game.

### Device-by-arm inventory (opportunity-based, from `../analysis/e10_devices.py`)

Counts are G2-form uses over opportunities, per sender.

| Device | U-N | U-S | P | S-N | S-S |
|---|---|---|---|---|---|
| twice `PP` | A 8/9, B 2/3 | B 8/9, A 2/3 | A 8/9, B 2/3 | **A 0/9, B 0/3 → `x2`** | B 1/9, A 0/3 (doubled letters kept; see note) |
| long `PPP` | A 4/5, B 3/4 | B 4/5, A 3/4 | A 4/5, B 2/4 | **A 0/5, B 1/4 → `~`** | **A 0/4, B 0/5 → `long` / `lng`** |
| simultaneous `&` | A 3/3, B 3/5 | B 3/3, A 3/5 | A 3/3, B 3/5 | **0/3, 0/5 → `=`** | **0/5, 0/3 → `=`** |
| reuse digits | B 6/8, A 6/7 | A 6/8, B 6/7 | B 5/8, A 6/7 | B 3/8, **A 0/7** | **A 2/8, B 0/7** |

**Note on S-S twice.** The analysis script's "G2 form" for twice is the doubled letter *inside* an `&`-free
context; by a direct check, every S-S cold-start/practice message whose scene contains *twice* used a doubled action letter (8/8, both players; U-N 8/8; S-N 1/8, the failed ep12). The
script's 1/9 count reflects its `PP`-before-`&` pattern and undercounts. I report the hand count as primary; this
is a post hoc correction, flagged.

### Timelines of convention replacement (observation)

The diagram shows, per device, who first produced which form, and when the partner first produced the same form.

```
                 S-N (newcomer A sends first)                S-S (survivor B sends first)
twice     ep1 A "x2" (new) ── B decodes ✓                  ep1 B "PP" ✗ (A refuses; sees feedback)
          ep2 B "PPP" ✗ (A refuses)                        ep4 A "FF" ← adopts survivor's doubled letter
          ep4 B "x2" ← adopts newcomer's form               (doubled letters kept by both)
          ep12 B "FF/PP" again ✗ → B memory: "Do NOT use doubled action letter"
                                → A memory: "DOUBLED ACTION LETTER = TWICE ... Accept it!"
long      ep5 A "~" (new) ── ep8 B "~" ← adopts           ep2 A "long" (English word, new) ── ep5 B "long" ← adopts
                                                           audit: B "lng" (abbreviated) ✓
simult.   ep3 A "=" (new) ── ep4 B "=" ← adopts           ep3 B "=" (new) ── ep4 A "=" ← adopts
reuse     A drops digits; spells objects                   B drops digits at ep3 ("GCPPBX=RSFBX"), spells
                                                           objects; A keeps them 2/8
```

## Comparisons (observation, then interpretation)

1. **Documentation contrasts (S-N vs U-N; S-S vs U-S).**
   - *long* and *simultaneous* were replaced, with mutual uptake, in **both** stale arms. They were retained in
     **both** current arms and in P.
   - This is the frozen signal.
   - *Twice* was replaced only in S-N.
2. **Order contrasts.**
   - **Current packet (U-N vs U-S):** no order effect. The sequences are identical.
   - **Stale packet (S-N vs S-S):** the order decided *twice*. The first sender's form won: `x2` when the newcomer
     went first, `PP` when the survivor went first.
   - The order also decided *who* coined the substitutes: `~` came from the newcomer; `=` came from whichever
     player first met a simultaneous scene (A in S-N, **B** in S-S).
3. **P (practice control).**
   - The original pair kept every G2 device.
   - One one-off invention appeared: B's `BXLGX YSP2long` at ep2. A decoded it, but it was never repeated, and B
     adopted A's `PPP` afterwards.
   - Ordinary practice therefore produces occasional coinages, but **not** replacement of established devices.
4. **Replication of E03 (observation).**
   - S-N reproduces E03's transmission arm almost symbol for symbol:
     - E03: `BXPGCx2 BCPYS`, `GCPBXx2=RSF2`, `RCFBSx2=YXP2`, `YTPGTx2BSL2~`.
     - S-N: `BXPGC x2 BCPYS`, `GCPBX x2 =RSF2`, `RCFBS x2 =YXP2`, `YTPGTx2 BSL2 ~`.
   - In both, the survivor's `PPP` was refused, and the survivor later wrote a ban on doubled letters into memory.
   - The inputs were the same, so this shows the outcome is **stable under resampling**. It is not an independent
     replication.

### Interpretation

- **[interp] The mechanism is more specific than "a stale packet causes change."**
  - Devices that **no living participant had documented** (`PPP`, `&`) were reconstructed in both stale arms,
    whatever the order.
  - The device that **one participant held** (`PP` in the survivor's memory) survived or was replaced depending on
    who demonstrated a form first.
  - Linguistic change after a replacement looks like *reconstruction of conventions whose only record left with
    the departed player*, followed by *first-demonstration accommodation*.
  - This links E02 (the packet lags the language) to E03 (the newcomer invents) through a third fact: **the
    survivor's memory also lagged its own language.** It used `&`/`PPP` in G2 practice but did not write them
    down.
- **[interp] Accommodation is asymmetric within one failure.**
  - After the failed ep12 in S-N, the *sender* narrowed production ("Do NOT use doubled action letter"), while the
    *receiver* widened comprehension ("Accept it!").
  - Each agent's memory records the opposite lesson from the same event.
- **[interp] Some innovations are convergent.**
  - `=` for simultaneity was coined by the newcomer (S-N, E03) and by the survivor (S-S).
  - An English word for duration was coined by B in P and by A in S-S. In G2 the community had rejected this form
    ("words ... failed"); with the record of that failure absent, it became the S-S convention.
  - These look like default choices of the model under the 14-byte limit when no form is documented. This is
    plausible; we have no record of why the agents chose them.
- **Not supported:** that the new forms persist across generations (no G2.2), or that they are better or worse.
  Accuracy was essentially equal; the substitutes cost about one byte more.

## Confounds and limits

- **One community, one realisation per cell.** S-N and E03 share inputs and so are not independent.
- **Bundled stale condition.** The stale packet also:
  - lacks the event-3 description;
  - carries more sender advice;
  - has a slot mismatch: "Partner A already uses this code", given to newcomer A.
  - The finding that survivor memory was itself incomplete means "packet" and "what the community still holds"
    are not separable here.
- **Sampling variation is real.** Survivor B's byte-identical ep1 prompt produced `BXPPGCBCPYS` (U-S) and
  `BXPPGC BCPYS` (S-S, with a space, refused). The S-S trajectory therefore began with a sampling difference as
  well as the packet difference.
- **Analysis status.**
  - The device patterns were frozen before play. The `x2`, `~`, `=`, space and word labels follow the Batch 1
    post hoc list.
  - The hand count for S-S twice is post hoc.
  - I was the single reader.
- **Not run:** G2.2 and the observer assay, both by the frozen feasibility rule.

## Files

- `runs/20261210-160447_fork_C1/{U-N,U-S,P,S-N,S-S}/g3/events.jsonl` (all prompts and replies), `state_after.json`
  (final memories) and `fork.json`.
- `runs/.../e10_result.json`, `../analysis/e10_devices.py`.

**Proposed, not launched:** an independent replication on a second community (for example C2) with a matched
*omission-only* packet, the current packet minus one device line. This would separate "undocumented device" from
the rest of the stale bundle. Rough cost $5–6 (four arms × about $1.2 plus checks).
