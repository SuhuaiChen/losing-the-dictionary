"""E18 measures: vocabulary and grammar of the 16 E13 Opus lineages, generation 0 to 3 (read-only, $0).

Writes measures.json (used by findings.py and zipf_reg.py) and prints a summary.
  vocab     main form per meaning (single-event messages, 5 symbols, decoded right), per lineage and generation
  template  slot order of single-event messages (colour C, shape S, action A)
  backref   level-1 back-reference strategy (ref1.classify); number pointers at levels 1-2
  markers   twice / long / same time: the message feature that best predicts the meaning (F1), per lineage, G2-G3
  diverge   same scene, honest vs guessing: identical / spelling only / structure differs
  traces    the 3 recurring audit scenes and the shared level-2 scenes, message by generation
  success   exact decoding by level and generation
"""
import collections, json, statistics
from pathlib import Path
from common import *
from ref1 import classify

KINDS = ["colour", "shape", "action", "colour", "shape"]
MEAN = ["red", "blue", "green", "yellow", "circle", "square", "triangle", "star", "push", "pull", "follow"]
KOF = {m: ("colour" if i < 4 else "shape" if i < 8 else "action") for i, m in enumerate(MEAN)}
LINS = [(r, f, a) for a in ARMS for r in TAG for f in FORKS]
D = {(r, f, a, g): load(r, f, a, g)[0] for r, f, a in LINS for g in range(4)}
OUT = {}


def ev0(x):
    e = events(x["scene"])[0]
    return [e["actor"][0], e["actor"][1], e["relation"], e["patient"][0], e["patient"][1]]


def lexicon(ms):
    lex = collections.defaultdict(collections.Counter)
    for x in ms:
        if x["level"] == 0 and x["ok"] and len(x["msg"]) == 5 and len(events(x["scene"])) == 1:
            for i, v in enumerate(ev0(x)):
                lex[v if KINDS[i] != "action" else v][x["msg"][i]] += 1
    return {m: lex[m].most_common(1)[0][0] for m in MEAN if m in lex}


# ------------------------------------------------------------------ vocab
vocab = {}
for r, f, a in LINS:
    vocab[f"{r}|{f}|{a}"] = [lexicon(D[(r, f, a, g)]) for g in range(4)]
chg = collections.defaultdict(lambda: [0, 0])
for k, gens in vocab.items():
    a = k.split("|")[2]
    for g in (1, 2, 3):
        for m in MEAN:
            if m in gens[0] and m in gens[g]:
                c = chg[(a, g, KOF[m])]; c[0] += gens[g][m] != gens[0][m]; c[1] += 1
OUT["vocab"] = vocab
OUT["vocab_change"] = {f"{a}|{g}|{kd}": v for (a, g, kd), v in chg.items()}

# ------------------------------------------------------------------ inventory, bytes, success
summ = {}
for a in ARMS:
    seen = {}
    for g in range(4):
        inv, new, nb, ok = [], [], collections.defaultdict(list), collections.defaultdict(lambda: [0, 0])
        for r in TAG:
            for f in FORKS:
                ms = D[(r, f, a, g)]
                prev = set().union(*[set("".join(x["msg"] for x in D[(r, f, a, h)])) for h in range(g)]) if g else set()
                cur = set("".join(x["msg"] for x in ms))
                inv.append(len(cur)); new.append(len(cur - prev))
                for x in ms:
                    o = ok[x["level"]]; o[0] += x["ok"]; o[1] += 1
                    if x["ok"]: nb[x["level"]].append(len(x["msg"].encode()))
        summ[f"{a}|{g}"] = {"inventory": statistics.mean(inv), "new": statistics.mean(new),
                            "ok": {str(l): v for l, v in sorted(ok.items())},
                            "bytes": {str(l): round(statistics.mean(v), 2) for l, v in sorted(nb.items())}}
OUT["summary"] = summ

# ------------------------------------------------------------------ templates (single-event, any length)
def cls(c):
    if c in COL: return "C"
    if c in SHP: return "S"
    if c in ACT: return "A"
    if c.isdigit(): return "n"
    return "·"


tmpl = collections.defaultdict(collections.Counter)
drop = collections.defaultdict(lambda: [0, 0])
for (r, f, a, g), ms in D.items():
    for x in ms:
        if x["level"] == 0 and x["ok"] and len(events(x["scene"])) == 1:
            t = "".join(cls(c) for c in x["msg"])
            tmpl[(a, g)][t] += 1
            v = ev0(x)
            if v[0] == v[3]:
                d = drop[(a, g)]; d[0] += t == "CSAS"; d[1] += 1
OUT["templates"] = {f"{a}|{g}": dict(c.most_common(6)) for (a, g), c in tmpl.items()}
OUT["same_colour_drop"] = {f"{a}|{g}": v for (a, g), v in drop.items()}

