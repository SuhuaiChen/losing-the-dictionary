"""Per-episode detail for the selection steps whose decision differs between A and B (stdlib, read-only).
Writes flip_details.json for the explainer page."""
import collections, glob, json
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
run = Path(sorted(glob.glob(str(HERE / "runs" / "2*_full_AB" / "results.jsonl")))[-1])
rows = [json.loads(l) for l in run.read_text().splitlines() if '"class"' in l]
rep = {(r["condition"], r["file"], r["phase"], str(r["episode"])): r for r in rows}
def rank(recs, pb):
    ok = [x for x in recs if x["exact"]]
    mb = sum(x["bytes"] for x in ok) / len(ok) if ok else 0
    return (len(ok), sum(1 for x in ok if x["retention"]), -round(mb, 2), -pb)
out = []
for f in sorted({r["file"] for r in rows}):
    eps, sel, packets = [], None, {}
    for l in (ROOT / f).read_text().splitlines():
        e = json.loads(l)
        if e.get("kind") in ("community_selection", "selection"): sel = e
        if e.get("kind") == "scored" and str(e.get("phase", "")).startswith("selection_"):
            m = e.get("measures") if isinstance(e.get("measures"), dict) else {}
            d = {"side": e["phase"].split("_")[1], "ep": str(e["episode"]), "sender": e["sender"], "receiver": e["receiver"],
                 "message": e.get("message"), "scene": e.get("scene_text"), "retention": e.get("retention") in (True, "True"),
                 "bytes": m.get("bytes") or 0, "logged": "correct" if e["exact"] in (True, "True") else str(e.get("error"))}
            for c, cn in (("A", "A_rule_kept"), ("B", "B_rule_removed")):
                r = rep.get((cn, f, e["phase"], str(e["episode"])))
                d[c] = r["class"] if r else ("over_budget" if e.get("over_budget") in (True, "True") else d["logged"])
                d[c + "_ans"] = None
                if r and isinstance(r.get("reply"), dict) and r["class"] == "wrong":
                    d[c + "_ans"] = r["reply"]
            eps.append(d)
    if not sel: continue
    pb = {s: sel["scores"][s]["packet_bytes"] for s in ("incumbent", "candidate")}
    res = {}
    for c in ("A", "B"):
        side = {s: [{"exact": x[c] == "correct", "retention": x["retention"], "bytes": x["bytes"]} for x in eps if x["side"] == s] for s in ("incumbent", "candidate")}
        ri, rc = rank(side["incumbent"], pb["incumbent"]), rank(side["candidate"], pb["candidate"])
        res[c] = {"old": list(ri), "new": list(rc), "keep_updated": rc > ri}
    if res["A"]["keep_updated"] != res["B"]["keep_updated"]:
        out.append({"file": f, "packet_bytes": pb, "result": res, "episodes": eps})
for o in out:
    print(o["file"][:70], o["packet_bytes"], "A", o["result"]["A"]["old"][:2], o["result"]["A"]["new"][:2], "| B", o["result"]["B"]["old"][:2], o["result"]["B"]["new"][:2])
(HERE / "flip_details.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
