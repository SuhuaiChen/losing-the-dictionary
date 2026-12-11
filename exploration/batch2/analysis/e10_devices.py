"""E10 device analysis (frozen inventory in design/batch2_frozen.json; no model calls).

For every played message (cold start, practice, audit) of every arm, and for E03's two prior realisations on
the same scenes (transmission ~ S-N, practice ~ P), records:
  opportunities in the scene: twice events, long events, a simultaneous step, a later event reusing an
  event-1 object, three events;
  forms in the message: doubled / tripled action letters, '&', '+', digits 1/2, other digits, 'x' counts,
  '~', '=', spaces, lowercase, other symbols;
  whether C1's documented reader (grammar.c1_read) reproduces the scene (documented form), reads it as
  something else, or cannot read it (outside the documented code: candidate innovation).
Device retention = documented form used for a device among its opportunities, by sender and role.
Innovations: every token pattern outside the documented code, with first sender/episode and later uptake.
Writes analysis/e10_devices.json.
"""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

B2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(B2))
import grammar as G  # noqa: E402

F = G.F


def episodes(gdir: Path) -> list[dict]:
    ev = [json.loads(x) for x in (gdir / "events.jsonl").read_text().splitlines()]
    out, last = [], None  # selection episodes restart their numbering: pair each score with the start before it
    for e in ev:
        if e["kind"] == "episode_started":
            last = e
        elif e["kind"] == "scored":
            assert last is not None and last["episode"] == e["episode"]
            out.append({**e, "scene": last.get("scene")})
    return out


def opportunities(scene: G.Scene) -> dict:
    evs = scene.events
    first = {evs[0].actor, evs[0].patient}
    return {"twice": sum(e.modifier == "twice" for e in evs), "long": sum(e.modifier == "long" for e in evs),
            "simultaneous": int(any(len(s) > 1 for s in scene.steps)),
            "reuse": sum((o in first) for e in evs[1:] for o in (e.actor, e.patient)), "three_events": int(len(evs) == 3)}


def forms(msg: str) -> dict:
    runs = re.findall(r"(P+|L+|F+)", msg)
    return {"double": sum(len(r) == 2 for r in runs), "triple": sum(len(r) == 3 for r in runs), "amp": msg.count("&"),
            "plus": msg.count("+"), "digit12": len(re.findall(r"[12]", msg)), "digit_other": len(re.findall(r"[03-9]", msg)),
            "x_count": len(re.findall(r"x\d", msg)), "tilde": msg.count("~"), "equals": msg.count("="), "space": msg.count(" "),
            "lower": len(re.findall(r"[a-z]", msg)), "other": len(re.findall(r"[^A-Za-z0-9&+~= ]", msg))}


def analyse(gdir: Path, label: str) -> dict:
    eps = episodes(gdir)
    rows = []
    for e in eps:
        if not isinstance(e.get("message"), str) or e["scene"] is None:
            continue
        sc = G.Scene.from_json(e["scene"])
        reads = G.c1_read(e["message"])
        doc = ("documented_exact" if [r.key() for r in reads] == [sc.key()] else
               "documented_other_reading" if reads else "outside_documented")
        rows.append({"episode": e["episode"], "phase": e["phase"], "sender": e["sender"], "receiver": e["receiver"],
                     "message": e["message"], "exact": e["exact"], "error": e.get("error"), "level": e["level"],
                     "opp": opportunities(sc), "forms": forms(e["message"]), "documented": doc})
    by = defaultdict(lambda: defaultdict(lambda: [0, 0]))  # device -> sender -> [documented use, opportunities]
    for r in rows:
        if r["phase"].startswith("probe"):
            continue
        ok = r["documented"] == "documented_exact"
        for dev, n in r["opp"].items():
            if n:
                by[dev][r["sender"]][1] += 1
                by[dev][r["sender"]][0] += int(ok)
    innov = defaultdict(list)
    for r in rows:
        if r["documented"] != "documented_exact":
            keys = [k for k, v in r["forms"].items() if v and k not in ("double", "triple", "amp", "digit12")]
            for k in keys or ["unparsed_letters_only"]:
                innov[k].append({"episode": r["episode"], "phase": r["phase"], "sender": r["sender"],
                                 "message": r["message"], "exact": r["exact"]})
    phases = defaultdict(lambda: [0, 0])
    for r in rows:
        ph = r["phase"] if not r["phase"].startswith("audit") else r["phase"]
        phases[ph][0] += int(r["exact"])
        phases[ph][1] += 1
    return {"label": label, "rows": rows, "retention": {d: dict(v) for d, v in by.items()}, "innovations": dict(innov),
            "phase_exact": dict(phases),
            "documented_share": {k: sum(r["documented"] == k for r in rows) for k in
                                 ("documented_exact", "documented_other_reading", "outside_documented")}}


def main() -> None:
    out = {}
    runs = sorted(p for p in (B2 / "E10_incomplete_inheritance" / "runs").glob("2*_fork_C1") if p.is_dir())
    for root in runs:
        for arm in ("U-N", "U-S", "S-N", "S-S", "P"):
            if (root / arm / "g3" / "events.jsonl").exists():
                out[arm] = analyse(root / arm / "g3", arm)
    e03 = B2.parent / "E03_stable_world_evolution" / "runs" / "20261210-011746_fork_C1"
    for arm, lab in (("transmission", "E03_transmission(~S-N)"), ("practice", "E03_practice(~P)")):
        out[lab] = analyse(e03 / arm / "g3", lab)
    (B2 / "analysis" / "e10_devices.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    for k, v in out.items():
        print(k, v["phase_exact"], v["documented_share"], {d: v["retention"].get(d) for d in ("twice", "long", "simultaneous", "reuse")})
        for form, xs in v["innovations"].items():
            print("   ", form, [(x["sender"], x["phase"][:5], x["message"], int(x["exact"])) for x in xs][:8])


if __name__ == "__main__":
    main()
