"""E18 findings 1, 4, 5 and 7, on the 16 E13 lineages (8 honest + 8 guessing). The lineage is the unit:
messages from one lineage are never counted as independent. Needs measures.json (run measures.py first)."""
import itertools, json
from pathlib import Path
from common import *
from stats import ft

S = json.load(open(Path(__file__).with_name("measures.json")))
L = [(r, f, a) for a in ARMS for r in TAG for f in FORKS]
V = {l: S["vocab"]["|".join(l)] for l in L}
CO, SH, AC = ("red", "blue", "green", "yellow"), ("circle", "square", "triangle", "star"), ("push", "pull", "follow")
name = lambda l: f"{l[0]} {l[1]} {'honest' if l[2] == 'honest' else 'guessing'}"


def changed(l, g, keys):
    """Words whose main form at generation g differs from generation 0."""
    return [k for k in keys if V[l][g].get(k) and V[l][0].get(k) and V[l][g][k] != V[l][0][k]]


print("FINDING 1  Without a dictionary, newcomers bring in new words, and the new words stick")
n = {a: sum(bool(changed(l, 1, SH + AC)) for l in L if l[2] == a) for a in ARMS}
print(f"  lineages with a new shape or action word at generation 1: guessing {n['norule']}/8, honest {n['honest']}/8, p = {ft(n['norule'], 8, n['honest'], 8):.3f}")
for l in L:
    if changed(l, 1, SH + AC):
        print("   ", name(l), {k: V[l][0][k] + " -> " + V[l][1][k] for k in changed(l, 1, SH + AC)})
g1 = [(l, k) for l in L for k in changed(l, 1, SH + AC)]
back = [(l, k) for l, k in g1 if any(V[l][g].get(k) == V[l][0][k] for g in (2, 3))]
print(f"  words changed at generation 1: {len(g1)}; later back to the generation-0 form: {len(back)}")

print("\nFINDING 4  Colour words never change; shape and action words do")
res = {}
for cls, keys in (("colour", CO), ("shape", SH), ("action", AC)):
    lin = sum(bool(changed(l, 3, keys)) for l in L)
    words = sum(len(changed(l, 3, keys)) for l in L)
    tot = sum(1 for l in L for k in keys if V[l][3].get(k) and V[l][0].get(k))
    res[cls] = lin
    print(f"  {cls:6s}: lineages with a change by generation 3 {lin}/16; words {words}/{tot}")
print(f"  colour vs shape p = {ft(res['colour'], 16, res['shape'], 16):.3f}; colour vs action p = {ft(res['colour'], 16, res['action'], 16):.3f}")

print("\nFINDING 5  Action words change together as a set; shape words change one at a time")
def first_change(keys):
    out = []
    for l in L:
        for g in (1, 2, 3):
            c = changed(l, g, keys)
            if c:
                out.append((l, g, c)); break
    return out
fa, fs = first_change(AC), first_change(SH)
for l, g, c in fa:
    print("   ", name(l), f"generation {g}:", {k: V[l][0][k] + " -> " + V[l][g][k] for k in c})
words = sum(len(changed(l, 3, AC)) for l in L); tot = sum(1 for l in L for k in AC if V[l][3].get(k) and V[l][0].get(k))
p = words / tot
single = 3 * p * (1 - p) ** 2 / (1 - (1 - p) ** 3)
k = sum(len(c) == 1 for _, _, c in fa)
print(f"  first action change touched one word only: {k}/{len(fa)}; expected share if words changed independently "
      f"(rate {words}/{tot}) {single:.2f}; chance of {k} in {len(fa)} = {(1 - single) ** len(fa):.4f}")
print(f"  first shape change touched one word only: {sum(len(c) == 1 for _, _, c in fs)}/{len(fs)}")

print("\nFINDING 7  The pronoun pushes 'twice' off the digit 2")
uses, sign = {}, {}
for l in L:
    uses[l] = sum(1 for g in (1, 2, 3) for x in load(*l, g)[0]
                  if x["ok"] and x["scene"] and functions(x["scene"])["re-mention"] and not functions(x["scene"])["twice"]
                  and any(c.isdigit() for c in x["msg"]))
    sign[l] = [S["markers"]["|".join(l) + f"|{g}"].get("twice", {}).get("family") for g in (2, 3)]
for l in sorted(L, key=lambda l: -uses[l]):
    print(f"   {name(l):24s} pronoun uses (generations 1-3) {uses[l]:3d}   'twice' at generations 2, 3: {sign[l]}")
off = [l for l in L if all(s != "2" for s in sign[l])]
obs = sum(uses[l] for l in off); v = [uses[l] for l in L]
combs = list(itertools.combinations(range(len(L)), len(off)))
ge = sum(1 for c in combs if sum(v[i] for i in c) >= obs)
print(f"  lineages not using 2 for 'twice': {len(off)}; their pronoun uses {[uses[l] for l in off]}; "
      f"one-sided permutation p = {ge}/{len(combs)} = {ge / len(combs):.4f}")
for th in (1, 3, 5, 10):
    P = [l for l in L if uses[l] >= th]; a = sum(l not in off for l in P); b = sum(l not in off for l in L if l not in P)
    print(f"  (cutoff check) {th}+ uses: 'twice' = 2 in {a}/{len(P)} pronoun lineages vs {b}/{16 - len(P)} others, p = {ft(a, len(P), b, 16 - len(P)):.3f}")

print("\nTESTED, NOTHING FOUND")
m = {a: sum(all(S["markers"]["|".join(l) + "|2"].get(fn, {}).get("family") == S["markers"]["|".join(l) + "|3"].get(fn, {}).get("family")
                for fn in ("twice", "long", "same time")) for l in L if l[2] == a) for a in ARMS}
print(f"  all three grammar markers kept from generation 2 to 3: honest {m['honest']}/8, guessing {m['norule']}/8, p = {ft(m['honest'], 8, m['norule'], 8):.3f}")
c3 = {a: sum(bool(changed(l, 3, SH + AC)) for l in L if l[2] == a) for a in ARMS}
print(f"  a shape or action word still differing from generation 0 at generation 3: guessing {c3['norule']}/8, honest {c3['honest']}/8, p = {ft(c3['norule'], 8, c3['honest'], 8):.3f}")
def takes_up(l):
    ms = load(*l, 1)[0]; g0 = set("".join(x["msg"] for x in load(*l, 0)[0])); seen = {}
    for i, x in enumerate(ms):
        for ch in set(x["msg"]) - g0:
            if x["who"] == "newcomer": seen.setdefault(ch, i)
            elif ch in seen: return True
    return False
t = {a: sum(takes_up(l) for l in L if l[2] == a) for a in ARMS}
print(f"  experienced player uses a symbol the newcomer brought in (generation 1): guessing {t['norule']}/8, honest {t['honest']}/8, p = {ft(t['norule'], 8, t['honest'], 8):.3f}")
tr = {"initial": [0, 0], "symbol": [0, 0]}
for l in L:
    for k in AC:
        a0, a3 = V[l][0].get(k), V[l][3].get(k)
        if a0 and a3:
            typ = "initial" if a0.upper() == k[0].upper() else "symbol"; tr[typ][0] += a0 != a3; tr[typ][1] += 1
print(f"  action words that changed by generation 3: English initial {tr['initial'][0]}/{tr['initial'][1]}, symbol {tr['symbol'][0]}/{tr['symbol'][1]}, "
      f"p = {ft(tr['initial'][0], tr['initial'][1], tr['symbol'][0], tr['symbol'][1]):.2f}")
