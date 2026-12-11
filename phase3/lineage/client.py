"""Model access for Phase 3 (copied from phase2/lineage/client.py, unchanged there).

Phase 3 change (phase_3.md 10): every OpenRouter response is checked for the provider and model that
actually served it. A response served by anyone but Anthropic, or by another model, raises
ProviderMismatch after its cost is recorded: a provider change never silently replaces the model.

---- Phase 2 docstring:
Model access for Phase 2: one stateless call per turn, a structured JSON reply, exact usage and cost.

Same contract as Phase 0.5's client (phase05/environments/refgame/client.py, left unchanged):
a refusal, a max_tokens stop or an unparseable reply comes back as data=None and is never
repaired or re-prompted. Transport errors are retried by the SDK (max_retries), and the cost
of every completed call is charged. Differences from Phase 0.5: max_tokens is set per call,
because the improver writes several bounded artifacts, and prices cover Opus 5.5 and Sonnet 5.5.
"""

from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass, field

# $/MTok, Claude API. Checked 2026-12-08 against the claude-api skill's model table
# (Opus 5.5: $4 input, $20 output, cache reads $0.20; 5-minute cache writes are 1.25x input).
PRICES = {
    "claude-opus-5-5": {"input": 4.0, "output": 20.0, "cache_read": 0.20, "cache_write": 5.0},
    "claude-sonnet-5-5": {"input": 2.0, "output": 10.0, "cache_read": 0.10, "cache_write": 2.50},
    # Haiku 5.5 (prompts up to 100K tokens; checked 2026-12-09 against the claude-api skill and OpenRouter's
    # model list). Cache rates assumed at the usual 0.1x / 1.25x of input; the ledger uses OpenRouter's charge.
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50, "cache_read": 0.01, "cache_write": 0.125},
}


@dataclass
class Reply:
    data: dict | None
    raw_text: str = ""
    stop_reason: str | None = None
    usage: dict = field(default_factory=dict)
    cost_usd: float = 0.0
    latency_s: float = 0.0
    error: str | None = None


# OpenRouter serves the same models through an Anthropic Messages-compatible endpoint
# (https://openrouter.ai/api + /v1/messages, Bearer auth). Requests are pinned to Anthropic's own
# servers, with no fallback to Bedrock, Vertex or Azure, so the model and its behaviour match the
# direct API. Checked 2026-12-08 against openrouter.ai/docs (Messages API, provider routing, usage).
OPENROUTER_BASE_URL = "https://openrouter.ai/api"
OPENROUTER_IDS = {"claude-opus-5-5": "anthropic/claude-opus-5.5", "claude-sonnet-5-5": "anthropic/claude-sonnet-5.5",
                  "claude-haiku-5-5": "anthropic/claude-haiku-5.5"}
OPENROUTER_PIN = {"only": ["anthropic"], "allow_fallbacks": False, "require_parameters": True}


def cost_of(model: str, usage: dict) -> float:
    p = PRICES[model]
    return (usage.get("input_tokens", 0) * p["input"] + usage.get("output_tokens", 0) * p["output"]
            + usage.get("cache_read_input_tokens", 0) * p["cache_read"]
            + usage.get("cache_creation_input_tokens", 0) * p["cache_write"]) / 1e6


class ProviderMismatch(RuntimeError):
    def __init__(self, msg: str, reply: "Reply") -> None:
        super().__init__(msg)
        self.reply = reply


EXPECTED_SERVED_BY = "Anthropic"


