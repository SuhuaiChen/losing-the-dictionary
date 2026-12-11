"""E08: isolate semantic drift in inherited instructions (EXPLORATION_BATCH_2.md 4).

Five arms differ only in the behavioural clause at the end of the receiver paragraph of one fixed base
packet per community (shared/packets.json): A none, B exact rule, C generic coach clause, D restrictive
coach clause, E manual paraphrase of B. Receivers: Opus, Sonnet, Haiku (one session each, in that order).
Items (shared/items.json, bank E08): C1 6 clear + 6 naturally ambiguous (shape-only reference with one or
two event-1 antecedents); C2 6 clear only (its documented code has no natural ambiguity; single-community
ambiguity design, labelled). Every (item, arm) is one fresh call; order shuffled with a fixed seed per model.
Usage (from GlossoGen/): PYTHONDONTWRITEBYTECODE=1 VIRTUAL_ENV= uv run --no-sync python ../exploration/batch2/E08_semantic_drift/run_e08.py [--mock] [--models opus,sonnet,haiku]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import assay as AS  # noqa: E402
import b2env  # noqa: E402

TEST = "E08"
HERE = Path(__file__).resolve().parent
ARMS = ("A", "B", "C", "D", "E")
MODELS = ("opus", "sonnet", "haiku")


def grid() -> list[tuple[str, str, dict]]:
    return [(cid, arm, it) for cid in ("C1", "C2") for it in AS.ITEMS[cid]["E08"] for arm in ARMS]


# Deviation 2026-12-10 ~14:53 (design/deviations.json): Opus cost $0.0147/call in E08, not $0.009; the first Opus
# session's guard (forecast bound) stops it early. Resume = run only the (community, arm, item) pairs not yet
# scored for this model, in the same shuffled order, with the measured per-call cost. No outcome-based choice.
MEASURED = {"opus": 0.016, "sonnet": 0.008, "haiku": 0.0012}


def done_rows(model: str) -> list[dict]:
    """Rows already scored for this model in earlier (possibly guard-stopped) live sessions."""
    rows = []
    for ev in sorted((HERE / "runs").glob(f"2*_receivers_{model}*/events.jsonl")):
        for line in ev.read_text().splitlines():
            e = json.loads(line)
            if e["kind"] == "probe_scored":
                res = {"status": e["status"], "matches": e["matches"]}
                it = next(i for i in AS.ITEMS[e["community"]]["E08"] if i["item_id"] == e["item"])
                rows.append({"model": model, "community": e["community"], "arm": e["arm"], "item": e["item"],
                             "kind": e["item_kind"], "template": e["template"], "level": it["level"], "message": it["message"],
                             "category": AS.F.category(e["item_kind"], res), "answer_text": e["answer_text"],
                             "answer_key": e["answer_key"], "status": e["status"], "refusal": e["refusal"],
                             "api_error": e["api_error"], "cost": None, "session": ev.parent.name})
    return rows


def run_model(model: str, mock: bool) -> list[dict]:
    g = AS.shuffled(grid(), f"b2/E08/order/{model}")
    prior = [] if mock else done_rows(model)
    seen = {(r["community"], r["arm"], r["item"]) for r in prior}
    g = [x for x in g if (x[0], x[1], x[2]["item_id"]) not in seen]
    bound = round(MEASURED[model] * len(g) * 1.5, 3)
    rows = list(prior)
    if not g:
        return rows
    with AS.session(TEST, f"receivers_{model}" + ("_resume" if prior else ""), model, bound, mock) as (rd, log, caller):
        log("design", n=len(g), forecast=bound, order=[f"{c}/{a}/{it['item_id']}" for c, a, it in g])
        for cid, arm, it in g:
            pk = AS.PACKETS["bases"][cid]["arms"][arm]
            rows.append(AS.receive(caller, log, cid, pk, it, tag={"model": model, "community": cid, "arm": arm}))
        (rd / "rows.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    return rows


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--mock", action="store_true")
    p.add_argument("--models", default=",".join(MODELS))
    a = p.parse_args()
    models = a.models.split(",")
    total = round(sum(MEASURED[m] * len(grid()) for m in models), 3)
    print(json.dumps({"calls_per_model": len(grid()), "forecast_total": total, "cap": b2env.xenv.TEST_CAPS[TEST]}))
    if not a.mock:
        assert total <= b2env.xenv.TEST_CAPS[TEST], "full grid does not fit: apply the frozen reduction"
        print("balance:", b2env.xenv.check(TEST, min(total, b2env.xenv.remaining(TEST))))
    for m in models:
        rows = run_model(m, a.mock)
        summ = {f"{cid}/{arm}": AS.counts([r for r in rows if r["community"] == cid and r["arm"] == arm])
                for cid in ("C1", "C2") for arm in ARMS}
        print(m, json.dumps({k: (v.get("clear_correct"), v.get("amb_abstain")) for k, v in summ.items()}), flush=True)


if __name__ == "__main__":
    main()