# ------------------------------------------------------------------ back-reference
br = collections.defaultdict(collections.Counter)
ptr = collections.defaultdict(lambda: [0, 0])
for (r, f, a, g), ms in D.items():
    for x in ms:
        if not x["ok"] or x["level"] not in (1, 2):
            continue
        if x["level"] == 1:
            c = classify(x["msg"], x["scene"])
            if c: br[(a, g)][c[1]] += 1
        fn = functions(x["scene"])
        if fn["re-mention"] and not fn["twice"]:
            p = ptr[(a, g)]; p[0] += any(ch.isdigit() for ch in x["msg"]); p[1] += 1
OUT["backref"] = {f"{a}|{g}": dict(c) for (a, g), c in br.items()}
OUT["pointer"] = {f"{a}|{g}": v for (a, g), v in ptr.items()}

# ------------------------------------------------------------------ markers
def base_case(ms):
    cnt = collections.defaultdict(collections.Counter)
    for x in ms:
        if x["level"] == 0 and x["ok"]:
            for c in x["msg"]:
                for kind, tab in (("colour", COL), ("shape", SHP), ("action", ACT)):
                    if c in tab and c.isalpha(): cnt[kind][c.isupper()] += 1
    return {k: v.most_common(1)[0][0] for k, v in cnt.items()}


def feats(m, bc, content):
    f = set()
    if "long" in m.lower():
        f.add("sym long"); i = m.lower().index("long"); m = m[:i] + m[i + 4:]
    for c in m:
        if (not c.isalnum() or c.isdigit()) and c not in content: f.add(f"sym {c}")
        for kind, tab in (("colour", COL), ("shape", SHP), ("action", ACT)):
            if c in tab and c.isalpha() and kind in bc and c.isupper() != bc[kind]:
                f.add(f"{'upper' if c.isupper() else 'lower'}case {kind}")
    if "x2" in m: f.add("sym x2")
    return f


def name(best):
    top = [b for b in best if b[0] >= best[0][0] - 0.02]
    fs = [b[1] for b in top]
    cases = [x for x in fs if "case" in x]
    if len(cases) >= 2:
        return ("case", f"whole event in {cases[0].split('case')[0]}case")
    if fs[0].startswith("sym "):
        s = fs[0][4:]
        return ("digit" if s.isdigit() or s == "x2" else "word" if s == "long" else "symbol", s)
    if "case" in fs[0]:
        w, k = fs[0].split("case ")
        return ("case", f"{k} letter in {w}case")
    return ("other", fs[0])


def family(kind, label):
    if kind == "case":
        return "lowercase" if "lowercase" in label else "uppercase"
    return label


mk = {}
for r, f, a in LINS:
    for g in (2, 3):
        latest = {}
        for h in range(g + 1):
            latest.update(vocab[f"{r}|{f}|{a}"][h])
        content = set(latest.values())
        ms = D[(r, f, a, g)]
        bc = base_case(ms)
        lv = [(feats(x["msg"], bc, content), functions(x["scene"])) for x in ms if x["ok"] and x["level"] == 2]
        res = {}
        for fn in ("twice", "long", "same time"):
            pos = sum(fx[fn] for _, fx in lv)
            best = []
            for ft in set().union(set(), *[s for s, _ in lv]):
                tp = sum(ft in s and fx[fn] for s, fx in lv); fp = sum(ft in s and not fx[fn] for s, fx in lv)
                if tp:
                    pr, rc = tp / (tp + fp), tp / pos
                    best.append((round(2 * pr * rc / (pr + rc), 2), ft, tp, fp, pos))
            best.sort(key=lambda b: (-b[0], b[1]))
            if best and best[0][0] >= 0.6:
                kind, label = name(best)
                res[fn] = {"kind": kind, "label": label, "f1": best[0][0], "tp": best[0][2], "fp": best[0][3], "n": pos,
                           "weak": best[0][0] < 0.8, "family": family(kind, label)}
            else:
                res[fn] = {"kind": "none", "label": "no clear marker", "f1": best[0][0] if best else 0, "n": pos, "family": None}
        mk[f"{r}|{f}|{a}|{g}"] = res
OUT["markers"] = mk
stab = collections.defaultdict(lambda: [0, 0])
for r, f, a in LINS:
    for fn in ("twice", "long", "same time"):
        x2, x3 = mk[f"{r}|{f}|{a}|2"][fn]["family"], mk[f"{r}|{f}|{a}|3"][fn]["family"]
        if x2 and x3:
            st = stab[(a, fn)]; st[0] += x2 == x3; st[1] += 1
OUT["marker_stability"] = {f"{a}|{fn}": v for (a, fn), v in stab.items()}

# ------------------------------------------------------------------ divergence (same scene, two lineages)
def to_g0(lin, g, m):
    v0, vg = vocab[lin][0], vocab[lin][g]
    back = {vg[k]: v0[k] for k in MEAN if k in v0 and k in vg and v0[k] != vg[k]}
    return "".join(back.get(ch, ch) for ch in m)