class AnthropicModel:
    """provider="anthropic": the Claude API directly (ANTHROPIC_API_KEY).
    provider="openrouter": the same request through OpenRouter (OPENROUTER_API_KEY), pinned to Anthropic.
    The request body is identical apart from the model id and the routing pin. The charged cost is
    OpenRouter's own usage.cost when it reports one; the list-price estimate is kept beside it."""

    def __init__(self, model: str = "claude-opus-5-5", effort: str = "medium", provider: str = "openrouter") -> None:
        import anthropic  # noqa: PLC0415

        if model not in PRICES:
            raise ValueError(f"no price for {model}")
        if provider == "openrouter":
            key = os.environ.get("OPENROUTER_API_KEY")
            if not key:
                raise RuntimeError("OPENROUTER_API_KEY is not set (put it in GlossoGen/.env)")
            # An explicit auth_token stops the SDK from reading ANTHROPIC_API_KEY, so that key is never sent to OpenRouter.
            self.client = anthropic.Anthropic(base_url=OPENROUTER_BASE_URL, auth_token=key, max_retries=4, timeout=300.0)
            self.route_model, self.extra_body = OPENROUTER_IDS[model], {"provider": OPENROUTER_PIN}
        elif provider == "anthropic":
            self.client = anthropic.Anthropic(max_retries=4, timeout=300.0)  # a dead connection (e.g. after sleep) fails and retries
            self.route_model, self.extra_body = model, None
        else:
            raise ValueError(f"unknown provider {provider}")
        self.model = model
        self.effort = effort
        self.provider = provider

    def settings(self) -> dict:
        s = {"model": self.model, "thinking": "adaptive", "effort": self.effort, "provider": self.provider,
             "caching": "system prompt (ephemeral)", "structured_output": "output_config.format json_schema"}
        if self.provider == "openrouter":
            s |= {"route_model": self.route_model, "base_url": OPENROUTER_BASE_URL, "routing": OPENROUTER_PIN}
        return s

    def call(self, system: str, user: str, schema: dict, max_tokens: int = 4000, purpose: str = "") -> Reply:
        start = time.monotonic()
        response = self.client.messages.create(
            model=self.route_model, max_tokens=max_tokens, thinking={"type": "adaptive"},
            system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
            messages=[{"role": "user", "content": user}],
            output_config={"effort": self.effort, "format": {"type": "json_schema", "schema": schema}},
            extra_body=self.extra_body,
        )
        u = response.usage
        usage = {"input_tokens": u.input_tokens or 0, "output_tokens": u.output_tokens or 0,
                 "cache_read_input_tokens": getattr(u, "cache_read_input_tokens", 0) or 0,
                 "cache_creation_input_tokens": getattr(u, "cache_creation_input_tokens", 0) or 0}
        cost = list_cost = cost_of(self.model, usage)
        if self.provider == "openrouter":
            charged = getattr(u, "cost", None)
            usage |= {"list_cost_usd": round(list_cost, 6), "openrouter_cost_usd": charged,
                      "served_by": getattr(response, "provider", None), "served_model": response.model}
            if isinstance(charged, (int, float)):
                cost = float(charged)
            served_by, served_model = usage["served_by"], usage["served_model"]
            if served_by != EXPECTED_SERVED_BY or served_model != self.route_model:
                bad = Reply(data=None, usage=usage, cost_usd=cost, latency_s=round(time.monotonic() - start, 2),
                            error=f"provider mismatch: served_by={served_by} model={served_model}")
                raise ProviderMismatch(bad.error, bad)
        text = "".join(b.text for b in response.content if b.type == "text")
        reply = Reply(data=None, raw_text=text, stop_reason=response.stop_reason, usage=usage,
                      cost_usd=cost, latency_s=round(time.monotonic() - start, 2))
        if response.stop_reason in ("refusal", "max_tokens"):
            details = getattr(response, "stop_details", None)
            reply.error = f"stop_reason={response.stop_reason}; category={getattr(details, 'category', None)}"
            return reply
        try:
            reply.data = json.loads(text)
        except json.JSONDecodeError as exc:
            reply.error = f"unparseable: {exc}"
        return reply


class MockModel:
    """Scripted replies for offline tests: responder(purpose, system, user, schema) -> dict | None.
    Every request is kept in .calls, so tests can assert what each call actually saw."""

    def __init__(self, responder, cost_per_call: float = 0.0) -> None:
        self.responder = responder
        self.calls: list[dict] = []
        self.model = "mock"
        self.cost_per_call = cost_per_call

    def settings(self) -> dict:
        return {"model": "mock"}

    def call(self, system: str, user: str, schema: dict, max_tokens: int = 4000, purpose: str = "") -> Reply:
        self.calls.append({"purpose": purpose, "system": system, "user": user, "schema": schema})
        data = self.responder(purpose, system, user, schema)
        if data is None:
            return Reply(data=None, error="mock: no reply", cost_usd=self.cost_per_call)
        return Reply(data=data, raw_text=json.dumps(data, ensure_ascii=False), cost_usd=self.cost_per_call,
                     usage={"input_tokens": 0, "output_tokens": 0})
