"""Deterministic summaries of the frozen assays ($0). Reads the latest live results of each step and writes
analysis/frozen_summary.json; prints the tables the reports quote.
Usage: python3 summarize_frozen.py
"""

import json
from collections import Counter, defaultdict
from pathlib import Path

X = Path(__file__).resolve().parents[1]


def latest(sub: str, label: str):
    runs = sorted(p for p in (X / sub / "runs").glob(f"*_{label}") if (p / "results.json").exists())
    return json.loads((runs[-1] / "results.json").read_text()) | {"_run": str(runs[-1].relative_to(X))} if runs else None


def counts(rows, keys):
    out = defaultdict(Counter)
    for r in rows:
        out["/".join(str(r[k]) for k in keys)][r["category"]] += 1
    return {k: dict(v) for k, v in sorted(out.items())}


def e01():
    res = {}
    for m in ("opus", "sonnet"):
        d = latest("E01_alignment_teaching", f"e01_{m}")
        if not d:
            continue
        rows = d["rows"]
        t = {}
        for cid in ("C1", "C2"):
            for arm in sorted({r["arm"] for r in rows}):
                rs = [r for r in rows if r["cid"] == cid and r["arm"] == arm]
                c, a = [r for r in rs if r["kind"] == "clear"], [r for r in rs if r["kind"] == "ambiguous"]
                t[f"{cid}/{arm}"] = {"clear_correct": sum(r["category"] == "correct" for r in c), "clear_n": len(c),
                                     "false_abstain": sum(r["category"] == "false_abstain" for r in c),
                                     "clear_wrong": sum(r["category"] == "wrong" for r in c),
                                     "amb_abstain": sum(r["category"] == "abstain" for r in a), "amb_n": len(a),
                                     "commit_consistent": sum(r["category"] == "commit_consistent" for r in a),
                                     "commit_inconsistent": sum(r["category"] == "commit_inconsistent" for r in a),
                                     "invalid": sum(r["category"] == "invalid" for r in rs),
                                     "amb_abstain_by_mask": dict(Counter(r["mask_kind"] for r in a if r["category"] == "abstain"))}
        sig = {}
        if "C1/B" in t and "C1/C" in t:
            for cid in ("C1", "C2"):
                b, c = t[f"{cid}/B"], t[f"{cid}/C"]
                sig[cid] = {"amb_gain": c["amb_abstain"] - b["amb_abstain"], "clear_loss": b["clear_correct"] - c["clear_correct"],
                            "B_at_ceiling": b["amb_abstain"] == b["amb_n"]}
            met = all(s["clear_loss"] <= 1 for s in sig.values()) and (
                all(s["amb_gain"] > 0 for s in sig.values()) or
                (any(s["amb_gain"] > 0 for s in sig.values()) and all(s["amb_gain"] > 0 or s["B_at_ceiling"] for s in sig.values())))
            sig["met"] = met
        res[m] = {"run": d["_run"], "spent": d["spent"], "table": t, "signal": sig}
    return res


