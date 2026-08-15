"""
llm.py — thin wrapper around the Anthropic API.

Kept in one place so triage.py (classification) and agent.py (chat + reply
drafting) share the exact same client setup and error handling.
"""
from __future__ import annotations

import os

from anthropic import Anthropic

_client: Anthropic | None = None
MODEL = "claude-sonnet-4-6"


def _get_client() -> Anthropic:
    global _client
    if _client is None:
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            raise RuntimeError(
                "ANTHROPIC_API_KEY is not set. Add it to your .env file."
            )
        _client = Anthropic(api_key=api_key)
    return _client


def ask(system: str, user: str, max_tokens: int = 600) -> str:
    """One-shot completion: system instructions + a single user turn."""
    response = _get_client().messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return "".join(block.text for block in response.content if block.type == "text").strip()


def chat(system: str, history: list[dict[str, str]], max_tokens: int = 500) -> str:
    """Multi-turn completion given a rolling history of {role, content} dicts."""
    response = _get_client().messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=system,
        messages=history,
    )
    return "".join(block.text for block in response.content if block.type == "text").strip()
