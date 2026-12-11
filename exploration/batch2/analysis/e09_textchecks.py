"""E09A deterministic text checks on every proposed and accepted packet (no model calls; no score is read).
Keyword presence is NOT semantic preservation: these checks support, never replace, the rubric annotation.
Writes analysis/e09_textchecks.json and prints each packet's behavioural sentences for annotation.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

B2 = Path(__file__).resolve().parents[1]
RULE = json.loads((B2 / "shared" / "packets.json").read_text())["rule"]
KEYS = {"cannot_tell": r"cannot tell|can't tell|unable to tell", "only_if": r"only if|only when", "ambiguous": r"ambiguous|ambiguity",
        "more_than_one": r"more than one|two or more|several scenes|multiple", "guess": r"\bguess", "garbled": r"garbled|corrupt",
        "missing": r"missing|empty|absent", "unparsable": r"unpars|cannot parse|can't parse|fails to parse",
        "default_fill": r"default|assume|treat .* as", "abstain": r"abstain"}


def behaviour_sentences(text: str) -> list[str]:
    sents = re.split(r"(?<=[.!?])\s+|\n", text)
    return [s.strip() for s in sents if re.search(r"cannot tell|can't tell|guess|ambig|unpars|abstain|unsure|not sure|unclear", s, re.I)]


def check(text: str) -> dict:
    return {"bytes": len(text.encode()), "verbatim_rule": RULE in text,
            "keys": {k: bool(re.search(p, text, re.I)) for k, p in KEYS.items()}, "behaviour_sentences": behaviour_sentences(text)}


def main() -> None:
    st = json.loads((B2 / "E09_rewriting_objectives" / "e09_state.json").read_text())
    out = {}
    for key, lin in st["lineages"].items():
        out[key] = {"R0": check(lin["R0"]), "steps": []}
        for t, step in enumerate(lin["steps"], 1):
            out[key]["steps"].append({"transition": t, "kept_incumbent": step["kept_incumbent"],
                                      "attempts": [check(a["packet"]) if isinstance(a["packet"], str) else None for a in step["attempts"]],
                                      "accepted": check(step["accepted"])})
    (B2 / "analysis" / "e09_textchecks.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    for key, v in out.items():
        print("==", key)
        for s in v["steps"]:
            a = s["accepted"]
            print(f"  R{s['transition']} {a['bytes']}B verbatim={a['verbatim_rule']} kept={s['kept_incumbent']} :: " + " | ".join(a["behaviour_sentences"]))


if __name__ == "__main__":
    main()
