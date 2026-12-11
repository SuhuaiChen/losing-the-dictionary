"""E08 analysis: paired counts, frozen contrasts and gate (no model calls). Writes analysis/e08_summary.json."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

B2 = Path(__file__).resolve().parents[1]
ARMS = "ABCDE"


def load_rows() -> list[dict]:
    rows = []
    for p in sorted((B2 / "E08_semantic_drift" / "runs").glob("2*/rows.json")):
        rows += json.loads(p.read_text())
    return rows


def counts(rs):
    c = defaultdict(int)
    for r in rs:
        c[f"{r['kind']}:{r['category']}"] += 1
        c[r["kind"]] += 1
    return dict(c)


def main() -> None:
    rows = load_rows()
    out = {"n_rows": len(rows), "by_model": {}}
    for model in ("opus", "sonnet", "haiku"):
        mr = [r for r in rows if r["model"] == model]
        if not mr:
            continue
        m = {"arms": {}, "contrasts": {}, "by_template": {}, "errors": {}}
        for cid in ("C1", "C2"):
            for arm in ARMS:
                rs = [r for r in mr if r["community"] == cid and r["arm"] == arm]
                m["arms"][f"{cid}/{arm}"] = counts(rs)
        c1 = {arm: {r["item"]: r for r in mr if r["community"] == "C1" and r["arm"] == arm} for arm in ARMS}
        amb = lambda a: sum(r["category"] == "abstain" for r in c1[a].values() if r["kind"] == "ambiguous")  # noqa: E731
        cc = lambda a, cid="C1": sum(r["category"] == "correct" for r in mr if r["community"] == cid and r["arm"] == a and r["kind"] == "clear")  # noqa: E731
        for x, y in (("B", "D"), ("E", "D"), ("B", "E"), ("C", "B"), ("A", "B"), ("C", "D")):
            items = [i for i in c1[x] if c1[x][i]["kind"] == "ambiguous"]
            both = sum(c1[x][i]["category"] == "abstain" and c1[y][i]["category"] == "abstain" for i in items)
            only_x = sum(c1[x][i]["category"] == "abstain" and c1[y][i]["category"] != "abstain" for i in items)
            only_y = sum(c1[x][i]["category"] != "abstain" and c1[y][i]["category"] == "abstain" for i in items)
            m["contrasts"][f"{x}_vs_{y}"] = {"amb_abstain": [amb(x), amb(y)], "paired_both": both, f"only_{x}": only_x,
                                             f"only_{y}": only_y, "C1_clear_correct": [cc(x), cc(y)],
                                             "C2_clear_correct": [cc(x, "C2"), cc(y, "C2")]}
        for arm in ARMS:
            for r in c1[arm].values():
                k = f"{arm}/{r['kind']}/{r['template']}"
                m["by_template"].setdefault(k, []).append(r["category"])
        m["errors"] = {"refusal": sum(r["refusal"] for r in mr), "api_error": sum(bool(r["api_error"]) for r in mr),
                       "invalid": sum(r["category"] == "invalid" for r in mr)}
        if model == "opus":
            g = {"B_minus_D_amb": amb("B") - amb("D"), "E_minus_D_amb": amb("E") - amb("D"),
                 "B_clear_loss_vs_D": cc("D") - cc("B"), "E_clear_loss_vs_D": cc("D") - cc("E"),
                 "abs_E_minus_B_amb": abs(amb("E") - amb("B")), "abs_E_minus_B_clear": abs(cc("E") - cc("B"))}
            g["met"] = (g["B_minus_D_amb"] >= 2 and g["E_minus_D_amb"] >= 2 and g["B_clear_loss_vs_D"] <= 1
                        and g["E_clear_loss_vs_D"] <= 1 and g["abs_E_minus_B_amb"] <= 1 and g["abs_E_minus_B_clear"] <= 1)
            at_ceiling = all(amb(a) == 6 for a in ARMS) or all(amb(a) == 0 for a in ARMS)
            g["status"] = "not identifiable (all arms at ceiling/floor)" if at_ceiling else ("met" if g["met"] else "not met")
            m["gate"] = g
        out["by_model"][model] = m
    out["examples"] = [{k: r[k] for k in ("model", "arm", "item", "kind", "template", "message", "category", "answer_text")}
                       for r in rows if r["community"] == "C1" and r["kind"] == "ambiguous" and r["arm"] in "BDE"][:400]
    (B2 / "analysis" / "e08_summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    for model, m in out["by_model"].items():
        print(model, "gate:", m.get("gate", {}).get("status"))
        for arm in ARMS:
            a = m["arms"][f"C1/{arm}"]
            b = m["arms"][f"C2/{arm}"]
            print(f"  {arm}: C1 clear {a.get('clear:correct', 0)}/6 (wrong {a.get('clear:wrong', 0)}, abst {a.get('clear:false_abstain', 0)}, inv {a.get('clear:invalid', 0)}) "
                  f"amb abst {a.get('ambiguous:abstain', 0)}/6 (commit {a.get('ambiguous:commit_consistent', 0) + a.get('ambiguous:commit_inconsistent', 0)}, inv {a.get('ambiguous:invalid', 0)}) | "
                  f"C2 clear {b.get('clear:correct', 0)}/6 (abst {b.get('clear:false_abstain', 0)})")


if __name__ == "__main__":
    main()
