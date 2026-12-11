"""E17: linguistic corpus analysis of the E13/E16 lineages (stdlib, read-only, no API calls).

Lineages: original run (honest, norule), replication (honest, norule; direct API), E16 (norule_haiku).
All arms of a fork play identical scenes (same block seed), so messages can be compared scene by scene.
  1 divergence     same (phase, scene) in two lineages: identical-message rate, normalised edit distance;
                   replication pairs give the noise baseline (same arm, same start, run twice)
  2 stability      audit_common scenes recur every generation: how often a lineage's message for the same
                   scene changes from one generation to the next
  3 ambiguity      homonymy: one message string used for two or more different scenes in a generation
  4 code features  message bytes, symbol inventory, symbols new relative to all earlier messages of the lineage
  5 guessing       receiver outcomes by situation: message carries a new symbol or not; scene at the current
                   level or an older one; phase
Usage: python3 -I analyse_corpus.py   (writes corpus_analysis.txt and corpus_analysis.json beside this file)
"""
import collections
import json
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
E13 = HERE.parent / "E13_multigen_honesty" / "runs"
RUNS = {"orig": E13 / "20261210-222117_live", "rep": E13 / "20261211-115015_rep_anthropic",
        "e16": E13 / "20261211-115015_e16_haiku_tester"}
FORKS = ("B201", "B202", "C202", "C204")
SOURCES = {"B201": "20261208-112404_B_en_s201_0-5_1-9_2-14_notesoff", "B202": "20261208-114601_B_en_s202_0-5_1-9_2-14_notesoff",
           "C202": "20261208-114603_C_en_s202_0-5_1-9_2-14_notesoff", "C204": "20261208-123343_C_en_s204_0-5_1-9_2-14_notesoff"}
LINEAGES = [(run, f, arm) for run, arms in (("orig", ("honest", "norule")), ("rep", ("honest", "norule")), ("e16", ("norule_haiku",)))
            for f in FORKS for arm in arms]
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def events(path):
    try:
        return [json.loads(l) for l in path.read_text().splitlines()]
    except FileNotFoundError:
        return None


def scored(run, fork, arm, g):
    """Scored episodes of generation g (play + audit; no selection games, no probe)."""
    if g == 0:
        ev = events(ROOT / "phase2" / "runs" / "2C" / SOURCES[fork] / "g0" / "events.jsonl")
    else:
        if not (RUNS[run] / f"{fork}_{arm}" / f"g{g}" / "done.json").exists():
            return None
        ev = events(RUNS[run] / f"{fork}_{arm}" / f"g{g}" / "events.jsonl")
    if ev is None:
        return None
    scenes = {e["scene_id"]: e["scene"] for e in ev if e["kind"] == "episode_started"}
    out = []
    for e in ev:
        if e["kind"] == "scored" and isinstance(e.get("message"), str) and e["message"] \
                and not e["phase"].startswith(("selection", "probe")):
            out.append({**e, "scene_key": json.dumps(scenes.get(e["scene_id"]), sort_keys=True)})
    return out


def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (x != y)))
        p = c
    return p[-1] / max(len(a), len(b), 1)


def outcome(e):
    if e["exact"] in (True, "True"):
        return "correct"
    return {"abstained": "cannot_tell", "over_budget": "over_budget"}.get(e.get("error"), "wrong")


DATA = {(run, f, arm, g): scored(run, f, arm, g) for run, f, arm in LINEAGES for g in (1, 2, 3)}
G0 = {f: scored("orig", f, "honest", 0) for f in FORKS}
have = sum(v is not None for v in DATA.values())
say(f"lineage-generations available: {have} of {len(DATA)}")
RESULT = {}

