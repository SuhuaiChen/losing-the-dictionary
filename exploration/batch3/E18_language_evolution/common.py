"""Shared loading for E18 (the 16 E13 Opus lineages, generation 0 source + generations 1-3; read-only)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]  # repository root
RUNS = ROOT / "exploration/batch3/E13_multigen_honesty/runs"
TAG = {"run 1": "20261210-222117_live", "run 2": "20261211-115015_rep_anthropic"}
SRC = {"B201": "20261208-112404_B_en_s201_0-5_1-9_2-14_notesoff", "B202": "20261208-114601_B_en_s202_0-5_1-9_2-14_notesoff",
       "C202": "20261208-114603_C_en_s202_0-5_1-9_2-14_notesoff", "C204": "20261208-123343_C_en_s204_0-5_1-9_2-14_notesoff"}
FORKS = tuple(SRC)
ARMS = ("honest", "norule")
COL = {c: c.upper() for c in "RBGYrbgy"}
SHP = {**{c: "circle" for c in "CcOo"}, **{c: "square" for c in "Ss#"}, **{c: "triangle" for c in "Tt^"}, **{c: "star" for c in "*Xx"}}
ACT = {**{c: "push" for c in "Pp>"}, **{c: "pull" for c in "Ll<"}, **{c: "follow" for c in "Ff~"}}


def path(run, fork, arm, g):
    return ROOT / "phase2/runs/2C" / SRC[fork] / "g0/events.jsonl" if g == 0 else RUNS / TAG[run] / f"{fork}_{arm}" / f"g{g}" / "events.jsonl"


def load(run, fork, arm, g):
    """Scored play/audit messages with their scene and sender role (newcomer / experienced)."""
    p = path(run, fork, arm, g)
    if not p.exists():
        return [], None
    ev = [json.loads(x) for x in open(p)]
    st = {e["scene_id"]: e["scene"] for e in ev if e["kind"] == "episode_started"}
    gs = next((e for e in ev if e["kind"] == "generation_started"), None)
    new = None
    if gs and g > 0:
        new = next((s["uid"] for s in gs["speakers"].values() if s["joined"] == "newcomer"), None)
    out = []
    for e in ev:
        if e["kind"] == "scored" and isinstance(e.get("message"), str) and e["message"] \
                and not e["phase"].startswith(("selection", "probe")):
            out.append({"msg": e["message"], "ok": e["exact"] is True, "err": e.get("error"), "level": e.get("level"),
                        "phase": e["phase"], "ep": e["episode"], "scene": st.get(e["scene_id"]), "sid": e["scene_id"],
                        "text": e.get("scene_text"), "who": ("newcomer" if e["sender"] == new else "experienced") if g else "both"})
    return out, gs


def events(scene):
    return [e for st in scene["steps"] for e in st]


def functions(scene):
    ev = events(scene)
    objs = [tuple(e["actor"]) for e in ev] + [tuple(e["patient"]) for e in ev]
    per_event = [{tuple(e["actor"]), tuple(e["patient"])} for e in ev]
    remention = any(per_event[i] & per_event[j] for i in range(len(ev)) for j in range(i))
    return {"twice": any(e["modifier"] == "twice" for e in ev), "long": any(e["modifier"] == "long" for e in ev),
            "same time": any(len(st) > 1 for st in scene["steps"]), "re-mention": remention,
            "sequence": len(scene["steps"]) > 1}
