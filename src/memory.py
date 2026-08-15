"""
memory.py — tiny JSON-file store so InboxPilot remembers:
  - the last N triaged emails (the "inbox log")
  - a short rolling chat history per user, keyed by their Caspian
    conversation id (which stays stable for a person across channels)

This is intentionally simple (no DB) so the whole project stays readable
for hackathon judges. Swap for Redis/Postgres for production use.
"""
from __future__ import annotations

import json
import os
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

_LOCK = threading.Lock()
_STORE_PATH = Path(os.environ.get("INBOXPILOT_STORE", "inboxpilot_store.json"))

_DEFAULT_STATE: dict[str, Any] = {
    "inbox_log": [],       # list of triaged email records, newest first
    "conversations": {},   # conversation_id -> list of {role, content}
}


def _load() -> dict[str, Any]:
    if not _STORE_PATH.exists():
        return json.loads(json.dumps(_DEFAULT_STATE))
    try:
        return json.loads(_STORE_PATH.read_text())
    except (json.JSONDecodeError, OSError):
        return json.loads(json.dumps(_DEFAULT_STATE))


def _save(state: dict[str, Any]) -> None:
    _STORE_PATH.write_text(json.dumps(state, indent=2))


def log_email(triage: dict[str, Any]) -> None:
    """Store a triaged email record (see triage.py for the shape)."""
    with _LOCK:
        state = _load()
        record = {**triage, "logged_at": datetime.now(timezone.utc).isoformat()}
        state["inbox_log"].insert(0, record)
        state["inbox_log"] = state["inbox_log"][:200]  # keep it bounded
        _save(state)


def recent_emails(limit: int = 20, category: str | None = None) -> list[dict[str, Any]]:
    with _LOCK:
        state = _load()
        items = state["inbox_log"]
        if category:
            items = [i for i in items if i.get("category") == category]
        return items[:limit]


def append_turn(conversation_id: str, role: str, content: str, max_turns: int = 20) -> None:
    with _LOCK:
        state = _load()
        history = state["conversations"].setdefault(conversation_id, [])
        history.append({"role": role, "content": content})
        state["conversations"][conversation_id] = history[-max_turns:]
        _save(state)


def get_history(conversation_id: str) -> list[dict[str, Any]]:
    with _LOCK:
        state = _load()
        return state["conversations"].get(conversation_id, [])
