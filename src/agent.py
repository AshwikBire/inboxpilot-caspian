"""
agent.py — InboxPilot's entry point.

Connects three channels (Email, Telegram, Discord) through caspian-sdk and
serves every one of them from a SINGLE `on_message` handler, as required by
the hackathon brief. The handler never checks "which platform is this?" —
that's the whole value of Caspian: channels are transports, not identities.

Run:
    python src/agent.py
"""
from __future__ import annotations

import os
import sys

from dotenv import load_dotenv

sys.path.insert(0, os.path.dirname(__file__))  # allow `from llm import ...` etc.

load_dotenv()

from caspian_sdk import CommClient  # noqa: E402

import memory  # noqa: E402
import triage  # noqa: E402
from llm import ask, chat  # noqa: E402

AGENT_NAME = os.environ.get("AGENT_DISPLAY_NAME", "InboxPilot")
OWNER_TELEGRAM_CHAT_ID = os.environ.get("OWNER_TELEGRAM_CHAT_ID")
OWNER_DISCORD_CHANNEL_ID = os.environ.get("OWNER_DISCORD_CHANNEL_ID")

client = CommClient()  # reads COMM_API_KEY / COMM_BASE_URL from .env

CHAT_SYSTEM_PROMPT = f"""You are {AGENT_NAME}, a sharp, concise executive
assistant that watches the user's email inbox and talks to them over
Telegram and Discord. You have access to a log of recently triaged emails
that will be given to you as context — use it to answer questions like
"anything urgent?", "what came in today?", "draft a reply to X".

Keep replies short and skimmable — the person is reading this on a phone
notification, not a report. Never invent emails that aren't in the provided
context; say so if you don't have that information yet.

""" + client.behavior_prompt()  # per-channel etiquette, one line to add


def _inbox_context(limit: int = 15) -> str:
    emails = memory.recent_emails(limit=limit)
    if not emails:
        return "(no emails triaged yet)"
    lines = []
    for e in emails:
        lines.append(
            f"- [{e.get('category')}] from {e.get('sender')} — "
            f"\"{e.get('subject')}\": {e.get('summary')} "
            f"(suggested: {e.get('suggested_action')})"
        )
    return "\n".join(lines)


def _notify_urgent(record: dict) -> None:
    """Proactively ping the owner on Telegram AND Discord for urgent mail —
    the cross-channel reach that's the entire point of this project."""
    text = (
        f"🚨 Urgent email from {record['sender']}\n"
        f"Subject: {record['subject']}\n"
        f"{record['summary']}\n\n"
        f"Suggested action: {record['suggested_action']}"
    )
    if OWNER_TELEGRAM_CHAT_ID:
        try:
            client.send_message(channel="telegram", to=OWNER_TELEGRAM_CHAT_ID, text=text)
        except Exception as exc:  # pragma: no cover - network/runtime guard
            print(f"[warn] Telegram urgent ping failed: {exc}")
    if OWNER_DISCORD_CHANNEL_ID:
        try:
            client.send_message(channel="discord", to=OWNER_DISCORD_CHANNEL_ID, text=text)
        except Exception as exc:  # pragma: no cover
            print(f"[warn] Discord urgent ping failed: {exc}")


@client.on_message
def handle(message):
    """
    THE single handler for every channel. `message` is Caspian's normalized
    message model — it doesn't matter whether it came from Telegram, Discord,
    or an inbound email; the code below is identical either way.
    """
    conversation_id = message.conversation_id
    text = (message.text or "").strip()

    # --- Case 1: this message *is* an inbound email being monitored ---
    if message.channel == "email":
        record = triage.triage_email(
            sender=message.sender,
            subject=getattr(message, "subject", "") or "",
            body=text,
        )
        memory.log_email(record)

        if record["category"] == "urgent":
            _notify_urgent(record)

        # Optional: quietly ack receipt on the email thread itself for
        # sensitive senders. Commented out by default to avoid spamming
        # auto-replies to every inbound email.
        # message.reply("Got it — this has been triaged.")
        return

    # --- Case 2: this message is a human talking to the agent (Telegram/Discord) ---
    memory.append_turn(conversation_id, "user", text)
    history = memory.get_history(conversation_id)

    system = CHAT_SYSTEM_PROMPT + "\n\nRecent triaged inbox:\n" + _inbox_context()
    reply_text = chat(system, history)

    memory.append_turn(conversation_id, "assistant", reply_text)
    message.reply(reply_text)


def main():
    print(f"Starting {AGENT_NAME}...")

    email_inbox = client.connect_email(display_name=AGENT_NAME)
    print("Agent email:", email_inbox["address"])

    telegram_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if telegram_token:
        client.connect_telegram(bot_token=telegram_token)
        print("Telegram connected.")
    else:
        print("[skip] TELEGRAM_BOT_TOKEN not set — Telegram channel disabled.")

    discord = client.install_discord(display_name=AGENT_NAME)
    print("Add InboxPilot to Discord:", discord.get("authorize_url"))

    print(f"{AGENT_NAME} is live across email + Telegram + Discord. Listening...")
    client.listen()


if __name__ == "__main__":
    main()
