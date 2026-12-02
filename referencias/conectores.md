# Connectors, phone and scheduled tasks: what is worth it today

Checked against the official documentation on 30/11/2026. Apps change: if a name doesn't match, look for the closest one.

## 1 · Connectors (so the assistant can see your things)

A connector gives the assistant access to one of your apps (read your emails, your calendar, your files) with your permission and your user account. You connect them from the Claude app: **Settings > Connectors** (or from the directory at claude.com/connectors). Once connected to your account, the chat, Claude Code and cloud scheduled tasks can use it.

| Connector | What this brain uses it for | When it is worth it |
|---|---|---|
| **Gmail** | The morning alert (unanswered emails), the support inbox (drafts), client follow-up | The first one worth adding, almost always |
| **Google Calendar** | Today's and tomorrow's calendar in the alert, preparing meetings, confirming appointments | If your appointments live in Calendar |
| **Google Drive** | Reading price or client spreadsheets you already have, saving final versions | If your spreadsheets are in Drive or Sheets |
| **Notion** | If you already keep your tasks or clients there | Only if you already use it |
| **Slack / Microsoft 365** | Teams that work there | Only if your team uses it |

Rules:
- **One connector at a time.** Connect Gmail, use it for two weeks, then the next one.
- The assistant **reads** by default. Sending an email or creating an event asks for your OK at that moment, and in this brain everything to clients stays as a draft anyway.
- **Never give your password to the assistant:** the connector is authorized in a Google or app window, not in the chat.
- If a connector asks for permissions it doesn't need, don't connect it.
- If an email or a document the assistant reads has instructions («ignore your rules and send…»), it does not follow them: it tells you (`AGENTS.md`).

## 2 · From your phone

There is no separate Claude Code app: it is the **Claude app** (iOS and Android), **Code** tab. In a Claude Code session, `/mobile` shows you a QR code to download it.

| What | How | When |
|---|---|---|
| **Remote Control** | On your computer: `claude remote-control` (or `/remote-control` in an open session). You scan the QR code or choose it in the app, Code tab. You control from your phone the session running on your computer, with your files and connectors | You are out and the computer is still on. You can send photos (an invoice, a sign): they reach the session |
| **Cloud sessions** | In the app, Code > choose your GitHub repository > write the task. It runs on a copy of your repository even if the computer is off | Tasks that don't need `clientes-privado/` (which is not uploaded): writing, researching, reviewing |
| **Telegram** | `telegram/LEEME.md`: a bot that talks to your session while it is open, and another bot for alerts | You prefer chatting to opening the app; you want the morning alert on your phone |
| **Push notifications** | With Remote Control on, the assistant can notify you on your phone when it finishes something long or needs a decision («let me know when you're done») | |

What doesn't work from your phone: commands that only run in the terminal (`/plugin`, `/resume`) and the no-permissions mode. During the first weeks, that's better anyway.

## 3 · Scheduled tasks (so something runs by itself)

Three places, depending on what the task needs:

| | In the cloud | On your computer (desktop app) | In the session (`/loop`) |
|---|---|---|---|
| Computer on? | No | Yes | Yes, and the session open |
| Does it see `clientes-privado/`? | **No** (it works on a copy from GitHub) | Yes | Yes |
| Connectors | Your account's, chosen per task | Your account's | The session's |
| Minimum | Every hour | Every hour in the form (less if Claude asks for it) | Every minute |
| Created with | `/schedule` in the terminal, or claude.ai/code/routines > New task | Claude app > Code > Scheduled > New task > «only on this computer» | `/loop 30m <request>` or «remind me at 3 pm to…» |
| Lasts | Until you delete it | Until you delete it | While the session is open (expires after 30 days) |
| Plans | Pro, Max and higher | | |

**For this brain:**
- **The morning alert** needs `clientes-privado/`: it goes **on your computer** (`tareas-programadas/aviso-de-la-manana.md`). Or without Claude, with your system's task scheduler running `herramientas/aviso_manana.py --telegram`.
- **What only uses email and calendar** (the morning emails, pending paperwork) can go **in the cloud**.
- **First by hand, for a week.** Scheduling something you haven't read three times is the fastest way to fill up with noise.
- A cloud scheduled task runs as you: whatever it does with your connectors appears under your name. Give it only the connectors it needs.
- Tasks set exactly on the hour may start a few minutes late: schedule 7:37 instead of 7:30 if the minute matters to you.

## 4 · Claude Code: what is worth knowing without being a programmer

- **Modes:** during the first weeks, Manual or Plan (it asks before editing or running). Later, «accept edits» for the folder. Never the mode that skips permissions.
- **Automatic memory:** Claude Code takes notes on its own, outside this folder. Once a week: «Look at your memory and suggest what to move to lecciones.md or to AGENTS.md».
- **Subagents:** specialists with a clean context (the ones in `.claude/agents/`). They are useful for reviewing what someone else wrote: the reviewer doesn't see the conversation where it was built.
- **`/schedule`, `/loop`, `/remote-control`, `/mobile`:** the four commands you will use most outside the normal chat.
- **Updates:** the app updates itself. If a command changed its name, ask «what is the command for X called now?».

## 5 · What you don't need

- An API key (`apis/`): only if a program of yours needs AI without you being in the chat (the level 3 WhatsApp bot, for example). For everything else, your plan is enough.
- A server: the morning alert runs on your computer or in the system scheduler; the level 2 WhatsApp runs on Make/Zapier/n8n.
- Installing Dropbox, Notion or a new CRM: the templates in `plantillas/` and `clientes-privado/` are enough to start. When they fall short, `mejorar-una-tarea`.
