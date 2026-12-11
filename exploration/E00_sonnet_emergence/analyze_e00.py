"""E00 analysis ($0): Sonnet's G0 beside the Opus (3B) and Haiku (3X) G0s of the same block, and any b392 runs.

For every G0: practice and audit outcomes, abstentions; each sender's symbol table (position -> meaning ->
symbol, from its own level-0 messages whose length is 5); agreement between the two senders' tables; and
"partner-convention" receptions: a delivered message using a (position, symbol, meaning) the receiver had
never itself sent before that episode. Success on those = decoding the partner's convention, either
inferred from earlier feedback or guessable from the abbreviation.
Usage: python3 analyze_e00.py [E00 run root]  -> e00_analysis.json beside this script
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REF = {"opus_3B": ROOT / "phase3/runs/3B/20261209-093918_block391/shared/g0_b391/events.jsonl",
       "haiku_3X": ROOT / "phase3/runs/3X-models/20261209-223109_block391/shared/g0_b391/events.jsonl"}
FIELDS = ("actor_colour", "actor_shape", "relation", "patient_colour", "patient_shape")


def meanings(scene: dict) -> list | None:
    st = scene["steps"]
    if len(st) != 1 or len(st[0]) != 1:
        return None
    e = st[0][0]
    return [e["actor"][0], e["actor"][1], e["relation"], e["patient"][0], e["patient"][1]]


def analyse(path: Path) -> dict:
    ev = [json.loads(x) for x in path.read_text().splitlines()]
    scenes = {e["episode"]: e["scene"] for e in ev if e["kind"] == "episode_started"}
    sc = [e for e in ev if e["kind"] == "scored"]
    tables = defaultdict(lambda: defaultdict(lambda: defaultdict(set)))  # sender -> field -> meaning -> {symbols}
    used_by = defaultdict(set)  # uid -> {(pos, sym, meaning)} sent so far
    rows, partner = [], []
    for e in sorted(sc, key=lambda e: e["episode"]):
        m, msg = meanings(scenes[e["episode"]]), e.get("message")
        trip = set()
        if m and isinstance(msg, str) and len(msg) == 5:
            trip = {(i, msg[i], m[i]) for i in range(5)}
            if e["phase"] == "adaptation":
                for i in range(5):
                    tables[e["sender"]][FIELDS[i]][m[i]].add(msg[i])
        new_to_receiver = sorted(t for t in trip if t not in used_by[e["receiver"]])
        if e["phase"] == "adaptation" and trip:
            partner.append({"episode": e["episode"], "message": msg, "exact": e["exact"], "error": e["error"],
                            "partner_conventions": len(new_to_receiver)})
        if e["phase"] == "adaptation":
            used_by[e["sender"]] |= trip
        rows.append({"episode": e["episode"], "phase": e["phase"], "sender": e["sender"], "receiver": e["receiver"],
                     "message": msg, "scene": e["scene_text"], "exact": e["exact"], "error": e["error"],
                     "answer": e.get("answer_text")})
    senders = sorted(tables)
    agree, clash = 0, []
    if len(senders) == 2:
        a, b = tables[senders[0]], tables[senders[1]]
        for f in FIELDS:
            for mean in set(a[f]) & set(b[f]):
                if a[f][mean] == b[f][mean]:
                    agree += 1
                else:
                    clash.append({"field": f, "meaning": mean, senders[0]: sorted(a[f][mean]), senders[1]: sorted(b[f][mean])})
    sym_meanings = defaultdict(set)  # one symbol used for two meanings in the same field type (S = star and square)
    for s in senders:
        for f in FIELDS:
            for mean, syms in tables[s][f].items():
                for x in syms:
                    sym_meanings[(f.split("_")[-1], x)].add(mean)
    homonyms = {f"{k[0]}:{k[1]}": sorted(v) for k, v in sym_meanings.items() if len(v) > 1}
    ph = lambda p: [r for r in rows if r["phase"] == p]  # noqa: E731
    pc = [p for p in partner if p["partner_conventions"] > 0]
    return {
        "practice": f"{sum(r['exact'] for r in ph('adaptation'))}/{len(ph('adaptation'))}",
        "first_half": f"{sum(r['exact'] for r in ph('adaptation')[:6])}/6", "second_half": f"{sum(r['exact'] for r in ph('adaptation')[6:])}/6",
        "novel": f"{sum(r['exact'] for r in ph('audit_novel'))}/{len(ph('audit_novel'))}",
        "common": f"{sum(r['exact'] for r in ph('audit_common'))}/{len(ph('audit_common'))}",
        "abstained": sum(r["error"] == "abstained" for r in rows), "wrong": sum(r["error"] not in (None, "abstained") for r in rows),
        "partner_convention_receptions": f"{sum(p['exact'] for p in pc)}/{len(pc)}",
        "table_agreements": agree, "table_clashes": clash, "homonyms": homonyms,
        "tables": {s: {f: {k: sorted(v) for k, v in t.items()} for f, t in tables[s].items()} for s in senders},
        "rows": rows,
    }


def main() -> None:
    roots = [Path(sys.argv[1])] if len(sys.argv) > 1 else sorted(p for p in (HERE / "runs").glob("*_sonnet_b391") if (p / "e00_result.json").exists())[-1:]
    out = {name: analyse(p) for name, p in REF.items()}
    for root in roots:
        for p in sorted(root.parent.glob(root.name + "*")):
            for f in sorted(p.glob("shared/g0_b*/events.jsonl")):
                out[f"{p.name.split('_', 1)[1]}:{f.parent.name}"] = analyse(f)
    (HERE / "e00_analysis.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    for k, v in out.items():
        print(k, {x: v[x] for x in ("practice", "first_half", "second_half", "novel", "common", "abstained", "wrong",
                                    "partner_convention_receptions", "table_agreements")}, "clashes", len(v["table_clashes"]), "homonyms", v["homonyms"])


if __name__ == "__main__":
    main()
