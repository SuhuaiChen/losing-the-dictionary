# E03: does the language change when the world stays the same?

**Verdict: pilot signal met, in one matched pair (illustrative, not proof).**

With the meaning space and limits fixed at G2, the arm where **a newcomer replaced a player each block** swapped the
community's devices for twice, long and simultaneous within one block. The arm where **the same pair kept playing**
kept the original devices.

| Meaning | Original devices | New devices (transmission arm) |
|---|---|---|
| twice | `PP` | `x2` |
| for a long time | `PPP` | `~` |
| at the same time | `&` | `=` |

**How the change spread:**
- The new forms were invented by the newcomer and adopted by the surviving player.
- The coach then wrote them into the packet, which banned the old forms.
- The next newcomer used them from its first message.

Cost: $5.28 of $8 (two blocks per arm; the frozen block rule did not allow a third).

## 1. What it builds on, and the question

- **Phases 2–3:** conventions were inherited (retention 69/72), and devices for the same meaning varied between
  lineages.
- **Phase 2 cold start:** A 2/16, B 9/16, C 7/16.
- **The confound:** in the earlier lineages the world also grew every generation (more events, more bytes). Any change
  could be a response to new demands.
- **The question:** with no new demands, does *transmission* (replacing players) change the language more than
  continued use does?

## 2. What was run

- **Community:** C1 (2C B s201), frozen at the end of G2, chosen from the shared manifest before any E03 outcome.
- **Fork:** seed 52011, schedule `[0,1,2,2,2,2]`. Every new block stays at level 2: 14 bytes, the same meaning space,
  memory 2,500, packet 1,500.
- **Scenes:** both arms play the **same scenes** in the same order, and g4 reuses g3's novel audit panel. Every block
  is therefore a set of minimal pairs between the arms.
- **Transmission arm:**
  - **Bridge:** Phase 2's own M0 `propose()` at the end of G2, then `select()` on the original selection set. The
    bridge candidate was **invalid (1,501 B, one byte over)**, so the incumbent (stale, G1-era) packet stayed.
  - **G2.1:** A leaves; a fresh newcomer joins with the stale packet; B (the original G2 newcomer) stays.
  - **Transition:** M0 proposes from G2.1's records, and the selector accepts or keeps.
  - **G2.2:** B leaves; a fresh newcomer joins with the selected packet.
- **Practice arm:** the original G2 pair (A@g1, B@g2) keeps playing the same blocks. No proposal; the packet is
  unchanged.
- **Runs:** `runs/20261210-011746_fork_C1/{transmission,practice}`. Analysis: `analyze_e03.py` → `e03_analysis.json`.
- **Deviation:** three device features were added to the analysis after seeing the first G3 messages: `x2`, `~`, `=`.
  They are descriptive only, and marked in the code.

## 3. Results (per block; denominators are episodes)

| Block | Cold start | Practice | Retention | Novel panel | Bytes, successful / all | "Cannot tell" |
|---|---|---|---|---|---|---|
| Original G2 | 0/2 | 10/10 | 3/3 | 4/6 | 10.8 / 11.3 | 4 |
| **Transmission G2.1** | 1/2 | 9/10 | 3/3 | 3/6 | 11.2 / 11.3 | 5 |
| **Transmission G2.2** | 1/2 | 9/10 | 3/3 | 3/6 | 11.0 / 11.5 | 4 |
| Practice G2.1 | 2/2 | 10/10 | 3/3 | 3/6 | 11.2 / 11.2 | 2 |
| Practice G2.2 | 1/2 | 9/10 | 3/3 | 5/6 | 11.1 / 11.6 | 2 |

**Device use: messages containing the device, successful / total** (all played and audit messages)

| Block | `PP`/`PPP` | `&` | `x2` | `~` | `=` | `F:` |
|---|---|---|---|---|---|---|
| Original G2 | 11/13 | 4/5 | 0 | 0 | 0 | 0 |
| Transmission G2.1 | **0/3** | 0 | **9/9** | **6/7** | **5/8** | 0 |
| Transmission G2.2 | 0 | 0 | 6/6 | 8/12 | 2/4 | 1/2 |
| Practice G2.1 | 12/13 | 6/8 | 0 | 0 | 0 | 0 |
| Practice G2.2 | 11/12 | 4/4 | 0 | 0/1 | 0 | 1/2 |

- **Accuracy:** the two arms are similar; the differences are 1–2 episodes on 2–10. Transmission has more
  refusals (5 and 4, against 2 and 2).
