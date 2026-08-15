"""
triage.py — classifies an incoming email into one of four buckets and
extracts a short summary + suggested next action, using Claude.

This is the "judgment" InboxPilot exercises before it ever decides to
interrupt you on Telegram or Discord — the whole point is that not every
email deserves a ping.
"""
from __future__ import annotations

import json
from typing import Any

from llm import ask

CATEGORIES = ("urgent", "action_needed", "fyi", "noise")

_SYSTEM = """You triage a busy professional's incoming email. For the email
given, respond with ONLY a JSON object (no markdown fences, no preamble) with
these exact keys:

{
  "category": one of "urgent" | "action_needed" | "fyi" | "noise",
  "summary": one sentence, plain language, what this email is actually about,
  "suggested_action": one short sentence on what the person should do next,
  "reasoning": one short phrase on why you picked this category
}

Guidance on categories:
- urgent: needs a response within hours (client escalation, time-sensitive
  ask, something breaking, a person waiting on a real-time decision)
- action_needed: needs a reply or action, but not today
- fyi: informational, no action needed, but a human should still see it
- noise: newsletters, automated notifications, marketing, no-reply spam
"""


def triage_email(sender: str, subject: str, body: str) -> dict[str, Any]:
    user_prompt = f"From: {sender}\nSubject: {subject}\n\n{body[:4000]}"
    raw = ask(_SYSTEM, user_prompt, max_tokens=300)

    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        # Fail safe: never silently drop an email if the model returns
        # something unparseable — flag it for a human to look at.
        parsed = {
            "category": "action_needed",
            "summary": subject or "(no subject)",
            "suggested_action": "Model output was unparseable — check this email manually.",
            "reasoning": "triage_parse_failure",
        }

    parsed["category"] = parsed.get("category") if parsed.get("category") in CATEGORIES else "action_needed"
    parsed["sender"] = sender
    parsed["subject"] = subject
    return parsed
