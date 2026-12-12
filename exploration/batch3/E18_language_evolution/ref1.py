"""How does event 2 point back to a thing from event 1? (two-event scenes, level 1)

Messages are tokenised with a shared symbol table (all forms seen in these lineages): colours R B G Y (any case),
shapes C/O/o S/# T/^ */X (any case), actions P/>, L/<, F/~ (any case), digits, separators , space + .
Event 1 = actor, action, patient (patient colour may be dropped). Event 2 = the rest. The shared thing's
mention in event 2 is classed: number (a digit), shape only, colour only, full (colour+shape), dropped (nothing).
Messages the parser cannot split cleanly are counted as 'unparsed'. Scenes with no shared thing are skipped.
"""
import json, collections, sys
from pathlib import Path

RUNS = Path(__file__).resolve().parents[1] / "E13_multigen_honesty/runs"
TAG = {"orig": "20261210-222117_live", "rep": "20261211-115015_rep_anthropic"}
COL = {c: c.upper() for c in "RBGYrbgy"}
SHP = {**{c: "circle" for c in "CcOo"}, **{c: "square" for c in "Ss#"}, **{c: "triangle" for c in "Tt^"}, **{c: "star" for c in "*Xx"}}
ACT = {**{c: "push" for c in "Pp>"}, **{c: "pull" for c in "Ll<"}, **{c: "follow" for c in "Ff~"}}
SEP = set(", +.;|")


def tok(m):
    out = []
    for c in m:
        if c in COL: out.append(("col", c))
        elif c in SHP: out.append(("shp", c))
        elif c in ACT: out.append(("act", c))
        elif c.isdigit(): out.append(("num", c))
        elif c in SEP: out.append(("sep", c))
        else: return None
    return out


def side(ts):
    k = [t for t, _ in ts]
    if k == []: return "dropped"
    if "num" in k: return "number"
    if k == ["col", "shp"]: return "full"
    if k == ["shp"]: return "shape only"
    if k == ["col"]: return "colour only"
    return None


def classify(m, scene):
    t = tok(m)
    if t is None:
        return None
    steps = scene["steps"]
    if len(steps) != 2: return None
    e1, e2 = steps[0][0], steps[1][0]
    o1 = {tuple(e1["actor"]), tuple(e1["patient"])}
    roles = [r for r in ("actor", "patient") if tuple(e2[r]) in o1]
    if len(roles) != 1: return None
    role = roles[0]
    # event 1: actor tokens, act, patient up to and including first shape
    try:
        i = next(j for j, (k, _) in enumerate(t) if k == "act")
        j = next(j for j in range(i + 1, len(t)) if t[j][0] == "shp")
    except StopIteration:
        return None
    rest = t[j + 1:]
    sep = any(k == "sep" for k, _ in rest)
    rest = [x for x in rest if x[0] != "sep"]
    acts = [n for n, (k, _) in enumerate(rest) if k == "act"]
    if len(acts) != 1: return None
    a, p = rest[:acts[0]], rest[acts[0] + 1:]
    s = side(a if role == "actor" else p)
    return (role, s, sep) if s else None


def gen(run, fork, arm, g):
    p = RUNS / TAG[run] / f"{fork}_{arm}" / f"g{g}" / "events.jsonl"
    if not p.exists(): return []
    ev = [json.loads(x) for x in open(p)]
    st = {e["scene_id"]: e["scene"] for e in ev if e["kind"] == "episode_started"}
    return [(e, st.get(e["scene_id"])) for e in ev if e["kind"] == "scored" and isinstance(e.get("message"), str)
            and e["message"] and not e["phase"].startswith(("selection", "probe")) and e.get("level") == 1]


def _unused():
  for g in (1, 2, 3):
    tab = collections.defaultdict(collections.Counter); seps = collections.Counter(); per = collections.defaultdict(collections.Counter)
    for run in TAG:
        for fork in ("B201", "B202", "C202", "C204"):
            for arm in ("honest", "norule"):
                for e, sc in gen(run, fork, arm, g):
                    if not sc: continue
                    c = classify(e["message"], sc)
                    if c is None:
                        tab[arm]["unparsed/none shared"] += 1; continue
                    tab[arm][f"{c[0]}: {c[1]}"] += 1
                    per[(arm, run, fork)][c[1]] += 1
                    seps[(arm, c[2])] += 1
    print(f"\n=== generation {g} (level-1 messages)")
    for arm in ("honest", "norule"):
        print(f"  {arm}: " + ", ".join(f"{k} {v}" for k, v in sorted(tab[arm].items())))
        print(f"     separator before event 2: {seps[(arm, True)]}/{seps[(arm, True)] + seps[(arm, False)]}")
    if g == 1:
        for k in sorted(per): print("    ", k, dict(per[k]))
