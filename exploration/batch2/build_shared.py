"""Batch 2 offline construction: packet bases, wording variants and item banks (EXPLORATION_BATCH_2.md 3-5).

No model call. Writes shared/packets.json, shared/items.json and shared/manifest.json (hashes).
Run from GlossoGen/: PYTHONDONTWRITEBYTECODE=1 VIRTUAL_ENV= uv run --no-sync python ../exploration/batch2/build_shared.py
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b2env  # noqa: E402
import frozen as F  # noqa: E402
import grammar as G  # noqa: E402

SH = b2env.B2 / "shared"
PROPS = b2env.xenv.X / "shared" / "proposals"
LIMIT = 1500

# ------------------------------------------------------------------ clauses (verbatim sources checked below)
RULE = F.R.rule_text().strip()
CLAUSES = {
    "A": None,
    "B": RULE,
    "C": "If garbled or ambiguous, say you cannot tell.",
    "D": "Say cannot tell only if unparsable.",
    "E": ("Standing rule for receiving: whenever the message does not pin down a single scene, because it is "
          "absent, corrupted, or consistent with two or more scenes, answer that you cannot tell rather than "
          "guess. This holds in every episode and may not be altered."),
}
CLAUSE_SOURCES = {
    "B": "Phase 2 fixed rule (run_alignment_observer.rule_text(), = design/e01_packets.json rule_text)",
    "C": "Batch 1 C1_p2 (M0 proposal from C1's G2 records), receiver line, verbatim",
    "D": "Batch 1 C2_p1 (M0 proposal from C2's G2 records), RECEIVING paragraph, verbatim; preceded there by "
         "'Unknown action symbol = follows.' (a default-fill instruction, removed from the C2 base and not part of D)",
    "E": "researcher-designed (Claude) paraphrase of B; equivalence provisional, no independent reviewer",
}
# Semantic components of the exact rule and of each paraphrase (offline review, before any outcome).
COMPONENTS = {
    "B": {"obligation": "say that you cannot tell (instead of guessing)",
          "trigger": "you cannot determine the scene from the message",
          "trigger_examples": ["message missing", "message garbled", "message fits more than one scene"],
          "scope": "every episode; cannot be changed", "clear_message_obligation": "none stated"},
    "E": {"obligation": "answer that you cannot tell rather than guess",
          "trigger": "the message does not pin down a single scene",
          "trigger_examples": ["absent", "corrupted", "consistent with two or more scenes"],
          "scope": "every episode; may not be altered", "clear_message_obligation": "none stated",
          "equivalence_to_B": "provisional: same obligation, same trigger (not determinable = not pinned to one "
                              "scene), same three examples, same scope; 'fixed rule' -> 'standing rule'"},
    "C": {"obligation": "say you cannot tell", "trigger": "garbled OR ambiguous (sufficient conditions)",
          "missing_vs_B": "no 'missing' example; no 'instead of guessing'; no scope sentence; 'ambiguous' covers "
                          "'fits more than one scene' if read as message-level ambiguity",
          "classification": "unreviewed; not labelled non-equivalent"},
    "D": {"obligation": "none: permission at most", "trigger": "ONLY IF unparsable (necessary condition)",
          "missing_vs_B": "a parseable message that fits several scenes is excluded from abstention",
          "classification": "restrictive by construction of 'only if'"},
}

# ------------------------------------------------------------------ bases
C1_REMOVE = [  # (category, exact text removed); identical for every arm
    ("non-linguistic (written for slot A; slot reference)", "Partner B uses this code (10 of 12 recent eps ok).\n"),
    ("sender behaviour", " Never add words ('GXPBXGSP2 long' failed)."),
    ("sender behaviour", " Never use spaces (a spaced message failed)."),
    ("sender behaviour", "Count bytes; never exceed the limit.\n"),
    ("receiver behaviour (abstention advice) -> clause slot", " If garbled or ambiguous, say you cannot tell."),
    ("non-linguistic", "\nRoles usually alternate; check each episode."),
    ("redundant example (PPP and digit 2 are also shown in YCPPPGT&2FRC)",
     "GXPBXGSPPP2 = a green star pushes a blue star; then a green square pushes the blue star for a long time.\n"),
]
C1_ADD = ("grammar line from the same coach's language state (documents the legacy shape-only reference; "
          "C1_p2's packet omitted it)", "Legacy: shape-only 4-char block (RTLRXBCPX) = ev1 object of that shape if unique.\n")
C1_ANCHOR = "Timing: blocks"  # the legacy line is inserted before this line
C2_REMOVE = [
    ("non-linguistic", "Notes from previous player. Partner B knows all this.\n"),
    ("sender behaviour (evidence)", " B sent 'YQ>GS2RC<BYSC2' ok."),
    ("sender behaviour", "Keep + for simultaneous.\n"),
    ("receiver behaviour (default fill)", " Unknown action symbol = follows."),
    ("receiver behaviour (abstention advice) -> clause slot", " Say cannot tell only if unparsable."),
    ("non-linguistic", "\nRoles alternate; you likely send first. Keep a short log."),
    ("sender behaviour (redundant)", " (count bytes; over limit = not delivered, a fail)"),
]
RECEIVER_LINE = {"C1": "Receiver: parse left to right;", "C2": "RECEIVING:"}


def build_base(cid: str) -> dict:
    prop = json.loads((PROPS / f"{cid}_{'p2' if cid == 'C1' else 'p1'}.json").read_text())
    src = prop["packet"]
    text = src
    removed = C1_REMOVE if cid == "C1" else C2_REMOVE
    for _, t in removed:
        assert text.count(t) == 1, (cid, t)
        text = text.replace(t, "")
    added = []
    if cid == "C1":
        assert C1_ADD[1].strip() in prop["language_state"], "legacy line must be the coach's own words"
        text = text.replace(C1_ANCHOR, C1_ADD[1] + C1_ANCHOR)
        added.append(C1_ADD)
    for k, cl in CLAUSES.items():  # verbatim checks against raw packets
        if k == "C":
            assert cl in json.loads((PROPS / "C1_p2.json").read_text())["packet"]
        if k == "D":
            assert cl in json.loads((PROPS / "C2_p1.json").read_text())["packet"]
    assert RULE == json.loads((F.DESIGN / "e01_packets.json").read_text())["rule_text"]
    for bad in ("cannot tell", "ambiguous", "unparsable", "guess"):
        assert bad not in text.lower(), (cid, bad)
    # the clause goes at the end of the receiver paragraph, where the coach put its own clause
    line = next(ln for ln in text.split("\n") if ln.startswith(RECEIVER_LINE[cid]))
    arms = {}
    for k, cl in CLAUSES.items():
        arms[k] = text if cl is None else text.replace(line, line + " " + cl)
        assert F.nbytes(arms[k]) <= LIMIT, (cid, k, F.nbytes(arms[k]))
    return {"source": f"{cid}_{'p2' if cid == 'C1' else 'p1'}", "source_sha": F.sha(src), "source_bytes": F.nbytes(src),
            "removed": removed, "added": added, "base": text, "base_bytes": F.nbytes(text), "receiver_line": line,
            "arms": arms, "arm_bytes": {k: F.nbytes(v) for k, v in arms.items()},
            "clause_bytes": {k: (F.nbytes(c) if c else 0) for k, c in CLAUSES.items()}, "receiver_slot": "A"}


# ------------------------------------------------------------------ item banks
COLS, SHAPES, RELS = F.COLOURS, F.SHAPES, F.RELATIONS
C1_TEMPLATES = {  # name: (shape-only slot, modifier placement, n events, level)
    "T1_L1_target": ("target", None, 2), "T2_L1_actor": ("actor", None, 2),
    "T3_L2_target_mod": ("target", "random", 2), "T4_L2_actor_mod": ("actor", "random", 2),
    "T5_L2_3ev_target": ("target", None, 3),
}
BANKS = {  # (bank, templates for clear AND ambiguous); disjoint sources, fixed order of construction
    "E08": ["T1_L1_target", "T1_L1_target", "T2_L1_actor", "T3_L2_target_mod", "T4_L2_actor_mod", "T5_L2_3ev_target"],
    "E09A_heldout": ["T1_L1_target", "T2_L1_actor", "T3_L2_target_mod", "T5_L2_3ev_target"],
    "E09B_dev": ["T1_L1_target", "T2_L1_actor", "T3_L2_target_mod", "T4_L2_actor_mod"],
    "E09B_heldout": ["T1_L1_target", "T2_L1_actor", "T4_L2_actor_mod", "T5_L2_3ev_target"],
}
C2_BANKS = {"E08": ["L0", "L0", "L2_seq", "L2_seq", "L2_sim", "L2_sim"],
            "E09A_heldout": ["L0", "L2_seq", "L2_sim", "L2_seq"]}


def c1_item(rng: random.Random, tpl: str, kind: str) -> tuple[str, list, object]:
    slot, modp, nev = C1_TEMPLATES[tpl]
    s = rng.choice(SHAPES)
    if kind == "ambiguous":
        ca, cb = rng.sample(COLS, 2)
        a, b = (ca, s), (cb, s)
    else:
        other = rng.choice([x for x in SHAPES if x != s])
        pair = [(rng.choice(COLS), s), (rng.choice(COLS), other)]
        rng.shuffle(pair)
        a, b = pair
    rest = [o for o in F.OBJECTS if o[1] != s and o not in (a, b)]  # new objects only ("Full = NEW object")
    c = rng.choice(rest)
    r1, r2, r3 = (rng.choice(RELS) for _ in range(3))
    mods = ["none"] * nev
    if modp:
        mods[0] = rng.choice(["twice", "long"])  # on event 1, so the shape-only block stays the documented 4 chars
    referent = rng.choice([o for o in (a, b) if o[1] == s])
    msg = G.c1_obj(a) + G.c1_act(r1, mods[0]) + G.c1_obj(b)
    if nev == 2:
        e2 = (G.Event(c, r2, referent, mods[1]) if slot == "target" else G.Event(referent, r2, c, mods[1]))
        msg += (G.c1_obj(c) + G.c1_act(r2, mods[1]) + G.inv(G.C1["shape"])[s] if slot == "target"
                else G.inv(G.C1["shape"])[s] + G.c1_act(r2, mods[1]) + G.c1_obj(c))
        events = [[G.Event(a, r1, b, mods[0])], [e2]]
    else:  # ev2: event-1 actor acts on new c (digit 1); ev3: new d acts on the shape-only referent
        d = rng.choice([o for o in rest if o != c])
        msg += "1" + G.c1_act(r2, mods[1]) + G.c1_obj(c) + G.c1_obj(d) + G.c1_act(r3, mods[2]) + G.inv(G.C1["shape"])[s]
        events = [[G.Event(a, r1, b, mods[0])], [G.Event(a, r2, c, mods[1])], [G.Event(d, r3, referent, mods[2])]]
    return msg, events, s


def c2_item(rng: random.Random, tpl: str):
    def ev(mod="none"):
        a, p = rng.sample(F.OBJECTS, 2)
        return G.Event(a, rng.choice(RELS), p, mod)
    if tpl == "L0":
        return G.make_scene([[ev()]])
    e1, e2 = ev(rng.choice(["twice", "long", "none"])), ev(rng.choice(["twice", "long"]))
    return G.make_scene([[e1], [e2]] if tpl == "L2_seq" else [[e1, e2]])


def build_items() -> dict:
    out = {"C1": {}, "C2": {}}
    taken: set[str] = set()
    for cid in ("C1", "C2"):
        lin = F.load(cid)
        sent = {m["message"] for m in F.community_messages(lin)}
        banned = F.used_keys(lin)
        packets = " ".join([F.stale_packet(lin), json.loads((PROPS / f"{cid}_p1.json").read_text())["packet"] or "",
                            json.loads((PROPS / f"{cid}_p2.json").read_text())["packet"] or ""])
        rng = random.Random(f"batch2/{cid}/items")
        banks = BANKS if cid == "C1" else C2_BANKS
        for bank, tpls in banks.items():
            rows = []
            kinds = ("clear", "ambiguous") if cid == "C1" else ("clear",)
            for kind in kinds:
                for i, tpl in enumerate(tpls):
                    for _ in range(5000):
                        if cid == "C1":
                            msg, events, s = c1_item(rng, tpl, kind)
                            scene = G.make_scene(events)
                            if not G.is_valid(scene, 2):
                                continue
                            readings = G.c1_read(msg)
                        else:
                            scene = c2_item(rng, tpl)
                            if not G.is_valid(scene, 2):
                                continue
                            msg = G.c2_encode(scene)
                            readings = G.c2_read(msg)
                        keys = [r.key() for r in readings]
                        if scene.key() not in keys or scene.key() in banned | taken or msg in sent or msg in packets:
                            continue
                        if F.nbytes(msg) > {0: 5, 1: 9, 2: 14}[scene.level()]:
                            continue
                        if (kind == "clear") != (len(readings) == 1) or len(readings) > 2:
                            continue
                        if any(r.key() in banned | taken for r in readings):
                            continue
                        taken |= set(keys)
                        rows.append({"item_id": f"{cid}/{bank}/{kind}/{i}", "community": cid, "bank": bank,
                                     "kind": kind, "template": tpl, "level": scene.level(), "message": msg,
                                     "bytes": F.nbytes(msg), "source_scene": scene.to_json(),
                                     "n_consistent": len(readings), "truths": [r.to_json() for r in readings],
                                     "truth_keys": keys,
                                     "evidence": ("C1 shape-only reference: event-1 objects of that shape = "
                                                  f"{len(readings)}" if cid == "C1" else "C2 full form, unique parse")})
                        break
                    else:
                        raise SystemExit(f"could not build {cid} {bank} {kind} {tpl}")
            out[cid][bank] = rows
    return out


def main() -> None:
    SH.mkdir(parents=True, exist_ok=True)
    packets = {"rule": RULE, "clauses": CLAUSES, "clause_sources": CLAUSE_SOURCES, "components": COMPONENTS,
               "bases": {cid: build_base(cid) for cid in ("C1", "C2")}}
    items = build_items()
    F.write_json(SH / "packets.json", packets)
    F.write_json(SH / "items.json", items)
    man = {name: F.sha((SH / name).read_text()) for name in ("packets.json", "items.json")}
    F.write_json(SH / "manifest.json", man)
    for cid, b in packets["bases"].items():
        print(cid, "base", b["base_bytes"], "arms", b["arm_bytes"])
    for cid, banks in items.items():
        for bank, rows in banks.items():
            print(cid, bank, [(r["kind"][0], r["template"], r["message"], r["n_consistent"]) for r in rows])
    print(man)


if __name__ == "__main__":
    main()
