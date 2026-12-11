"""Readable transcripts of Phase 2 runs (no API calls): one markdown file per run directory.

For each episode: phase, sender -> receiver, the scene as the sender saw it, the delivered
message with its byte count and limit, the receiver's answer, the outcome, and any notes.
For lineages: the memories at the audit, proposals, selection scores and accepted packets.

Usage: python scripts/transcripts.py <run_dir> [<run_dir> ...]   (writes <run_dir>/transcript.md)
"""

import json
import sys
from pathlib import Path


def load(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def render_events(events: list[dict]) -> list[str]:
    out = []
    notes: dict[tuple, list] = {}
    for e in events:
        if e["kind"] == "note":
            notes.setdefault(e["episode"], []).append(f"{e['who'].split('@')[0]}→{e['to'].split('@')[0]}: «{e['text']}»")
    current = None
    for e in events:
        k = e["kind"]
        if k == "generation_started":
            out += [f"## Generation {e['generation']} (level {e['level']}, arm {e['arm']})", ""]
            for slot, s in sorted(e["speakers"].items()):
                out.append(f"- {slot}: `{s['uid']}` ({s['joined']}); starting memory: «{s['memory'][:600]}»")
            out.append("")
        elif k == "scored":
            ph = e["phase"]
            if ph != current:
                out += ["", f"### {ph}", "", "| # | sender | scene | message (bytes/limit) | answer | result |", "|---|---|---|---|---|---|"]
                current = ph
            msg = "—" if e.get("message") is None else f"`{e['message']}`"
            size = f"{e['measures']['bytes']}/{e['budget']}" if e.get("measures") else f"—/{e['budget']}"
            res = "✓" if e["exact"] else (e.get("error") or "✗")
            ans = (e.get("answer_text") or "—").replace("|", "/")
            out.append(f"| {e['episode']} | {e['sender_slot']} | {e['scene_text']} | {msg} ({size}) | {ans} | {res} |")
            if ph == "adaptation" and e["episode"] in notes:
                out.append(f"| | | notes: {' · '.join(notes[e['episode']])} | | | |")
        elif k == "audit_started":
            out += ["", "**Memories when practice ended:**", ""] + [f"- {s}: «{m}»" for s, m in sorted(e["frozen_memory"].items())]
            current = None
        elif k == "candidate":
            out += ["", f"**Proposal** (valid: {e['valid']}{'; ' + e['why'] if e.get('why') else ''})", ""]
            if e["valid"]:
                out += [f"- summary: «{e['summary']}»", f"- teaching packet: «{e['packet']}»",
                        f"- language state: «{e['language_state']}»"]
                if e.get("improver"):
                    out.append(f"- improver text carried with it: «{e['improver']}»")
            current = None
        elif k == "selection":
            out += ["", f"**Selection:** accepted = {e['accepted']}; scores {json.dumps(e['scores'], ensure_ascii=False)}", ""]
            current = None
        elif k == "generation_ended":
            s = e["summary"]
            parts = [f"{b}: {s[b]['exact']}/{s[b]['n']}" for b in ("cold_start", "adaptation", "audit_retention", "audit_novel", "audit_common") if s.get(b)]
            out += ["", f"**Generation {s['generation']} totals:** " + "; ".join(parts) + f"; probes: {s['probes']}", ""]
            current = None
    return out


def main() -> None:
    for arg in sys.argv[1:]:
        run = Path(arg)
        gens = [p for p in run.glob("g*/events.jsonl") if p.parent.name[1:].isdigit()]  # skips g*.partial-* dirs
        files = sorted(gens, key=lambda p: int(p.parent.name[1:])) if gens else [run / "events.jsonl"]
        lines = [f"# Transcript: {run.name}", ""]
        for f in files:
            lines += render_events(load(f))
        (run / "transcript.md").write_text("\n".join(lines), encoding="utf-8")
        print(f"wrote {run / 'transcript.md'}")


if __name__ == "__main__":
    main()
