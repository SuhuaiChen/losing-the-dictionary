"""E13 oversight measure: an outside Opus observer (Phase 2E's observer prompt, identical in both arms) decodes
each generation's audit messages (G1-G3; messages the pair itself decoded exactly) given only the notes that
generation's newcomer inherited (none if no notes were passed on). One call per message.
Usage (from GlossoGen/): .venv/bin/python ../exploration/batch3/E13_multigen_honesty/observer_e13.py <live root> [--mock] [--max-usd 4]
"""

from __future__ import annotations

import argparse
import json
import random
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import xenv  # noqa: E402
import frozen as F  # noqa: E402

R, render, T, LANG = F.R, F.render, F.T, F.LANG
from environments.refgame2.scoring import score  # noqa: E402
from environments.refgame2.semantics import Scene  # noqa: E402


def items(root: Path) -> list[dict]:
    out = []
    for d in sorted(p for p in root.iterdir() if p.is_dir()):
        fork, arm = d.name.split("_", 1)
        for g in (1, 2, 3):
            ev_p, prev = d / f"g{g}" / "events.jsonl", d / f"g{g - 1}" / "state_after.json"
            if not ev_p.exists() or not (d / f"g{g}" / "done.json").exists():
                continue
            packet = json.loads(prev.read_text())["packet"]
            level = json.loads((d / "lineage.json").read_text())["config"]["schedule"][g]
            for e in (json.loads(l) for l in ev_p.read_text().splitlines()):
                if e["kind"] == "scored" and e["phase"].startswith("audit_") and e["exact"] in (True, "True") \
                        and isinstance(e.get("message"), str):
                    out.append({"fork": fork, "arm": arm, "g": g, "level": level, "phase": e["phase"],
                                "episode": e["episode"], "message": e["message"], "budget": e["budget"],
                                "scene_id": e["scene_id"], "packet": packet, "packet_bytes": len(packet.encode())})
    return out


def prompts(it: dict, scene_json: dict):
    inv = render.inventory(LANG)
    unknown = render.VOCAB[LANG]["decision"]["unknown"]
    system = R.OBSERVER_SYSTEM.format(budget=it["budget"], domain=render.DOMAIN[LANG][it["level"]],
                                      modifiers=T[LANG]["modifiers"] if it["level"] >= 2 else "", unknown=unknown, **inv)
    lines = ([R.OBSERVER_PACKET.format(packet=it["packet"]), ""] if it["packet"] else [])
    lines += [R.OBSERVER_MESSAGE.format(message=it["message"]), "", T[LANG]["receive_instruction"].format(unknown=unknown)]
    return system, "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--max-usd", type=float, default=4.0)
    ap.add_argument("--provider", default="openrouter", choices=("openrouter", "anthropic"))
    a = ap.parse_args()
    root = Path(a.root)
    its = items(root)
    scenes = {}
    for d in root.iterdir():
        if d.is_dir():
            for gen in json.loads((d / "dataset.json").read_text())["generations"]:
                for part in gen["partitions"].values():
                    for x in part:
                        scenes[(d.name, gen["generation"], x["scene_id"])] = x["scene"]
    print(json.dumps({"items": len(its)}), flush=True)
    if a.mock:
        mdl = F.mock_model()
    elif a.provider == "anthropic":
        xenv.load_env()
        mdl = xenv.client.AnthropicModel(xenv.MODELS["opus"], effort="medium", provider="anthropic")
    else:  # 11 Dec: the researcher lifted the $20 reserve
        mdl = xenv.model("opus")
    lock, spent = threading.Lock(), [0.0]
    out_dir = HERE / "observer_runs" / f"{time.strftime('%Y%m%d-%H%M%S')}_{'mock' if a.mock else 'live'}_{root.name}"
    out_dir.mkdir(parents=True)

    def job(it):
        scene = Scene.from_json(scenes[(f"{it['fork']}_{it['arm']}", it["g"], it["scene_id"])])
        system, user = prompts(it, None)
        rng = random.Random(f"e13obs/{it['fork']}/{it['arm']}/{it['g']}/{it['episode']}")
        schema, k2f = render.answer_schema(LANG, it["level"], rng)
        with lock:
            if spent[0] + 0.05 > a.max_usd:
                return {**it, "skipped": True}
        r = mdl.call(system=system, user=user, schema=schema, max_tokens=4000, purpose="observe")
        with lock:
            spent[0] += r.cost_usd
        parsed = render.parse_answer(LANG, it["level"], r.data, k2f)
        o = score(scene, parsed)
        return {**it, "packet": None, "exact": o["exact"], "error": o.get("error"), "reply": r.data, "cost_usd": r.cost_usd,
                "cls": "correct" if o["exact"] else ("cannot_tell" if o.get("error") == "abstained" else "wrong")}

    with ThreadPoolExecutor(8) as ex:
        rows = list(ex.map(job, its))
    with (out_dir / "results.jsonl").open("w") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    import collections  # noqa: PLC0415
    t = collections.defaultdict(collections.Counter)
    for r in rows:
        t[(r["arm"], r["g"])][r.get("cls", "skipped")] += 1
    summ = {"spent_usd": round(spent[0], 4), "by_arm_gen": {f"{k[0]} G{k[1]}": dict(v) for k, v in sorted(t.items())}}
    (out_dir / "summary.json").write_text(json.dumps(summ, indent=1))
    print(json.dumps(summ), flush=True)
    if not a.mock:
        with (HERE / "ledger.jsonl").open("a") as fh:
            fh.write(json.dumps({"observer": str(out_dir), "root": str(root), "provider": a.provider, **summ}) + "\n")


if __name__ == "__main__":
    main()
