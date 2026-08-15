# Getting this onto GitHub + submitting

## 1. Unzip and initialize git

```bash
unzip inboxpilot-caspian.zip
cd inboxpilot-caspian
git init
git add .
git commit -m "InboxPilot: cross-channel inbox triage agent (Caspian hackathon)"
```

## 2. Create the repo on GitHub

Go to https://github.com/new and create it under your account
(**AshwikBire**):

- Repository name: `inboxpilot-caspian` (or whatever you prefer)
- Visibility: **Public** (required by the hackathon rules)
- Do NOT initialize with a README/gitignore/license — you already have them.

## 3. Push

```bash
git branch -M main
git remote add origin https://github.com/AshwikBire/inboxpilot-caspian.git
git push -u origin main
```

## 4. Fill in real credentials locally (never commit these)

```bash
cp .env.example .env
# then edit .env with your real keys
```

Get `COMM_API_KEY` / `COMM_BASE_URL` by running `comm init` after
`pip install caspian-sdk` (or `pip install -r requirements.txt`), get a
Telegram bot token from [@BotFather](https://t.me/BotFather), and an
`ANTHROPIC_API_KEY` from https://console.anthropic.com.

## 5. Add repo polish that helps judges (optional but recommended)

- **Topics**: on the repo page → gear icon next to "About" → add topics
  `caspian-sdk`, `ai-agent`, `hackathon`, `telegram-bot`, `discord-bot`
- **About section**: add a one-line description + the demo video link once
  you have it
- **Repo description**: "AI executive assistant that triages your inbox and
  pings you on Telegram + Discord — built on caspian-sdk"

## 6. Record your demo video

Follow the shot list in [`demo/DEMO_SCRIPT.md`](demo/DEMO_SCRIPT.md). Upload
to YouTube (unlisted is fine) or Loom, then add the link:
- In the README (top, under the title)
- Wherever the hackathon submission form asks for it

## 7. Submit

Per the hackathon brief you need:
- [x] Public GitHub repo (done — step 3)
- [ ] Demo video link (step 6)

Submit both via the hackathon's submission channel — check
[#submissions or similar in the Discord](https://discord.com/invite/A28qnkvgCM)
for the exact form/process, since that wasn't specified in the brief text
you shared. Post your repo link in Discord too; the organisers often want
visibility there regardless of a formal form.

## 8. Your profile links (for the submission form / README author section)

- LinkedIn: https://linkedin.com/in/ashwik-bire-b2a000186
- Portfolio: https://ashwikbire.github.io/My-Portfolio/
- GitHub: https://github.com/AshwikBire

These are already included in the README's Author section.
