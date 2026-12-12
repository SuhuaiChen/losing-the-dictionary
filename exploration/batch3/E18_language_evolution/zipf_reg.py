"""Tested, nothing found: Zipf's law of abbreviation and regularization, 16 E13 lineages, read-only.
Zipf: (a) how often each grammatical meaning has to be expressed (level-2 scenes) vs the length of the sign used for it;
      (b) do signs get shorter from G2 to G3 (erosion)?
Regularization: in level-0 messages (5-char, one event), share of word tokens that use the lineage-generation's
majority spelling for that meaning. Iterated learning predicts this rises across generations."""
import json, collections
from pathlib import Path
from common import *
S = json.load(open(Path(__file__).with_name("measures.json")))
L = [(r, f, a) for a in ARMS for r in TAG for f in FORKS]
# (a) frequency of each meaning in level-2 scenes
freq = collections.Counter(); n = 0
for l in L:
    for g in (2, 3):
        for x in load(*l, g)[0]:
            if x["level"] == 2 and x["scene"]:
                n += 1; fn = functions(x["scene"])
                for k in ("twice", "long", "same time", "re-mention"): freq[k] += fn[k]
print("share of level-2 scenes needing each meaning:", {k: f"{v}/{n}" for k, v in freq.items()})
def ln(m):
    if not m: return None
    fam = m.get("family", ""); return 0 if fam in ("lowercase", "uppercase") else len(m.get("label", fam))
lens = collections.defaultdict(list); ch = collections.Counter()
for l in L:
    for fn in ("twice", "long", "same time"):
        a, b = ln(S["markers"]["|".join(l) + "|2"].get(fn)), ln(S["markers"]["|".join(l) + "|3"].get(fn))
        lens[fn] += [x for x in (a, b) if x is not None]
        if a is not None and b is not None: ch["shorter" if b < a else "longer" if b > a else "same"] += 1
print("extra characters per sign (G2+G3):", {k: round(sum(v) / len(v), 2) for k, v in lens.items()})
print("G2->G3 sign length:", dict(ch))
# regularization
def tokens(l, g):
    out = []
    for x in load(*l, g)[0]:
        if x["level"] != 0 or not x["ok"] or len(x["msg"]) != 5 or not x["scene"]: continue
        e = events(x["scene"])[0]
        A, P = e["actor"], e["patient"]
        mean = [("c", A[0]), ("s", A[1]), ("a", e["relation"]), ("c", P[0]), ("s", P[1])]
        out += list(zip(mean, x["msg"]))
    return out
res = collections.defaultdict(lambda: [0, 0]); per = {}
for l in L:
    for g in range(4):
        t = tokens(l, g)
        if not t: continue
        maj = {m: collections.Counter(c for mm, c in t if mm == m).most_common(1)[0][0] for m in {m for m, _ in t}}
        reg = sum(c == maj[m] for m, c in t); res[(l[2], g)][0] += reg; res[(l[2], g)][1] += len(t)
        per[(l, g)] = (reg, len(t))
for k in sorted(res): print("regular tokens", k, f"{res[k][0]}/{res[k][1]} = {res[k][0]/res[k][1]:.3f}")
up = sum(per[(l, 3)][0] / per[(l, 3)][1] > per[(l, 1)][0] / per[(l, 1)][1] for l in L if (l, 1) in per and (l, 3) in per)
dn = sum(per[(l, 3)][0] / per[(l, 3)][1] < per[(l, 1)][0] / per[(l, 1)][1] for l in L if (l, 1) in per and (l, 3) in per)
print("lineages more regular at G3 than G1:", up, "less:", dn)