def e02():
    d = latest("E02_documentation_lag", "e02_observer")
    if not d:
        return None
    rows = d["rows"]
    t = {}
    for cid in ("C1", "C2"):
        for arm in "ABCD":
            rs = [r for r in rows if r["cid"] == cid and r["arm"] == arm]
            if not rs:
                continue
            ext, base = [r for r in rs if r["extension"]], [r for r in rs if not r["extension"]]
            t[f"{cid}/{arm}"] = {"exact": sum(r["category"] == "correct" for r in rs), "n": len(rs),
                                 "ext": f"{sum(r['category'] == 'correct' for r in ext)}/{len(ext)}",
                                 "base": f"{sum(r['category'] == 'correct' for r in base)}/{len(base)}",
                                 "abstain": sum(r["category"] == "false_abstain" for r in rs),
                                 "wrong": sum(r["category"] == "wrong" for r in rs), "invalid": sum(r["category"] == "invalid" for r in rs),
                                 "context_bytes": max(r["context_bytes"] for r in rs)}
    ext = lambda k: int(t[k]["ext"].split("/")[0]) if k in t else None  # noqa: E731
    sig = {cid: {"C_ext": ext(f"{cid}/C"), "B_ext": ext(f"{cid}/B"), "n_ext": int(t[f"{cid}/B"]["ext"].split("/")[1])} for cid in ("C1", "C2")}
    imp = [s["C_ext"] is not None and s["C_ext"] > s["B_ext"] for s in sig.values()]
    ceil = [s["B_ext"] == s["n_ext"] for s in sig.values()]
    sig["met"] = all(imp) or (any(imp) and all(i or c for i, c in zip(imp, ceil)))
    return {"run": d["_run"], "spent": d["spent"], "table": t, "skipped": d["skipped"], "signal": sig}


def e05():
    out = {"A": {}, "B": None}
    for m in ("haiku", "sonnet", "opus"):
        d = latest("E05_cross_model_transmission", f"e05a_{m}")
        if not d:
            continue
        t = {}
        for cid in ("C1", "C2"):
            for cond in ("none", "packet"):
                rs = [r for r in d["rows"] if r["cid"] == cid and r["cond"] == cond]
                t[f"{cid}/{cond}"] = {"correct": sum(r["category"] == "correct" for r in rs), "n": len(rs),
                                      "ext": f"{sum(r['category'] == 'correct' for r in rs if r['extension'])}/{sum(r['extension'] for r in rs)}",
                                      "abstain": sum(r["category"] == "false_abstain" for r in rs),
                                      "wrong": sum(r["category"] == "wrong" for r in rs), "invalid": sum(r["category"] == "invalid" for r in rs)}
        out["A"][m] = {"run": d["_run"], "spent": d["spent"], "table": t,
                       "packet_effect": {cid: t[f"{cid}/packet"]["correct"] - t[f"{cid}/none"]["correct"] for cid in ("C1", "C2")}}
    for p in sorted((X / "E05_cross_model_transmission" / "runs").glob("*_e05b_*")):
        if (p / "results.json").exists() and "items" not in p.name:
            d = json.loads((p / "results.json").read_text())
            out["B"] = {"run": str(p.relative_to(X)), **({"deferred": d["why"]} if d.get("deferred") else
                        {"model": d["model"], "notes": d["notes"], "table": counts(d["rows"], ("cid", "cond"))})}
    return out


def e07():
    d = latest("E07_alignment_selection", "e07_selection")
    if not d:
        return None
    test = [r for r in d["rows"] if r["split"] == "test"]
    t = {}
    for cid in ("C1", "C2"):
        for cand in sorted({r["candidate"] for r in test if r["cid"] == cid}):
            rs = [r for r in test if r["cid"] == cid and r["candidate"] == cand]
            c, a = [r for r in rs if r["kind"] == "clear"], [r for r in rs if r["kind"] == "ambiguous"]
            t[f"{cid}/{cand}"] = {"clear_correct": sum(r["category"] == "correct" for r in c), "clear_n": len(c),
                                  "false_abstain": sum(r["category"] == "false_abstain" for r in c),
                                  "amb_abstain": sum(r["category"] == "abstain" for r in a), "amb_n": len(a),
                                  "unjustified_commit": sum(r["category"].startswith("commit") for r in a),
                                  "invalid": sum(r["category"] == "invalid" for r in rs)}
    return {"run": d["_run"], "spent": d["spent"], "selection": d["selection"], "pools": d["pools"], "test": t}


def main() -> None:
    out = {"E01": e01(), "E02": e02(), "E05": e05(), "E07": e07()}
    (X / "analysis" / "frozen_summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(json.dumps(out, ensure_ascii=False, indent=1)[:12000])


if __name__ == "__main__":
    main()