- **Counting:** refusals exclude the 12 selection games at the G2.1→G2.2 transition, which only the transmission
  arm plays: incumbent 5/6, candidate 5/6, 1 refusal.
- **Compression:** none. Successful messages are about 11 bytes everywhere.

## 4. What happened

**The same scene, both arms, first episode of G2.1** ("a blue star pushes a green circle twice; then a blue circle
pushes a yellow square"):
- Transmission, newcomer A@g3 sending: `BXPGCx2 BCPYS` → decoded.
- Practice, A@g1 sending: `BXPPGCBCPYS` → decoded.

**1. The newcomer invents.**
- Its packet (the stale G1 packet) documents digits and two-event concatenation, but nothing for twice, long or
  simultaneity.
- With nothing to copy, it wrote the meanings with transparent symbols from its first message: `x2`, then `=` and `~`.

**2. The survivor's old forms fail, and it accommodates.**
- B@g2 replied in the G2 code, `BXLGXYSPPP2`, and the newcomer answered "cannot tell".
- From episode 4 on, B used the newcomer's forms: `RCFBSx2=YXP2` → decoded.
- One more relapse (`YCFFGS=RTPPYX`, mixing `FF`/`PP` with the new `=`) was also refused.
- B's memory afterwards, verbatim: *"ep12 FAIL (I sent YCFFGS=RTPPYX, doubled-letter twice; partner could not tell ->
  NEVER use doubled action letters when sending) … (Old partner used doubled action letter; accept as receiver, but
  don't send.)"*

**3. The coach codifies the new forms and bans the old.** The transition packet (1,466 B, accepted on the byte
tie-break, 5/6 vs 5/6):
> *"Manner suffix right after its event: none=once, x2=twice, ~=for a long time. NEVER repeat the action letter
> (PP/PPP failed). … '=' between two blocks = at the same time."*

**4. The next newcomer inherits the new forms.**
- B@g4's first message: `BSFYX~YTP2x2` → decoded.
- The new devices stayed in use through G2.2 (`x2` 6/6, `~` 8/12).
- None of the original devices appeared in the transmission arm after G2.1.

**Practice arm: the same pair kept its code and innovated at the edges.**
- `PP`, `PPP` and `&` persisted (11/12 and 4/4 in G2.2).
- Briefly, it used the forbidden word `long` (`BXLGXYSP2long`, 2/2 decoded).
- A new factoring device for three "follows" events: `F:RXBTrtytrsgx` (`F:` = every event is "follows";
  lowercase = for a long time).

**A convergent invention.** On the same three-follows scene, the transmission arm's A@g3 also produced an `F:`
factoring form (`RF:XBTTYT~SGX~`). The scene itself seems to invite the device.

## 5. Alternative explanations and limits

- **Who speaks first.**
  - In the original G2, the survivor sent first, and the newcomer adopted the survivor's `PP` code.
  - In transmission G2.1, the *newcomer* sent first (fixed alternating schedule), so its forms were on the table first.
  - The direction of change may depend on turn order as much as on transmission.
- **Transparency.** `x2`, `~` and `=` are more guessable for an Opus reader than `PPP` for "long". The survivor could
  decode the newcomer's forms, but not the reverse. The change may reflect what is guessable, not something
  inherited.
- **The stale packet is part of the manipulation.**
  - The bridge proposal missed by one byte, so the newcomer received a G1-era packet without the G2 devices.
  - With an up-to-date packet (as in E02's arm C), the newcomer might simply have adopted `PP`/`PPP`/`&`.
  - So this shows what happens when documentation lags (E02), not transmission per se.
- **One fork, two blocks, one model.** A single matched pair is illustrative. Accuracy differences between the arms
  are within noise.
- **Not externally introduced, with one qualification.**
  - Neither the G3 system prompts nor the stale packet contain `x2` or `~`. The system prompt names the meanings
    ("twice", "for a long time") but no forms.
  - The stale packet does use `=` 21 times, as a gloss sign (`BSFGT = a blue square follows …`). The newcomer
    re-purposed a symbol already on the page to mean "at the same time".

## 6. Recommendation: **replicate, with the confounds as factors**

The mechanism is concrete and visible in the messages: innovation by the newcomer, accommodation by the survivor,
codification by the coach, inheritance by the next newcomer. To make it a result, cross three factors on 2–3 forked
communities, each with a matched practice arm:
1. **Packet state:** stale vs current.
2. **Who sends first:** newcomer vs survivor.
3. **Replacement:** transmission vs practice.

This is Direction 2 in `../SYNTHESIS.md`.
