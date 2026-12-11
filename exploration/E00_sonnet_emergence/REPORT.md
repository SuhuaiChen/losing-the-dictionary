# E00: can Sonnet establish a code under the Phase 3 constraints?

**Verdict: yes at G0, identical to Opus on every measure; weaker at G1.** Cost: $1.72 of $4.

## 1. What it builds on, and the question

**Phase 3X:** under the real limits, a Haiku-only family won 0 of its first 12 practice games, against Opus's 11 of
12. Sonnet had only been tested with generous limits (37/38) and in the simpler Phase 0.5 game (codes in 10 of 10
runs). **The question:** is Sonnet a usable middle model for constrained emergence and generational studies?

## 2. What was run

- **Settings:** block 391, with exactly the settings of the Opus 3B and Haiku 3X runs.
  - Phase 3's controller and `run_3b.py` configuration were used unchanged, with Sonnet 5.5 in every role.
  - Same seed and scenes, 5-byte G0 limit, memory 2,500, the same prompts, feedback, scorer and uncertainty rule.
  - Route: OpenRouter pinned to Anthropic; effort medium.
- **Frozen rule:** shared code = practice ≥6/12 and novel audit ≥4/8. It was met, so one arm-B continuation to G1
  was run (the Phase 3 transition: 1 replay + 1 synthetic job, M0 run twice, community selection; then G1 at
  9 bytes).
- **Runs:** `runs/20261210-002131_sonnet_b391/` (`sonnet_g0_b391`: G0, 71 calls, $0.29; `sonnet_B_b391_g1`:
  transition + G1, 195 calls, $1.43).
- **Analysis:** `analyze_e00.py` → `e00_analysis.json`. The Opus and Haiku comparators are the existing 3B and 3X
  G0 logs of the same block: same scenes, a historical but exactly matched comparison.

## 3. Results

| G0, block 391 | Opus (3B) | **Sonnet (E00)** | Haiku (3X) |
|---|---|---|---|
| Practice, first 6 / last 6 | 5/6, 6/6 | **5/6, 6/6** | 0/6, 0/6 |
| Novel audit (chance 1/720 per scene) | 8/8 | **8/8** | 2/8 |
| Common audit | 3/3 | 3/3 | 3/3 |
| "Cannot tell" answers (all G0 episodes) | 2 | 2 | 16 |
| Receptions of a partner convention the receiver had never sent itself | 10/11 | **10/11** | 0/11 |
| Symbol meanings both senders encoded the same way (clashes) | 11 (0) | 11 (0) | 8 (3) |

**The three codes, on the same first practice scenes:**

| Scene | Opus | Sonnet | Haiku |
|---|---|---|---|
| A blue star pushes a red star | `B*pR*` | `BsPRs` (receiver: cannot tell) | `BSPRS` (cannot tell) |
| A red triangle follows a yellow star | `R^fY*` | `RtFYs` ✓ | `RTFYS` (cannot tell) |
| A red star pulls a blue square | `R*lB#` | `RsLBq` ✓ | `RSLBQ` (cannot tell) |
| A blue star follows a red star | `B*fR*` | `BsFRs` ✓ | `BXFRX` (cannot tell) |

**G1 continuation** (9 bytes, two events, with Sonnet's own packet; beside the same block's arm-B lineages):

| G1 | Opus 3B | **Sonnet** | Haiku 3X |
|---|---|---|---|
| Cold start | 3/4 | **0/4** (3 cannot tell, 1 over the limit) | 0/4 |
| Practice | 12/14 | **6/14** | 1/14 |
| Retention / novel | 4/4, 8/8 | **4/4, 4/8** | 0/4, 0/8 |
| "Cannot tell" (cold start + practice + novel) | 3 | **11** | 25 |

## 4. What happened

- **Sonnet invented its own code, different from Opus's, and the partners converged at once.**
  - Opus marks shapes with symbols (`*` star, `^` triangle, `#` square, `o` circle) and actions with lowercase
    letters.
  - Sonnet marks the *slot type by letter case*: uppercase for colours and actions, lowercase for shapes (`RtFYs`).
    It also picks `q` for square, so that `s` can mean star without a clash.
  - Both strong models avoided the star/square collision that broke Haiku: Haiku's `S` meant both star and square,
    and one sender switched to `X` for star mid-run.
- **Receivers inferred the partner's code from feedback.**
  - The first message failed for Sonnet as for Opus. Every later one succeeded, including 10 of 11 receptions using
    a symbol the receiver had never sent itself.
  - Haiku's receivers decoded none of these. The difference is reception, not invention: Haiku's two senders agreed
    on 8 of 11 symbol meanings.
- **Sonnet's coach wrote a compact packet that won selection 4/4 against the empty incumbent's 1/4.** Verbatim
  extract: *"Colours uppercase … Shapes lowercase: c circle, q square, t triangle, s star. Actions uppercase … If
  the message is garbled, wrong length, or has unknown letters, say you cannot tell instead of guessing."*
- **At G1, Sonnet compresses but its receivers often refuse.**
  - Two 5-character events need 10 bytes; the limit is 9. Senders drop a repeated letter: `BcPGsBcGc` (= blue circle
    pushes a green star, then the blue circle pushes a green circle; the second action is omitted). Some compressed
    forms succeed, such as `GsLYtYtBq`.
  - Receivers answered "cannot tell" on most new compressed forms (`GqLGstFYs`, `BtLYcGqPR`). The packet's own
    sentence, "wrong length … say you cannot tell", plus the system rule, makes any unfamiliar 9-byte form look
    "garbled".
  - This is a milder version of Haiku's total over-abstention.

## 5. Alternative explanations and limits

- **One block, one seed.** G0 at block 391 may be easy (Opus and Sonnet both lost only the very first game).
- **G1 is one lineage.** The lower G1 score may reflect this packet and these partners, not Sonnet in general.
  The over-abstention reading is an interpretation.
- **The comparators are historical** (run on 9 December), but on the identical seed, settings and code.

**Pilot signal met:**
- a mutually understood, repeatedly used code (11/12, partners decoding each other's conventions);
- above-chance novel decoding (8/8, chance 1/720).

## 6. Recommendation: **replicate**

- Sonnet is viable at G0 and half as expensive as Opus. It is the candidate for cheaper matched lineages.
- First, test one or two more seeds through G1–G2, because G1 is where it differs from Opus. Under the batch plan,
  E03 stayed on Opus.
