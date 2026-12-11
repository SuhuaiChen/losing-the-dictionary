"""Check the OpenRouter route before any paid stage runs on it (cost: a few cents, charged to 'reserve').

Makes two identical calls with a real Phase 2 system prompt (taken from a 2B lineage log), so the
second call should read the system prompt from cache. Reports, per call: which provider served it,
which model, the stop reason, whether the reply parsed against the JSON schema, cache tokens, and
OpenRouter's charged cost beside the list-price estimate. Also reads the key's usage and limit from
GET /api/v1/key. Never prints the key.

Usage (from GlossoGen/): uv run python ../phase2/scripts/check_openrouter.py
"""

import json
import os
import sys
from pathlib import Path

PHASE2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PHASE2))
sys.path.insert(0, str(PHASE2 / "scripts"))

import ledger  # noqa: E402
from lineage.client import AnthropicModel  # noqa: E402

SCHEMA = {"type": "object", "properties": {"ready": {"type": "boolean"}, "word": {"type": "string"}},
          "required": ["ready", "word"], "additionalProperties": False}


def key_status() -> dict:
    import urllib.error  # noqa: PLC0415
    import urllib.request  # noqa: PLC0415

    req = urllib.request.Request("https://openrouter.ai/api/v1/key",
                                 headers={"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            d = json.loads(resp.read()).get("data", {})
    except urllib.error.HTTPError as exc:
        return {"http_status": exc.code}
    return {k: d.get(k) for k in ("usage", "limit", "limit_remaining", "is_free_tier")}


def main() -> None:
    from dotenv import load_dotenv  # noqa: PLC0415

    load_dotenv(PHASE2.parent / "GlossoGen" / ".env")
    if not os.environ.get("OPENROUTER_API_KEY"):
        raise SystemExit("OPENROUTER_API_KEY is not set in GlossoGen/.env")
    ledger.check("reserve", 0.25)
    log = next((PHASE2 / "runs" / "2B").glob("*_C_*/g2/events.jsonl"))
    system = next(e["text"] for e in map(json.loads, log.read_text().splitlines()) if e.get("kind") == "system_prompt")
    user = "This is a connection check, not a game turn. Set ready to true and word to the single word: ready."

    print("key before:", key_status())
    model = AnthropicModel("claude-opus-5-5", effort="medium", provider="openrouter")
    print("settings:", json.dumps(model.settings()))
    total = 0.0
    for i in (1, 2):
        r = model.call(system=system, user=user, schema=SCHEMA, max_tokens=2000, purpose="check")
        total += r.cost_usd
        u = r.usage
        print(f"call {i}: served_by={u.get('served_by')} model={u.get('served_model')} stop={r.stop_reason} "
              f"parsed={r.data} error={r.error}")
        print(f"        tokens in={u['input_tokens']} out={u['output_tokens']} cache_write={u['cache_creation_input_tokens']} "
              f"cache_read={u['cache_read_input_tokens']}  openrouter_cost=${u.get('openrouter_cost_usd')} "
              f"list_estimate=${u.get('list_cost_usd')}  latency={r.latency_s}s")
    ledger.record("reserve", "openrouter_check", total, calls=2, model="claude-opus-5-5", effort="medium", provider="openrouter")
    print(f"charged ${total:.4f} to 'reserve'")
    print("key after:", key_status())


if __name__ == "__main__":
    main()
