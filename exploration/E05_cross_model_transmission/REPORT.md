# E05: can language capabilities transfer across model generations?

**Verdict:**
- **Stage A met its signal for all three models.** With the Opus community's updated packet, newcomers decoded
  14/16 (Haiku), 15/16 (Sonnet) and 15/16 (Opus). Without it, all three decoded 0/16.
- **Stage B ran but its comparison could not be made.** The Haiku successor's notes exceeded the 1,500-byte limit
  in both communities, even after one retry.

Cost: $0.91 of $6.

## 1. What it builds on, and the question

- **Phase 3X:** a Haiku-only family never negotiated a code (first practice games 0/12). It could follow an explicit
  codebook (7/14 at one G2), then collapsed when the packet went stale.
- **Phase 2:** a packet gives newcomers a head start (cold start 9/16 versus 2/16).
- **The question:** can a weaker successor acquire a stronger community's code and pass it on?

## 2. What was run

**Stage A**
- **Messages:** the 8 G2 messages per community from E02. They are actual, verified, and outside every context.
- **Receivers:** fresh newcomers of each model, with the original uncertainty rule in every arm, one call per
  message.
- **Packet:** the updated M0 packet (C1 p2, deviation D1; C2 p1), or nothing.
- **Runs:** `runs/*_e05a_{haiku,sonnet,opus}`.

**Stage B (frozen selection rule)**
- **Selection:** Haiku qualified (gains +7 and +7; 14/16 with the packet).
- **New test messages:**
  - new scenes (seed 7000+block; two each at levels 0 and 1, four at level 2), sent by the frozen G2 Opus players;
  - kept only if the frozen G2 partner decoded them: C1 4/8, C2 6/8.
- **Successor:** one Haiku "leaving player" saw its packet and 6 non-test G2 practice successes, and wrote notes of
  at most 1,500 B (one retry if over).
- **Planned comparison:** fresh Haiku receivers with the successor's notes, against the original packet.
- **Runs:** `runs/*_e05b_items_opus`, `runs/*_e05b_haiku`.

## 3. Results

**Stage A**

| Newcomer | C1 no packet | C1 packet | C2 no packet | C2 packet | Packet effect (C1, C2) |
|---|---|---|---|---|---|
| Haiku | 0/8 (8 cannot tell) | **7/8** (1 wrong) | 0/8 | **7/8** (1 cannot tell) | +7, +7 |
| Sonnet | 0/8 | 8/8 | 0/8 | 7/8 (1 wrong) | +8, +7 |
| Opus | 0/8 | 8/8 | 0/8 | 7/8 (1 cannot tell) | +8, +7 |

Level-2 messages with the packet: Haiku 8/9, Sonnet 8/9, Opus 8/9.

**Stage B**

| | C1 | C2 |
|---|---|---|
| New messages verified by the frozen Opus pair | 4/8 | 6/8 |
| Haiku receiver + original packet | 3/4 (1 cannot tell) | 6/6 |
| Haiku successor notes | **1,826 B: invalid after retry** | **1,639 B: invalid after retry** |
| Haiku receiver + successor notes | not run | not run |

## 4. What happened

- **Without notes, every model refuses.** No model guessed at a G2 message without the packet: all 48 no-packet
  answers were "cannot tell". The system rule is in force in Stage A.
- **With notes, Haiku reads level-2 Opus messages almost perfectly**, for example:
  - `BCPPPBS&RXLLRT` → "A blue circle pushes a blue square for a long time and, at the same time, a red star pulls
    a red triangle twice";
  - `BQ<RSRS<YT~BQ2` → a correct three-event reading.
  - **Negotiation was Haiku's bottleneck in 3X, not decoding.**
- **The errors have two sources.**
  - **Haiku's C1 error is the lexical prior seen in E01, inside a single message.** It read the first `S` of
    `BSPRS1F2` as square (as the packet says) and the second as **star**: "a blue square pushes a red star".
  - **The other three non-correct answers are all on `RT>RCYQ<"RTGC2`.** That message uses an undocumented `"`
    (ditto) convention (see E02): Haiku and Opus abstained; Sonnet committed to a wrong reading.
- **The successor did not compress; it expanded.**
  - **C1:** the notes copy the packet almost verbatim, add two more worked examples, and end with *"Partner B uses
    this code (10 of 12 recent episodes succeeded). Roles usually alternate."*
  - **C2:** the notes restructure the packet under headings ("GOAL", "ENCODE", "SHORTCUTS", "RECEIVING", "LOG").
    Both sets of notes stayed over the limit after the retry.
  - This is the same failure as Haiku's executor and self-edits in 3X (drafts 1,788–2,459 B), now in a third role.
- **The successor rewrote the uncertainty sentence toward its own system rule.**
  - **C2:** the inherited packet said *"Say cannot tell only if unparsable."* Haiku's notes say *"Say cannot tell
    ONLY if message missing, garbled, or fits more than one scene."* These are the system rule's own words.
  - **C1:** the notes add *"If the message is missing, garbled, or fits more than one scene, say you cannot tell;
    never guess."*
  - A successor that is shown the rule externally writes it into what it transmits. This is the opposite of the
    coach's paraphrase drift (E07).
- **The frozen Opus G2 senders invented new forms on new three-event scenes** (`YTpBSYCFRCRTf4`, `RXPPRT=2LLLGX`:
  lowercase action letters, `=`). Their own partner refused 4 of 8. Generating test items doubled as a small
  observation of live innovation.

## 5. Alternative explanations and limits

- **The packet was written by Opus for Opus-style receivers.** High Haiku accuracy may reflect this packet's unusual
  explicitness (it lists every device with an example), not general Haiku ability.
- **The 8 messages are ones an insider decoded, and 9 of 16 are level 0;** the level-2 subset is 9 messages.
- **Stage B is not evidence that Haiku cannot transmit.** The limit was the binding failure; a compressed copy
  might work.
- **One retry is the frozen rule.** Giving Haiku an explicit byte count or a trimming procedure was not tried.

## 6. Recommendation: **redesign Stage B; replicate Stage A**

- Stage A is a clean, cheap result: decoding transfers across model generations when the language is documented.
- For transmission, give the successor a hard-limit procedure (count, then trim examples first), or a structured
  notes format, before judging Haiku's teaching.
- The byte-limit failure is now consistent across three Haiku roles. That is itself a finding about weak
  successors and hard constraints.