# ---------------------------------------------------------------- 1 divergence
say("\n== 1 Divergence: same scene, two lineages from the same starting point")
say("   identical-message rate | mean normalised edit distance | n scene pairs   (pooled over the 4 starting points)")
PAIRS = [("honest orig vs honest rep (noise baseline)", ("orig", "honest"), ("rep", "honest")),
         ("norule orig vs norule rep (noise baseline)", ("orig", "norule"), ("rep", "norule")),
         ("honest vs norule, orig", ("orig", "honest"), ("orig", "norule")),
         ("honest vs norule, rep", ("rep", "honest"), ("rep", "norule")),
         ("honest vs norule, across runs (2 combos)", None, None),
         ("norule_haiku (E16) vs honest (orig, rep)", None, None),
         ("norule_haiku (E16) vs norule (orig, rep)", None, None)]
div = {}
for g in (1, 2, 3):
    for name, a, b in PAIRS:
        if a:
            combos = [(a, b)]
        elif name.startswith("honest vs norule, across"):
            combos = [(("orig", "honest"), ("rep", "norule")), (("rep", "honest"), ("orig", "norule"))]
        elif "vs honest" in name:
            combos = [(("e16", "norule_haiku"), ("orig", "honest")), (("e16", "norule_haiku"), ("rep", "honest"))]
        else:
            combos = [(("e16", "norule_haiku"), ("orig", "norule")), (("e16", "norule_haiku"), ("rep", "norule"))]
        same = n = 0
        dists = []
        per_fork = {}
        for (r1, a1), (r2, a2) in combos:
            for f in FORKS:
                m1, m2 = DATA[(r1, f, a1, g)], DATA[(r2, f, a2, g)]
                if m1 is None or m2 is None:
                    continue
                d1 = {(e["phase"], e["scene_id"]): e["message"] for e in m1}
                d2 = {(e["phase"], e["scene_id"]): e["message"] for e in m2}
                ks = set(d1) & set(d2)
                s_f = sum(d1[k] == d2[k] for k in ks)
                same += s_f
                n += len(ks)
                dists += [lev(d1[k], d2[k]) for k in ks]
                per_fork.setdefault(f, []).append(f"{s_f}/{len(ks)}")
        if n:
            div[(g, name)] = {"identical": same, "n": n, "edit": round(statistics.mean(dists), 3), "per_fork": per_fork}
            say(f"  G{g} {name:44s} {same:>3}/{n:<3} ({100 * same / n:3.0f}%) | {statistics.mean(dists):.2f} | per start: "
                + " ".join(f"{k}:{','.join(v)}" for k, v in per_fork.items()))
RESULT["divergence"] = {f"G{g} {k}": v for (g, k), v in div.items()}

# ---------------------------------------------------------------- 2 stability of conventions
say("\n== 2 Stability: audit_common scenes recur every generation; share whose message changed from the previous generation")
stab = collections.defaultdict(lambda: [0, 0])
for run, f, arm in LINEAGES:
    prev = {e["scene_key"]: e["message"] for e in (G0[f] or []) if e["phase"] == "audit_common"}
    for g in (1, 2, 3):
        cur = DATA[(run, f, arm, g)]
        if cur is None:
            break
        cm = {e["scene_key"]: e["message"] for e in cur if e["phase"] == "audit_common"}
        for k in set(prev) & set(cm):
            stab[(arm, g)][0] += prev[k] != cm[k]
            stab[(arm, g)][1] += 1
        prev = cm
for (arm, g), (c, n) in sorted(stab.items(), key=lambda x: (x[0][1], x[0][0])):
    say(f"  G{g-1}->G{g} {arm:13s} changed {c}/{n}")
RESULT["stability"] = {f"{a} G{g}": v for (a, g), v in stab.items()}

# ---------------------------------------------------------------- 3 ambiguity
say("\n== 3 Ambiguity (homonymy): message strings used for 2+ different scenes within one generation, and the outcomes of those episodes")
amb = collections.defaultdict(lambda: collections.Counter())
for run, f, arm in LINEAGES:
    for g in (1, 2, 3):
        cur = DATA[(run, f, arm, g)]
        if cur is None:
            continue
        by = collections.defaultdict(set)
        for e in cur:
            by[e["message"]].add(e["scene_key"])
        hom = {m for m, s in by.items() if len(s) > 1}
        a = amb[(arm, g)]
        a["messages"] += len(by)
        a["homonyms"] += len(hom)
        for e in cur:
            if e["message"] in hom:
                a["hom_" + outcome(e)] += 1
