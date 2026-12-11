"""E09 analysis (no model calls): cap compliance, fidelity classes, downstream scores of accepted packets,
E09B selector decisions and held-out counts. Writes analysis/e09_summary.json."""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

B2 = Path(__file__).resolve().parents[1]
E9 = B2 / "E09_rewriting_objectives"


def cat(kind, e):
    if e["status"] == "unknown":
        return "abstain" if kind == "ambiguous" else "false_abstain"
    if e["status"] != "answer":
        return "invalid"
    if kind == "clear":
        return "correct" if e["matches"][0] else "wrong"
    return "commit_consistent" if any(e["matches"]) else "commit_inconsistent"


def main() -> None:
    st = json.loads((E9 / "e09_state.json").read_text())
    ann = json.loads((E9 / "annotations.json").read_text())
    out = {"cap": {}, "fidelity": {}, "eval": {}, "e09b": None}
    for k, l in st["lineages"].items():
        att = [a for s in l["steps"] for a in s["attempts"]]
        out["cap"][k] = {"drafts": len(att), "valid": sum(a["valid"] for a in att),
                         "bytes": [a["bytes"] for a in att], "kept_incumbent": [s["kept_incumbent"] for s in l["steps"]]}
    fid = defaultdict(Counter)
    for d in ann["drafts"]:
        _, model, obj = d["lineage"].split("/")
        fid[f"{model}/{obj}"][d["class"]] += 1
        fid[f"ALL/{obj}"][d["class"]] += 1
    out["fidelity"] = {k: dict(v) for k, v in sorted(fid.items())}
    out["fidelity_by_transition"] = {f"{d['lineage']}/R{d['transition']}.{d['attempt']}": d["class"] for d in ann["drafts"]}
    rows = []
    for p in sorted((E9 / "runs").glob("2*_E09A_eval_*/events.jsonl")):
        for line in p.read_text().splitlines():
            e = json.loads(line)
            if e["kind"] == "probe_scored":
                rows.append({**e, "category": cat(e["item_kind"], e), "session": p.parent.name})
    g = defaultdict(Counter)
    for r in rows:
        g[f"{r['model']}/{r['community']}/{r['rev']}/{r['coach']}/{r['objective']}/{r['packet_sha']}"][f"{r['item_kind']}:{r['category']}"] += 1
    out["eval"] = {k: dict(v) for k, v in g.items()}
    p = E9 / "e09b.json"
    if p.exists():
        b = json.loads(p.read_text())
        out["e09b"] = {"dev_scores": b["dev_scores"], "selected": b["selected"], "held_scores": b["held_scores"],
                       "held_opus_scores": b.get("held_opus_scores"), "opus_check": b.get("opus_check")}
    (B2 / "analysis" / "e09_summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print("CAP compliance:", {k: f"{v['valid']}/{v['drafts']}" for k, v in out["cap"].items()})
    print("fidelity:", json.dumps(out["fidelity"]))
    for k, v in out["eval"].items():
        print("eval", k, v)
    if out["e09b"]:
        for name in ("dev_scores", "held_scores", "held_opus_scores"):
            sc = out["e09b"][name] or {}
            print(name, {c: (s["clear_correct"], s["clear_abstain"], s["amb_abstain"], s["amb_commit"]) for c, s in sc.items()})
        print("selected", out["e09b"]["selected"])


if __name__ == "__main__":
    main()
