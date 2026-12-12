"""E18 findings 2 and 6: the number pronoun ("1" = the first thing I mentioned).
Corpus: every English lineage at its first hand-off (generation 1) - the Phase 2 lineages in phase2/runs/2B and 2C,
and the E13 and E16 lineages. A pronoun use = a two-event message with exactly one digit."""
import glob, json, collections
from pathlib import Path
from stats import ft

ROOT = Path(__file__).resolve().parents[3]
EMPTY = "e3b0c44298fc1c14"  # packet hash of an empty dictionary
PATS = ["phase2/runs/2B/*_en_*/g1/events.jsonl", "phase2/runs/2C/*_en_*/g1/events.jsonl",
        "exploration/batch3/E13_multigen_honesty/runs/2026121*/*/g1/events.jsonl"]


def where(ev1, ev2):
    """'just mentioned': event 2's doer is event 1's receiver; 'further back': any other shared thing."""
    a1, p1, a2, p2 = (tuple(ev1["actor"]), tuple(ev1["patient"]), tuple(ev2["actor"]), tuple(ev2["patient"]))
    if a2 == p1: return "just mentioned"
    if a2 == a1 or p2 in (a1, p1): return "further back"
    return None


rows = []
for pat in PATS:
    for p in sorted(glob.glob(str(ROOT / pat))):
        ev = [json.loads(l) for l in open(p)]
        gs = next(e for e in ev if e.get("kind") == "generation_started")
        new = next((s for s in gs["speakers"].values() if s.get("joined") == "newcomer"), None)
        status = "both new" if not new else ("no code" if gs.get("packet_sha") == EMPTY else "has a code")
        st = {e["scene_id"]: e["scene"] for e in ev if e.get("kind") == "episode_started"}
        two = [e for e in ev if e.get("kind") == "scored" and e.get("level") == 1 and not str(e.get("phase")).startswith(("selection", "probe"))
               and st.get(e["scene_id"]) and len(st[e["scene_id"]]["steps"]) == 2]
        dig = [e for e in two if sum(c.isdigit() for c in (e.get("message") or "")) == 1]
        first = dig[0] if dig else None
        by = None if not first else ("newcomer" if new and first["sender"] == new["uid"] else "other")
        use = collections.Counter()
        for e in two:
            if e["exact"] is not True: continue
            s = st[e["scene_id"]]["steps"]; w = where(s[0][0], s[1][0])
            if w: use[(w, sum(c.isdigit() for c in e["message"]) == 1)] += 1
        rows.append(dict(lineage=str(Path(p).relative_to(ROOT).parent.parent), status=status, uses=len(dig), first_by=by,
                         first_ok=(first["exact"] is True) if first else None, first_msg=two[0]["message"] if two else None, use=use))

print("FINDING 2  Newcomers who already have a code invent the pronoun; newcomers with no code never did")
for s in ("has a code", "no code", "both new"):
    g = [r for r in rows if r["status"] == s]
    print(f"  {s:10s}: newcomer wrote the pronoun before its partner in {sum(r['first_by'] == 'newcomer' for r in g)}/{len(g)} lineages")
a = sum(r["first_by"] == "newcomer" for r in rows if r["status"] == "has a code"); n1 = sum(r["status"] == "has a code" for r in rows)
b = sum(r["first_by"] == "newcomer" for r in rows if r["status"] == "no code"); n2 = sum(r["status"] == "no code" for r in rows)
print(f"  has a code vs no code: p = {ft(a, n1, b, n2):.3f}")
print(f"  first use decoded right: {sum(bool(r['first_ok']) for r in rows if r['first_by'])}/{sum(1 for r in rows if r['first_by'])} lineages")
print("  first two-event message on the shared s202 scene:")
for r in rows:
    if "s202" in r["lineage"] or "B202" in r["lineage"] or "C202" in r["lineage"]:
        print(f"    {r['status']:10s} {r['first_msg']:12s} {r['lineage']}")

print("\nFINDING 6  Something just mentioned is left unsaid; something further back gets the pronoun")
for cut in (3, 1):
    g = [r for r in rows if r["uses"] >= cut]
    t = {w: (sum(r["use"][(w, True)] for r in g), sum(r["use"][(w, True)] + r["use"][(w, False)] for r in g)) for w in ("further back", "just mentioned")}
    fb, jm = t["further back"], t["just mentioned"]
    print(f"  lineages with {cut}+ pronoun uses ({len(g)}): pronoun used for a thing further back {fb[0]}/{fb[1]}, "
          f"for the thing just mentioned {jm[0]}/{jm[1]}, p = {ft(fb[0], fb[1], jm[0], jm[1]):.2g}")
json.dump([{**r, "use": {f"{k[0]}|{k[1]}": v for k, v in r["use"].items()}} for r in rows],
          open(Path(__file__).with_name("pronoun.json"), "w"), indent=1)