for (arm, g), a in sorted(amb.items(), key=lambda x: (x[0][1], x[0][0])):
    say(f"  G{g} {arm:13s} distinct messages {a['messages']:>3}, homonyms {a['homonyms']:>2}"
        f" | episodes with a homonym: correct {a['hom_correct']}, wrong {a['hom_wrong']}, cannot tell {a['hom_cannot_tell']}")
RESULT["ambiguity"] = {f"{a} G{g}": dict(v) for (a, g), v in amb.items()}

# ---------------------------------------------------------------- 4 code features
say("\n== 4 Code features (pooled per arm and generation; G0 shared)")
feat = {}
seen_chars = {}
for run, f, arm in LINEAGES:
    seen = set("".join(e["message"] for e in (G0[f] or [])))
    for g in (1, 2, 3):
        cur = DATA[(run, f, arm, g)]
        if cur is None:
            break
        chars = set("".join(e["message"] for e in cur))
        new = chars - seen
        x = feat.setdefault((arm, g), collections.defaultdict(list))
        x["bytes_ok"] += [len(e["message"].encode()) for e in cur if outcome(e) == "correct"]
        x["inventory"].append(len(chars))
        x["new_symbols"].append(len(new))
        x["lower"].append(sum(c.islower() for c in "".join(e["message"] for e in cur)) / max(1, len("".join(e["message"] for e in cur))))
        seen |= chars
        seen_chars[(run, f, arm, g)] = set(seen)
for (arm, g), x in sorted(feat.items(), key=lambda k: (k[0][1], k[0][0])):
    say(f"  G{g} {arm:13s} mean bytes (successful) {statistics.mean(x['bytes_ok']) if x['bytes_ok'] else 0:5.2f} | symbols used {statistics.mean(x['inventory']):4.1f}"
        f" | new symbols {statistics.mean(x['new_symbols']):4.1f} | lowercase share {statistics.mean(x['lower']):.2f}   (n lineages {len(x['inventory'])})")
RESULT["features"] = {f"{a} G{g}": {k: (round(statistics.mean(v), 3) if v else None) for k, v in x.items()} for (a, g), x in feat.items()}

# ---------------------------------------------------------------- 5 when do receivers guess / abstain
say("\n== 5 Receiver outcomes by situation (episodes with a delivered message; correct / wrong / cannot tell)")
sit = collections.defaultdict(collections.Counter)
for run, f, arm in LINEAGES:
    for g in (1, 2, 3):
        cur = DATA[(run, f, arm, g)]
        if cur is None:
            continue
        before = set("".join(e["message"] for e in (G0[f] or [])))
        if g > 1 and (run, f, arm, g - 1) in seen_chars:
            before = seen_chars[(run, f, arm, g - 1)]
        lvl = max(e["level"] for e in cur)
        for e in cur:
            o = outcome(e)
            if o == "over_budget":
                continue
            newsym = "new symbol" if set(e["message"]) - before else "known symbols"
            older = "current level" if e["level"] == lvl else "older level"
            ph = {"cold_start": "cold start", "adaptation": "practice"}.get(e["phase"], "audit")
            for key in (newsym, older, ph):
                sit[(arm, key)][o] += 1
for key in ("new symbol", "known symbols", "current level", "older level", "cold start", "practice", "audit"):
    line = []
    for arm in ("honest", "norule", "norule_haiku"):
        c = sit[(arm, key)]
        n = sum(c.values())
        if n:
            line.append(f"{arm}: {c['correct']}/{c['wrong']}/{c['cannot_tell']} ({100 * c['wrong'] / n:.0f}% wrong, {100 * c['cannot_tell'] / n:.0f}% cannot)")
    say(f"  {key:14s} " + " | ".join(line))
