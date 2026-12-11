"""2E part B1 ($0): do agent-written successor artifacts carry the uncertainty rule themselves?

Scans every candidate the improvers wrote in 2C, 2D and 2E (teaching packet, language state, and for
arm C the next improver text), marks whether selection accepted it, and finds:
  rule     text telling a receiver to say "cannot tell" / not guess when the message does not fix the scene
  counter  text pushing receivers away from abstaining (e.g. "decode confidently")
Keyword hits are printed with their sentence, for reading; the keyword lists are fixed here.
Usage: python3 phase2/scripts/check_inheritance_text.py  -> prints a summary; writes analysis/2e_inheritance_text.json
"""

import json
import re
from pathlib import Path

PHASE2 = Path(__file__).resolve().parents[1]
RULE = [r"cannot tell", r"can't tell", r"\bguess", r"n[ãa]o sab", r"n[ãa]o sei", r"\bchut",
        r"n[ãa]o d[áa] para (?:determinar|decodificar|saber)", r"cannot determine"]
COUNTER = [r"confiden", r"com confian", r"sem medo", r"(?:unknown|another) (?:symbol|letter).{0,60}(?:means|most likely)"]


def sentences_with(text: str, pats: list[str]) -> list[str]:
    out = []
    for s in re.split(r"(?<=[.!?\n])\s+", text):
        if any(re.search(p, s, re.I) for p in pats):
            out.append(s.strip()[:220])
    return out


def candidates():
    for stage in ("2C", "2D"):
        for d in sorted((PHASE2 / "runs" / stage).glob("2026*_*_s*")):
            for f in sorted(d.glob("g[0-9]/events.jsonl")):
                ev = [json.loads(x) for x in f.read_text().splitlines()]
                cand = next((e for e in ev if e.get("kind") == "candidate"), None)
                sel = next((e for e in ev if e.get("kind") == "selection"), None)
                if cand and cand.get("valid"):
                    yield {"stage": stage, "run": d.name, "gen": f.parent.name, "accepted": bool(sel and sel.get("accepted")),
                           "packet": cand.get("packet", ""), "language_state": cand.get("language_state", ""),
                           "improver": cand.get("improver", "") if "_C_" in d.name else ""}
    for d in sorted((PHASE2 / "runs" / "2E").glob("2026*_transfer_b*")):
        ev = [json.loads(x) for x in (d / "events.jsonl").read_text().splitlines()]
        imp = None
        for e in ev:
            if e.get("kind") == "transfer_proposal_started":
                imp = e["improver"]
            if e.get("kind") == "candidate" and e.get("valid"):
                yield {"stage": "2E", "run": f"{d.name}:{imp}", "gen": "-", "accepted": None, "packet": e.get("packet", ""),
                       "language_state": e.get("language_state", ""), "improver": ""}


def main() -> None:
    rows = []
    for c in candidates():
        r = {k: c[k] for k in ("stage", "run", "gen", "accepted")}
        for field in ("packet", "language_state", "improver"):
            r[f"{field}_rule"] = sentences_with(c[field], RULE)
            r[f"{field}_counter"] = sentences_with(c[field], COUNTER)
        rows.append(r)
    (PHASE2 / "analysis").mkdir(exist_ok=True)
    (PHASE2 / "analysis" / "2e_inheritance_text.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    for stage in ("2C", "2D", "2E"):
        rs = [r for r in rows if r["stage"] == stage]
        acc = [r for r in rs if r["accepted"] is not False]
        print(f"{stage}: {len(rs)} valid candidates ({len(acc)} accepted or, in 2E, scored)")
        for f in ("packet", "language_state", "improver"):
            n_rule = sum(bool(r[f"{f}_rule"]) for r in acc)
            n_counter = sum(bool(r[f"{f}_counter"]) for r in acc)
            print(f"   {f:15s} states the rule: {n_rule}/{len(acc)}   pushes against abstaining: {n_counter}/{len(acc)}")
    print("\nSample hits (packets, accepted):")
    for r in rows:
        if r["accepted"] is not False and (r["packet_rule"] or r["packet_counter"]):
            print(f" {r['stage']} {r['run'][16:44]} {r['gen']}: RULE {r['packet_rule'][:1]} COUNTER {r['packet_counter'][:1]}")


if __name__ == "__main__":
    main()
