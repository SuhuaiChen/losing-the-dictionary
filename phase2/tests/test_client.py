"""Offline checks of the OpenRouter route: the request that leaves the machine, and the cost it records.
No network: the SDK's HTTP client is swapped for a transport that captures the request and returns a canned reply."""

import json

import httpx2 as httpx
import pytest

from lineage.client import OPENROUTER_PIN, AnthropicModel, cost_of

REPLY = {"id": "gen-1", "type": "message", "role": "assistant", "model": "anthropic/claude-opus-5.5", "provider": "Anthropic",
         "content": [{"type": "text", "text": "{\"ok\": true}"}], "stop_reason": "end_turn", "stop_sequence": None,
         "usage": {"input_tokens": 100, "output_tokens": 50, "cache_read_input_tokens": 2000,
                   "cache_creation_input_tokens": 0, "cost": 0.00123}}


def _captured(model, reply=REPLY):
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"], seen["headers"], seen["body"] = str(request.url), request.headers, json.loads(request.content)
        return httpx.Response(200, json=reply)

    model.client = model.client.with_options(http_client=httpx.Client(transport=httpx.MockTransport(handler)))
    return seen


def test_openrouter_request_is_pinned_to_anthropic_and_never_sends_the_anthropic_key(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "or-test-key")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "anthropic-secret")
    m = AnthropicModel("claude-opus-5-5", effort="medium", provider="openrouter")
    seen = _captured(m)
    r = m.call(system="SYS", user="hi", schema={"type": "object"}, max_tokens=100)
    assert seen["url"] == "https://openrouter.ai/api/v1/messages"
    assert seen["headers"]["authorization"] == "Bearer or-test-key"
    assert "anthropic-secret" not in json.dumps(dict(seen["headers"]))
    b = seen["body"]
    assert b["model"] == "anthropic/claude-opus-5.5" and b["provider"] == OPENROUTER_PIN
    assert b["thinking"] == {"type": "adaptive"} and b["output_config"]["effort"] == "medium"
    assert b["output_config"]["format"]["type"] == "json_schema"
    assert b["system"][0]["cache_control"] == {"type": "ephemeral"}
    assert r.data == {"ok": True}
    assert r.cost_usd == pytest.approx(0.00123)  # OpenRouter's charged cost is what the guard and ledger see
    assert r.usage["list_cost_usd"] == pytest.approx(cost_of("claude-opus-5-5", r.usage))
    assert r.usage["served_by"] == "Anthropic"


def test_openrouter_falls_back_to_list_price_when_no_cost_is_reported(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "or-test-key")
    m = AnthropicModel("claude-opus-5-5", provider="openrouter")
    reply = json.loads(json.dumps(REPLY)); del reply["usage"]["cost"]
    _captured(m, reply)
    r = m.call(system="SYS", user="hi", schema={"type": "object"})
    assert r.cost_usd == pytest.approx(r.usage["list_cost_usd"]) and r.cost_usd > 0


def test_direct_anthropic_route_is_unchanged(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "anthropic-secret")
    m = AnthropicModel("claude-opus-5-5", provider="anthropic")
    seen = _captured(m)
    m.call(system="SYS", user="hi", schema={"type": "object"})
    assert seen["url"] == "https://api.anthropic.com/v1/messages"
    assert seen["body"]["model"] == "claude-opus-5-5" and "provider" not in seen["body"]


def test_openrouter_without_key_refuses(monkeypatch):
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="OPENROUTER_API_KEY"):
        AnthropicModel("claude-opus-5-5", provider="openrouter")