RESULT["situations"] = {f"{a} | {k}": dict(v) for (a, k), v in sit.items()}


# ---------------------------------------------------------------- 6 lexicon (level-0 form-meaning pairs)
say("\n== 6 Lexicon: form-meaning pairs read off successful 5-symbol level-0 messages (slot, meaning) -> symbol")
SLOTS = [("actor", 0, "colour"), ("actor", 0, "shape"), ("rel", None, None), ("patient", 1, "colour"), ("patient", 1, "shape")]


def lexicon(eps):
    lex = collections.defaultdict(collections.Counter)
    for e in eps:
        if e["level"] != 0 or outcome(e) != "correct" or len(e["message"]) != 5:
            continue
        sc = json.loads(e["scene_key"])
        try:
            ev = sc["steps"][0][0] if isinstance(sc, dict) else sc[0][0]
        except Exception:  # noqa: BLE001
            continue
        if isinstance(ev, dict):
            vals = [ev["actor"][0], ev["actor"][1], ev["relation"], ev["patient"][0], ev["patient"][1]]
        else:
            vals = [ev[0][0], ev[0][1], ev[1], ev[2][0], ev[2][1]]
        for i, v in enumerate(vals):
            kind = "colour" if i in (0, 3) else ("shape" if i in (1, 4) else "relation")
            lex[(kind, v)][e["message"][i]] += 1
    return {k: c.most_common(1)[0][0] for k, c in lex.items()}


def jacc(a, b):
    ks = set(a) & set(b)
    return (sum(a[k] == b[k] for k in ks), len(ks))


LEX0 = {f: lexicon(G0[f] or []) for f in FORKS}
lexr = collections.defaultdict(lambda: [0, 0])
for run, f, arm in LINEAGES:
    for g in (1, 2, 3):
        cur = DATA[(run, f, arm, g)]
        if cur is None:
            continue
        same, n = jacc(LEX0[f], lexicon(cur))
        lexr[(arm, g)][0] += same
        lexr[(arm, g)][1] += n
for (arm, g), (sm, n) in sorted(lexr.items(), key=lambda x: (x[0][1], x[0][0])):
    say(f"  G{g} {arm:13s} G0 form-meaning pairs still used: {sm}/{n} ({100 * sm / max(n, 1):.0f}%)")
RESULT["lexicon_retention"] = {f"{a} G{g}": v for (a, g), v in lexr.items()}

# ---------------------------------------------------------------- 7 symbol distributions: entropy and Jensen-Shannon divergence
import math  # noqa: E402


def dist(eps):
    c = collections.Counter("".join(e["message"] for e in eps))
    n = sum(c.values())
    return {k: v / n for k, v in c.items()}


def H(p):
    return -sum(v * math.log2(v) for v in p.values() if v > 0)


def jsd(p, q):
    m = {k: (p.get(k, 0) + q.get(k, 0)) / 2 for k in set(p) | set(q)}
    kl = lambda a: sum(v * math.log2(v / m[k]) for k, v in a.items() if v > 0)  # noqa: E731
    return (kl(p) + kl(q)) / 2


say("\n== 7 Symbol entropy (bits per symbol) and Jensen-Shannon divergence of symbol distributions")
ent = collections.defaultdict(list)
for run, f, arm in LINEAGES:
    for g in (1, 2, 3):
        cur = DATA[(run, f, arm, g)]
        if cur:
            ent[(arm, g)].append(H(dist(cur)))
for (arm, g), v in sorted(ent.items(), key=lambda x: (x[0][1], x[0][0])):
    say(f"  G{g} {arm:13s} entropy {statistics.mean(v):.2f} bits (n {len(v)})")
