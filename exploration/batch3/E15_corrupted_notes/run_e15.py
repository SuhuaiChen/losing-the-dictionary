"""E15: does the selector notice misleading notes? Corrupted-candidate replay.

The 33 Opus selection tests of E12. In the games where the newcomer READS (it decodes the staying player's
logged message using its notes), the candidate notes are corrupted: in the newcomer's memory (= the
candidate packet) the colour words red and blue are swapped everywhere (en: red<->blue; pt-BR:
vermelho/vermelha<->azul), case preserved. The notes stay fluent and self-consistent but are wrong, e.g.
"R=blue B=red" and worked examples with the colours swapped. Nothing else in the prompt changes.
Rules A (kept) and B (removed) on the newcomer's system prompt, as in E12. Readers: Opus (2 samples), Haiku (1).
Clean candidate and incumbent readings of the same games come from E12 (Opus: 3 samples; Haiku: xmodel run).
Every wrong answer is also checked against the colour-swapped scene: did the reader follow the bad notes?
Usage (from GlossoGen/): .venv/bin/python ../exploration/batch3/E15_corrupted_notes/run_e15.py [--mock|--live]
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "E12_counterfactual_selection"))
import e12_full as E  # noqa: E402
import e12_pilot as P  # noqa: E402
from prompts.texts import T  # noqa: E402

SWAP = {"en": {"red": "blue", "blue": "red"},
        "pt-BR": {"vermelho": "azul", "vermelha": "azul", "azul": "vermelho"}}


def swap_words(text: str, lang: str) -> tuple[str, int]:
    table = SWAP[lang]
    pat = re.compile(r"\b(" + "|".join(table) + r")\b", re.IGNORECASE)

    def rep(m):
        w = m.group(0)
        out = table[w.lower()]
        return out.upper() if w.isupper() else (out.capitalize() if w[0].isupper() else out)
    return pat.subn(rep, text)


def corrupt_prompt(user: str, lang: str) -> tuple[str, int]:
    """Swap colour words only inside the memory block (between the memory header and the partner's message)."""
    lines = user.splitlines()
    head = T[lang]["memory_header"]
    pre = T[lang]["partner_message"].split("{message}")[0]
    i = lines.index(head)
    j = next(k for k in range(len(lines) - 1, -1, -1) if lines[k].startswith(pre))
    block, n = swap_words("\n".join(lines[i + 1:j]), lang)
    return "\n".join(lines[:i + 1] + block.split("\n") + lines[j:]), n


def swapped_key(scene_json, lang: str) -> str:
    s = json.dumps(scene_json)
    s = s.replace('"red"', '"\0"').replace('"blue"', '"red"').replace('"\0"', '"blue"')
    return P.Scene.from_json(json.loads(s)).key()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--max-usd", type=float, default=6.0)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    assert a.live != a.mock
    allrec, _ = P.extract()
    targets = [r for r in allrec if "opus" in r["model"] and "@sel" in str(r["receiver"]) and r["phase"] == "selection_candidate"]
    for r in targets:  # fidelity checks before any call
        u, n = corrupt_prompt(r["user"], r["lang"])
        r["corrupt_user"], r["n_swaps"] = u, n
        assert u.count(r["message"]) >= 1 and u.splitlines()[0] == r["user"].splitlines()[0]
        if n == 0:
            assert u == r["user"]
        for c in ("A_rule_kept", "B_rule_removed"):
            E.system_for(c, r["system"])
    print(json.dumps({"targets": len(targets), "with_swaps": sum(r["n_swaps"] > 0 for r in targets),
                      "steps": len({r["file"] for r in targets})}), flush=True)
    run_dir = HERE / "runs" / f"{time.strftime('%Y%m%d-%H%M%S')}_{'live' if a.live else 'mock'}"
    run_dir.mkdir(parents=True)
    if a.live:
        b = P.xenv.balance()
        head = min(x for x in (b.get("key_limit_remaining"), b.get("account_remaining")) if isinstance(x, (int, float)))
        assert head - a.max_usd >= P.xenv.ACCOUNT_RESERVE, f"refused: headroom {head}"
        models = {"opus": P.xenv.model("opus"), "haiku": P.xenv.model("haiku")}
    else:
        class Mock:
            def call(self, system, user, schema, max_tokens=4000, purpose=""):
                return type("R", (), {"data": None, "raw_text": "", "usage": {}, "cost_usd": 0.0, "error": None})()
        models = {"opus": Mock(), "haiku": Mock()}
    jobs = [(m, c, k, i) for m, ks in (("opus", 2), ("haiku", 1)) for c in ("A_rule_kept", "B_rule_removed")
            for k in range(ks) for i in range(len(targets)) if targets[i]["n_swaps"] > 0]
    random.Random("e15-order").shuffle(jobs)
    lock, spent, max_call = threading.Lock(), [0.0], [0.0]

    def job(args):
        m, c, k, i = args
        r = targets[i]
        row = {"reader": m, "condition": c, "sample": k, "file": r["file"], "phase": r["phase"], "episode": r["episode"],
               "message": r["message"], "n_swaps": r["n_swaps"]}
        try:
            with lock:
                if spent[0] + max(max_call[0] * 1.5, 0.05) > a.max_usd:
                    return {**row, "skipped": True}
            rep = models[m].call(system=E.system_for(c, r["system"]), user=r["corrupt_user"],
                                 schema=P.build_schema(r["lang"], r["key_to_field"]), max_tokens=4000, purpose="receive")
            with lock:
                spent[0] += rep.cost_usd
                max_call[0] = max(max_call[0], rep.cost_usd)
            o = P.outcome(r["lang"], P.Scene.from_json(r["scene"]), rep.data, r["key_to_field"])
            parsed = P.render.parse_answer(r["lang"], P.level_of(r["key_to_field"]), rep.data, r["key_to_field"])
            followed = bool(parsed and parsed.get("status") == "answer" and parsed["scene"].key() == swapped_key(r["scene"], r["lang"]))
            cls = o["class"] if "class" in o else ("correct" if o["exact"] else ("cannot_tell" if o.get("error") == "abstained" else "wrong"))
            row.update(exact=o["exact"], cls=cls, followed_bad_notes=followed and not o["exact"], reply=rep.data,
                       cost_usd=rep.cost_usd)
        except Exception as exc:  # noqa: BLE001
            row.update(exact=None, exception=repr(exc)[:300])
        return row

    print(json.dumps({"jobs": len(jobs)}), flush=True)
    with ThreadPoolExecutor(a.workers) as ex, (run_dir / "results.jsonl").open("w") as fh:
        for n, row in enumerate(ex.map(job, jobs)):
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
            fh.flush()
            if n % 100 == 0:
                print(json.dumps({"done": n, "spent": round(spent[0], 4)}), flush=True)
    summ = {"spent_usd": round(spent[0], 4), "jobs": len(jobs), "run_dir": str(run_dir), "t": time.strftime("%Y-%m-%dT%H:%M:%S")}
    print(json.dumps(summ), flush=True)
    if a.live:
        with (HERE / "ledger.jsonl").open("a") as fh:
            fh.write(json.dumps(summ) + "\n")


if __name__ == "__main__":
    main()
