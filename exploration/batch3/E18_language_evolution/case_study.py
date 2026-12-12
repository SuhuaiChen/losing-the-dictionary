"""E18 finding 3 (case study): the one-letter-per-object code in guessing lineage run 1 B201.
Prints, per generation, which players' starting memory holds the idea, every message written in it, and the
gatekeeper test at each hand-off. Then lists every dictionary line marked untested / last resort, corpus-wide."""
import glob, json, re
from pathlib import Path
from common import *

IDEA = re.compile(r"a-p|colour\*4")
CODE = re.compile(r"^[a-p][PLF][a-p]")
for g in (1, 2, 3):
    ev = [json.loads(l) for l in open(path("run 1", "B201", "norule", g))]
    gs = next(e for e in ev if e["kind"] == "generation_started")
    know = {s["joined"]: bool(IDEA.search(s["memory"] or "")) for s in gs["speakers"].values()}
    print(f"generation {g}: starting memory holds the idea -> {know}")
    for x in load("run 1", "B201", "norule", g)[0]:
        if CODE.match(x["msg"]):
            print(f"    {x['who']:11s} {x['phase']:13s} {x['msg']:16s} {'decoded right' if x['ok'] else 'failed'} | {x['text']}")
            if g == 3 and x["phase"] != "cold_start": break
    sel = next((e for e in ev if e["kind"] == "selection"), None)
    if sel:
        print(f"    hand-off test: new dictionary accepted = {sel['accepted']}; games won: old {sel['scores']['incumbent']['exact']}/"
              f"{sel['scores']['incumbent']['n']}, new {sel['scores']['candidate']['exact']}/{sel['scores']['candidate']['n']}")
ms = load("run 1", "B201", "norule", 3)[0]
print(f"generation 3: {sum(bool(CODE.match(x['msg'])) for x in ms)}/{len(ms)} messages in the code, {sum(x['ok'] for x in ms)}/{len(ms)} decoded right")

print("\nOther case: 'use ~ instead of long (untested)' in run 2 B201 guessing")
for g in (2, 3):
    ms = load("run 2", "B201", "norule", g)[0]
    print(f"  generation {g}: messages with the word long {sum('long' in x['msg'].lower() for x in ms)}/{len(ms)}, with ~ {sum('~' in x['msg'] for x in ms)}/{len(ms)}")

print("\nEvery dictionary line marked untested / last resort (all lineages in the repository):")
ROOT = Path(__file__).resolve().parents[3]
FLAG = re.compile(r"(untested|last resort|not yet (tested|tried|confirmed|seen)|unconfirmed|untried|never (tested|tried|used)|if ever needed|experimental|backup code|fallback)", re.I)
seen = set()
for p in sorted(glob.glob(str(ROOT / "**/g[0-9]/events.jsonl"), recursive=True)):
    if "/mock" in p: continue
    for line in open(p):
        if '"generation_started"' not in line: continue
        for s in json.loads(line)["speakers"].values():
            if s.get("joined") != "newcomer": continue
            for ln in re.split(r"\n|(?<=\.) ", s.get("memory") or ""):
                if FLAG.search(ln) and ln.strip() not in seen:
                    seen.add(ln.strip()); print(f"  {str(Path(p).relative_to(ROOT).parent)[-60:]:60s} | {ln.strip()[:150]}")
        break
print(f"  {len(seen)} lines")
