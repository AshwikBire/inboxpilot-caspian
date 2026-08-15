# Demo video shot list (aim for 2–3 minutes)

Judges are told: *"a working prototype with a unique idea will be valued
more than a polished but common solution."* So prioritize showing it
actually work end-to-end over slick editing.

1. **0:00–0:20 — The hook.** Screen-record your real inbox (or a seeded
   test inbox). Say out loud: "Somewhere in here is one email that actually
   needs me today, and I have no way to know without opening all of them."

2. **0:20–0:40 — Show the code, briefly.** Open `src/agent.py`, scroll to
   the single `@client.on_message` handler. Point out: "this one function
   handles email, Telegram, and Discord — no per-channel bot code."

3. **0:40–1:10 — Send a test email** (from a second inbox) that's clearly
   urgent ("Client X — production is down, need your sign-off by 5pm").
   Cut to your **phone**: show the Telegram push notification AND the
   Discord notification arriving within seconds, same message.

4. **1:10–1:40 — Chat with it.** From Telegram, type: `anything urgent
   today?` — show the reply referencing the email from step 3. Then switch
   to **Discord** and ask a follow-up (`draft a reply to that one`) — show
   that it remembers context even though you switched channels.

5. **1:40–2:00 — Show a noise email being filtered.** Send a newsletter-style
   test email, show it does NOT trigger a ping, then ask "what came in that
   wasn't urgent?" and show it's logged but quiet.

6. **2:00–2:20 — Close.** One sentence on why this matters: "the agent
   decides when to interrupt me — I don't have to go find it." Show the
   GitHub repo URL on screen.

## Recording tips
- Use OBS or QuickTime screen recording; split-screen laptop (code/inbox)
  and phone (via a phone mirroring app or just film it) works well.
- Seed 3–4 test emails ahead of time so triage results are realistic and
  varied (1 urgent, 1 action_needed, 1 fyi, 1 noise).
- Upload unlisted to YouTube or use Loom; link it in the submission form
  and in the repo README.
