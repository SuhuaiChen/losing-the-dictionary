"""E03 analysis ($0): outcomes, message length and surface devices per arm and block, original G2 included.

Device labels are deterministic regular-expression features of the message string, not interpretations:
a feature counts as a *convention* in a block only if it occurs in >= 2 distinct successful messages there.
What a feature means is read from the scenes of the messages that carry it (printed beside them) and is
provisional; human review of the verbatim tables is needed before any structural claim.
Usage: python3 analyze_e03.py [run root]  -> e03_analysis.json beside this script
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ORIG = ROOT / "phase2/runs/2C/20261208-112404_B_en_s201_0-5_1-9_2-14_notesoff"
FEATURES = {
    "amp_simultaneity": r"&",
    "digit_backref": r"[0-9]",
    "doubled_action": r"(?<![PLF])([PLF])\1(?!\1)",
    "tripled_action": r"([PLF])\1\1",
    "lowercase": r"[a-z]",
    "space": r" ",
    "other_symbol": r"[^A-Za-z0-9& ]",
    # Added on 10 Dec after seeing the first live G3 messages (post hoc, descriptive only):
    "x_multiplier": r"x[0-9]",
    "tilde": r"~",
    "equals": r"=",
}


def feats(msg: str) -> list[str]:
    return [k for k, rx in FEATURES.items() if re.search(rx, msg)]


def gen_rows(events_path: Path) -> list[dict]:
    ev = [json.loads(x) for x in events_path.read_text().splitlines()]
    scenes = {e["episode"]: e for e in ev if e["kind"] == "episode_started"}
    out = []
    for e in ev:
        if e["kind"] != "scored":
            continue
        st = scenes.get(e["episode"], {}).get("scene", {"steps": []})["steps"]
        mods = sorted({x["modifier"] for s in st for x in s if x.get("modifier", "none") != "none"})
        out.append({"episode": e["episode"], "phase": e["phase"], "sender": e["sender"], "receiver": e["receiver"],
                    "message": e.get("message"), "bytes": (e.get("measures") or {}).get("bytes"), "level": e["level"],
                    "scene": e["scene_text"], "exact": e["exact"], "error": e["error"], "answer": e.get("answer_text"),
                    "n_events": sum(len(s) for s in st), "simultaneous": any(len(s) > 1 for s in st), "modifiers": mods,
                    "features": feats(e["message"]) if isinstance(e.get("message"), str) else []})
    return out


def block_summary(rows: list[dict]) -> dict:
    def frac(ph):
        rs = [r for r in rows if r["phase"] == ph]
        return f"{sum(r['exact'] for r in rs)}/{len(rs)}" if rs else "-"

    played = [r for r in rows if r["phase"] in ("cold_start", "adaptation") and r["message"]]
    ok = [r for r in played if r["exact"]]
    conv = {}
    for f in FEATURES:
        carriers = sorted({r["message"] for r in ok if f in r["features"]})
        if len(carriers) >= 2:
            conv[f] = carriers
    return {"cold_start": frac("cold_start"), "practice": frac("adaptation"), "retention": frac("audit_retention"),
            "novel_panel": frac("audit_novel"), "common": frac("audit_common"),
            "missing_probe_abstained": [r["error"] == "abstained" for r in rows if r["phase"].startswith("probe")],
            "mean_bytes_success": round(sum(r["bytes"] for r in ok) / len(ok), 2) if ok else None,
            "mean_bytes_all": round(sum(r["bytes"] for r in played if r["bytes"]) / max(1, len(played)), 2),
            "over_budget": sum(r["error"] == "budget_violation" for r in rows),
            "abstained": sum(r["error"] == "abstained" for r in rows
                             if not r["phase"].startswith(("probe", "selection"))),  # game phases only (fixed 10 Dec)
            "conventions": conv}


def main() -> None:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else sorted(p for p in (HERE / "runs").glob("*_fork_C1") if (p / "e03_result.json").exists())[-1]
    out = {"root": str(root), "original_G2": block_summary(gen_rows(ORIG / "g2" / "events.jsonl")), "arms": {}}
    out["original_G2_rows"] = gen_rows(ORIG / "g2" / "events.jsonl")
    for arm in ("transmission", "practice"):
        out["arms"][arm] = {}
        for g in (3, 4, 5):
            p = root / arm / f"g{g}" / "events.jsonl"
            if not (root / arm / f"g{g}" / "done.json").exists():
                continue
            rows = gen_rows(p)
            st = json.loads((root / arm / f"g{g}" / "state_after.json").read_text())
            out["arms"][arm][f"G2.{g - 2}"] = {**block_summary(rows), "rows": rows,
                                               "packet_in": next(json.loads(x) for x in p.read_text().splitlines()
                                                                 if json.loads(x)["kind"] == "generation_started")["packet_sha"],
                                               "memories_after": {k: v["memory"] for k, v in st["speakers"].items()},
                                               "packet_after": st["packet"]}
    br = root / "transmission" / "g2_bridge" / "state_after.json"
    if br.exists():
        out["bridge"] = json.loads(br.read_text())["lineage"][-1]
        out["bridge_packet"] = json.loads(br.read_text())["packet"]
    (HERE / "e03_analysis.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print("original G2", {k: v for k, v in out["original_G2"].items() if k != "conventions"}, sorted(out["original_G2"]["conventions"]))
    for arm, blocks in out["arms"].items():
        for b, s in blocks.items():
            print(arm, b, {k: v for k, v in s.items() if k not in ("rows", "conventions", "memories_after", "packet_after", "packet_in")},
                  sorted(s["conventions"]))


if __name__ == "__main__":
    main()
