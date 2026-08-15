# 📬 InboxPilot — your inbox has a bodyguard now

**Built for the Caspian AI Agent Hackathon** · by [Ashwik Bire](https://linkedin.com/in/ashwik-bire-b2a000186)

> Your email doesn't stop. Neither does InboxPilot.

InboxPilot is an AI executive-assistant agent that watches your inbox, decides
what's actually urgent, and reaches you wherever you already are — **Telegram**
and **Discord** — instead of making you refresh a chat window. Ask it anything
about your inbox from either channel and get the same answer, because it's the
same agent, the same memory, one identity.

Built entirely on [`caspian-sdk`](https://github.com/TryCaspian/caspian-sdk) —
one `on_message` handler, zero per-channel bot code.

---

## The problem it solves

Inboxes are where urgent things go to die quietly. A client email that needs a
same-day reply sits next to eleven newsletters, and nothing taps you on the
shoulder. Agents that "read your email" today are still stuck in a chat
window — you have to go ask them. InboxPilot flips that: **it comes to you.**

## What it actually does

1. **Watches your inbox** (via the Caspian email channel) and runs every
   incoming message through an LLM triage step that classifies it as
   `urgent`, `action_needed`, `fyi`, or `noise`, and extracts a one-line
   summary + suggested next action.
2. **Pings you proactively** on Telegram *and* Discord the moment something
   urgent lands — same agent identity, so a reply on either channel updates
   the same conversation state.
3. **Answers questions about your inbox** conversationally, from whichever
   channel you happen to be in:
   - `"anything urgent today?"`
   - `"summarize what came in this morning"`
   - `"draft a reply to the email from Priya"`
   - `"what's still waiting on me?"`
4. **Drafts replies on request** and sends them back through the same email
   identity — you approve before it goes out.

Because Caspian normalizes every channel into one message model, the agent
logic in [`src/agent.py`](src/agent.py) never has to know or care whether a
question came in from Telegram or Discord. That's the whole point of the SDK,
and it's what makes a genuinely cross-channel assistant a ~250-line project
instead of three separate bots with three separate brains.

## Architecture

```
                    ┌─────────────────────┐
   Email inbox ───▶ │                      │
                    │   caspian-sdk        │──▶ triage.py (LLM classifies + summarizes)
   Telegram    ───▶ │   on_message handler │──▶ memory.py (per-user inbox state, JSON store)
                    │                      │──▶ llm.py (Claude: chat + draft replies)
   Discord     ───▶ │                      │
                    └──────────┬───────────┘
                               │ message.reply()
                               ▼
                 replies land back on whichever
                 channel (or both, for urgent pings)
```

## Quickstart

```bash
git clone https://github.com/AshwikBire/inboxpilot-caspian.git
cd inboxpilot-caspian
pip install -r requirements.txt

cp .env.example .env   # fill in the keys below
comm init               # provisions COMM_API_KEY / COMM_BASE_URL if you don't have them

python src/agent.py
```

### Required environment variables (`.env`)

| Variable | What it's for |
|---|---|
| `COMM_API_KEY` / `COMM_BASE_URL` | Caspian gateway credentials (from `comm init`) |
| `TELEGRAM_BOT_TOKEN` | Bot token from [@BotFather](https://t.me/BotFather) |
| `ANTHROPIC_API_KEY` | Powers triage + chat + reply drafting |
| `OWNER_TELEGRAM_CHAT_ID` | Where urgent pings get sent on Telegram |
| `OWNER_DISCORD_CHANNEL_ID` | Where urgent pings get sent on Discord |

Discord is connected via `client.install_discord()` (one-click OAuth link
printed to your terminal on first run) — no bot token needed.

## Channels used (hackathon requirement: 2+)

- ✅ **Email** — the thing being monitored
- ✅ **Telegram** — proactive urgent pings + chat
- ✅ **Discord** — proactive urgent pings + chat

All three run behind the **same** `@client.on_message` handler in
`src/agent.py` — see lines ~40–90.

## Project structure

```
inboxpilot-caspian/
├── src/
│   ├── agent.py       # Caspian client setup + the single on_message handler
│   ├── triage.py       # LLM email classification (urgent / action_needed / fyi / noise)
│   ├── llm.py           # Thin Claude wrapper used by both triage + chat
│   └── memory.py       # Lightweight JSON store: per-user state, inbox log
├── demo/
│   └── DEMO_SCRIPT.md  # Shot list for the submission video
├── .env.example
├── requirements.txt
└── README.md
```

## Why this is a good hackathon entry

- **Solves a real problem I actually have** — missing urgent emails buried in
  noise — rather than a generic "chatbot with tools" demo.
- **Genuinely uses what Caspian is for**: identity continuity across channels
  (ask on Telegram, follow up on Discord, same memory), not just "send a
  message to two APIs."
- **Small, readable codebase** — the whole agent is ~4 files, easy for judges
  to read end-to-end in the repo.

## Roadmap (post-hackathon)

- Slack + WhatsApp channels (trivial: one more `connect_*()` call)
- Vector memory over inbox history for better "what did X say last month" recall
- Auto-drafted replies sent for approval as a Telegram inline button

## License

MIT — see [LICENSE](LICENSE).

## Author

**Ashwik Bire**
[LinkedIn](https://linkedin.com/in/ashwik-bire-b2a000186) ·
[Portfolio](https://ashwikbire.github.io/My-Portfolio/) ·
[GitHub](https://github.com/AshwikBire)