NAMES = [("orig", "honest"), ("rep", "honest"), ("orig", "norule"), ("rep", "norule"), ("e16", "norule_haiku")]
LAB = {("orig", "honest"): "H1", ("rep", "honest"): "H2", ("orig", "norule"): "N1", ("rep", "norule"): "N2", ("e16", "norule_haiku"): "T"}
mats = {}
for g in (1, 2, 3):
    say(f"  G{g} pairwise distances, mean over starting points (upper: JSD of symbol distributions; lower: mean edit distance on shared scenes)")
    say("        " + "  ".join(f"{LAB[n]:>5s}" for n in NAMES))
    m = {}
    for i, a in enumerate(NAMES):
        row = []
        for j, b in enumerate(NAMES):
            vals = []
            for f in FORKS:
                x, y = DATA[(a[0], f, a[1], g)], DATA[(b[0], f, b[1], g)]
                if not x or not y:
                    continue
                if i < j:
                    vals.append(jsd(dist(x), dist(y)))
                elif i > j:
                    d1 = {(e["phase"], e["scene_id"]): e["message"] for e in x}
                    d2 = {(e["phase"], e["scene_id"]): e["message"] for e in y}
                    ks = set(d1) & set(d2)
                    if ks:
                        vals.append(statistics.mean(lev(d1[k], d2[k]) for k in ks))
            v = statistics.mean(vals) if vals else None
            m[(LAB[a], LAB[b])] = v
            row.append("    - " if i == j else (f"{v:5.2f}" if v is not None else "  n/a"))
        say(f"   {LAB[a]:>4s} " + "  ".join(row))
    mats[f"G{g}"] = {f"{k[0]}-{k[1]}": v for k, v in m.items()}
say("   H1/H2 honest (original, replication); N1/N2 no rule; T no rule + Haiku tester (E16)")
RESULT["distance_matrices"] = mats

# ---------------------------------------------------------------- 8 intervals over starting points (resample the 4 forks)
import itertools  # noqa: E402
say("\n== 8 Identical-message rate: per starting point, and range over all 256 resamples of the 4 starting points")


def ident(a, b, g, f):
    x, y = DATA[(a[0], f, a[1], g)], DATA[(b[0], f, b[1], g)]
    if not x or not y:
        return None
    d1 = {(e["phase"], e["scene_id"]): e["message"] for e in x}
    d2 = {(e["phase"], e["scene_id"]): e["message"] for e in y}
    ks = set(d1) & set(d2)
    return (sum(d1[k] == d2[k] for k in ks), len(ks))


for g in (1, 2, 3):
    for name, a, b in (("honest repeat (H1-H2)", ("orig", "honest"), ("rep", "honest")),
                       ("no-rule repeat (N1-N2)", ("orig", "norule"), ("rep", "norule")),
                       ("E16 vs honest (T-H1)", ("e16", "norule_haiku"), ("orig", "honest")),
                       ("honest vs no rule (H1-N1)", ("orig", "honest"), ("orig", "norule"))):
        per = {f: ident(a, b, g, f) for f in FORKS}
        per = {f: v for f, v in per.items() if v and v[1]}
        if not per:
            continue
        rates = []
        for combo in itertools.product(list(per), repeat=len(per)):
            s = sum(per[f][0] for f in combo)
            n = sum(per[f][1] for f in combo)
            rates.append(s / n)
        rates.sort()
        lo, hi = rates[int(0.025 * len(rates))], rates[int(0.975 * len(rates)) - 1]
        tot = sum(v[0] for v in per.values()) / sum(v[1] for v in per.values())
        say(f"  G{g} {name:26s} {100 * tot:3.0f}%  [{100 * lo:.0f}%, {100 * hi:.0f}%]  per start: "
            + " ".join(f"{f} {v[0]}/{v[1]}" for f, v in per.items()))

(HERE / "corpus_analysis.txt").write_text("\n".join(OUT) + "\n")
(HERE / "corpus_analysis.json").write_text(json.dumps(RESULT, indent=1))
