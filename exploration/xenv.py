"""Exploration batch 1: shared bootstrap, ledger and model access (EXPLORATION_BATCH_1_REVISED.md 3, 11).

Import this module first in every exploration entry point. It
  - stops Python writing bytecode caches, so importing Phase 2/3 code never writes into those folders
    (they are read-only for this batch);
  - loads the Phase 3 client (Anthropic-pinned OpenRouter route, provider check) by file path, so it can
    be used beside Phase 2's packages without a name collision;
  - keeps the batch ledger (exploration/ledger.jsonl) and refuses any launch whose bound would pass its
    test's cap, the $34 batch cap, or leave less than the $20 account reserve.
Never prints credentials.
"""

from __future__ import annotations

import importlib.util
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[1]
X = ROOT / "exploration"
PHASE2 = ROOT / "phase2"
PHASE3 = ROOT / "phase3"
LEDGER = X / "ledger.jsonl"

# Researcher approval, 2026-12-10: "I approve Opus 5.5, Sonnet 5.5 and Haiku 5.5, with a hard total
# spending cap of $34." Per-test caps are the plan's (section 3); no reallocation without approval.
TEST_CAPS = {"E00": 4.0, "E01": 7.0, "E02": 4.0, "E05": 6.0, "E07": 5.0, "E03": 8.0}
BATCH_CAP = 34.0
ACCOUNT_RESERVE = 20.0
MODELS = {"opus": "claude-opus-5-5", "sonnet": "claude-sonnet-5-5", "haiku": "claude-haiku-5-5"}

_spec = importlib.util.spec_from_file_location("p3client", PHASE3 / "lineage" / "client.py")
client = importlib.util.module_from_spec(_spec)
sys.modules["p3client"] = client
_spec.loader.exec_module(client)


def load_env() -> None:
    from dotenv import load_dotenv  # noqa: PLC0415

    load_dotenv(ROOT / "GlossoGen" / ".env")
    if not os.environ.get("OPENROUTER_API_KEY"):
        raise SystemExit("OPENROUTER_API_KEY is not set in GlossoGen/.env")


def model(name: str):
    """A live model on the Anthropic-pinned OpenRouter route (Phase 3 client, provider-checked)."""
    load_env()
    return client.AnthropicModel(MODELS.get(name, name), effort="medium", provider="openrouter")


# ------------------------------------------------------------------ ledger
def spent(test: str | None = None) -> float:
    if not LEDGER.exists():
        return 0.0
    tot = 0.0
    for line in LEDGER.read_text().splitlines():
        if line.strip():
            e = json.loads(line)
            if test is None or e["test"] == test:
                tot += e["cost_usd"]
    return tot


def remaining(test: str) -> float:
    return min(TEST_CAPS[test] - spent(test), BATCH_CAP - spent())


def balance() -> dict:
    """Free: this key's headroom and the account's remaining credit. Never prints the key."""
    load_env()

    def get(url):
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read()).get("data", {})
        except (urllib.error.URLError, TimeoutError) as exc:
            return {"error": str(exc)[:200]}

    k, c = get("https://openrouter.ai/api/v1/key"), get("https://openrouter.ai/api/v1/credits")
    out = {"key_limit_remaining": k.get("limit_remaining"), "time": time.strftime("%Y-%m-%dT%H:%M:%S")}
    if isinstance(c.get("total_credits"), (int, float)):
        out["account_remaining"] = round(c["total_credits"] - c["total_usage"], 4)
    return out


def check(test: str, bound: float, live: bool = True) -> dict:
    """Refuse a launch whose worst-case bound passes the test cap, the batch cap or the reserve."""
    if spent(test) + bound > TEST_CAPS[test] + 1e-9:
        raise SystemExit(f"refused: {test} spent ${spent(test):.3f} + bound ${bound:.2f} > cap ${TEST_CAPS[test]}")
    if spent() + bound > BATCH_CAP + 1e-9:
        raise SystemExit(f"refused: batch spent ${spent():.3f} + bound ${bound:.2f} > ${BATCH_CAP}")
    if not live:
        return {}
    b = balance()
    for key in ("account_remaining", "key_limit_remaining"):
        if isinstance(b.get(key), (int, float)) and b[key] - bound < ACCOUNT_RESERVE:
            raise SystemExit(f"refused: {key} ${b[key]:.2f} - bound ${bound:.2f} < reserve ${ACCOUNT_RESERVE}")
    return b


def record(test: str, label: str, cost_usd: float, **extra) -> None:
    X.mkdir(exist_ok=True)
    with LEDGER.open("a") as fh:
        fh.write(json.dumps({"test": test, "label": label, "cost_usd": round(cost_usd, 6),
                             "time": time.strftime("%Y-%m-%dT%H:%M:%S"), **extra}) + "\n")


def run_dir(test_dir: str, label: str, mock: bool) -> Path:
    d = X / test_dir / "runs" / ("mock" if mock else "") / f"{time.strftime('%Y%m%d-%H%M%S')}_{label}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def jlog(path: Path):
    def log(kind: str, **data) -> None:
        with path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "kind": kind, **data},
                                ensure_ascii=False, default=str) + "\n")
    return log