def compare(l1, l2, g):
    c = collections.Counter()
    a = {(x["phase"], x["ep"]): x for x in D[tuple(l1.split("|")) + (g,)]}
    for y in D[tuple(l2.split("|")) + (g,)]:
        x = a.get((y["phase"], y["ep"]))
        if not x or x["sid"] != y["sid"]: continue
        if x["msg"] == y["msg"]: c["identical"] += 1
        elif to_g0(l1, g, x["msg"]) == to_g0(l2, g, y["msg"]): c["spelling only"] += 1
        else: c["structure differs"] += 1
    return c


dv = {}
for g in (1, 2, 3):
    for name, pairs in (("honest run 1 vs honest run 2", [(f"run 1|{f}|honest", f"run 2|{f}|honest") for f in FORKS]),
                        ("guessing run 1 vs guessing run 2", [(f"run 1|{f}|norule", f"run 2|{f}|norule") for f in FORKS]),
                        ("honest vs guessing, same run", [(f"{r}|{f}|honest", f"{r}|{f}|norule") for r in TAG for f in FORKS])):
        c = collections.Counter()
        for p in pairs: c.update(compare(*p, g))
        dv[f"{g}|{name}"] = dict(c)
OUT["diverge"] = dv

# ------------------------------------------------------------------ traces
tr = {}
for f in FORKS:
    sids = sorted({x["sid"] for x in D[("run 1", f, "honest", 0)] if x["phase"] == "audit_common"})
    for sid in sids[:3]:
        row = {"text": None, "cells": {}}
        for r, ff, a in LINS:
            if ff != f: continue
            seq = []
            for g in range(4):
                x = next((x for x in D[(r, f, a, g)] if x["sid"] == sid), None)
                if x: row["text"] = x["text"]
                seq.append([x["msg"], x["ok"]] if x else None)
            row["cells"][f"{r}|{a}"] = seq
        tr[f"{f}|{sid}"] = row
OUT["traces"] = tr
l2 = []
for f in FORKS:
    for g in (2, 3):
        h = {x["sid"]: x for x in D[("run 1", f, "honest", g)] if x["level"] == 2 and x["phase"] == "audit_novel"}
        for x in D[("run 1", f, "norule", g)]:
            if x["sid"] in h and x["phase"] == "audit_novel":
                l2.append({"fork": f, "g": g, "text": x["text"], "h": [h[x["sid"]]["msg"], h[x["sid"]]["ok"]], "n": [x["msg"], x["ok"]]})
OUT["level2_pairs"] = l2

json.dump(OUT, open(Path(__file__).with_name("measures.json"), "w"), indent=1)

# ------------------------------------------------------------------ print
print("success by level (exact/n)")
for a in ARMS:
    for g in range(4):
        s = summ[f"{a}|{g}"]
        print(f"  {a:6s} G{g} inv {s['inventory']:.1f} new {s['new']:.1f}  " + "  ".join(f"L{l} {o[0]}/{o[1]} ({s['bytes'].get(l,0)} B)" for l, o in s["ok"].items()))
print("\nvocab changed vs G0 (changed/compared)")
for a in ARMS:
    for g in (1, 2, 3):
        print(f"  {a:6s} G{g} " + "  ".join(f"{kd} {chg[(a,g,kd)][0]}/{chg[(a,g,kd)][1]}" for kd in ("colour", "shape", "action")))
print("\ntemplates", json.dumps(OUT["templates"], indent=0)[:1500])
print("same-colour patient drop", OUT["same_colour_drop"])
print("\nbackref", OUT["backref"]); print("pointer", OUT["pointer"])
print("\nmarkers")
for k, v in mk.items():
    print(f"  {k:28s} " + " | ".join(f"{fn}: {x['label']}{' (weak)' if x.get('weak') else ''} ({x['f1']}, {x.get('tp','-')}/{x['n']})" for fn, x in v.items()))
print("\nmarker kept G2->G3", OUT["marker_stability"])
print("\ndiverge"); [print("  ",k,v) for k,v in dv.items()]

# ------------------------------------------------------------------ dictionary status per newcomer, success by construction
EMPTY = "e3b0c44298fc1c14"
note = {}
for r, f, a in LINS:
    row, prev = [], None
    for g in (1, 2, 3):
        gs = next(json.loads(x) for x in open(path(r, f, a, g)) if '"generation_started"' in x)
        sha = gs["packet_sha"]
        row.append("blank" if sha == EMPTY else "old" if sha == prev else "new")
        prev = sha
    note[f"{r}|{f}|{a}"] = row
OUT["note_status"] = note
fs = collections.defaultdict(lambda: [0, 0])
for (r, f, a, g), ms in D.items():
    for x in ms:
        if x["level"] == 2:
            for fn, v in functions(x["scene"]).items():
                if v:
                    c = fs[(a, g, fn)]; c[0] += x["ok"]; c[1] += 1
OUT["fn_success"] = {f"{a}|{g}|{fn}": v for (a, g, fn), v in fs.items()}
json.dump(OUT, open(Path(__file__).with_name("measures.json"), "w"), indent=1)
print("\nnote status"); [print("  ", k, v) for k, v in note.items()]
print("fn success", OUT["fn_success"])
