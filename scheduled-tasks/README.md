# Scheduled tasks: templates

The formula for a good task: **when + what you want + for whom + in what format + where it leaves it for you.**

## Where each one is scheduled

| App | How | Does it keep running with the computer off? |
|---|---|---|
| Claude (app, any paid plan) | In a chat: «Monday to Friday at 7:30, do this: …» and **Schedule**. Or **Scheduled > New task > Set up manually** | Yes, it runs in the cloud (unless you choose a folder on your computer) |
| Claude Code, in the cloud (scheduled tasks, formerly «routines») | `/schedule` in the terminal or claude.ai/code/routines > New task. It works on a copy of your GitHub repository: it doesn't see `private-clients/` | Yes |
| Claude Code, on your computer | Code tab > **Scheduled > New task > Set up manually** > Advanced settings > **Only on this computer** | No: the app must be open and the computer awake |
| ChatGPT | A new chat with the schedule written in the instruction. They appear under **Scheduled** | Yes |
| ChatGPT, when an email arrives (from Plus) | **Work**, with Gmail connected: check the trigger, condition and request | Yes |
| Gemini | A request with day and time (scheduled actions) or **Task** under the text box | Yes, unless Task uses the Chrome on your computer |
| Grok | grok.com/automations | Yes |

## The templates

| Task | When | Where it works best |
|---|---|---|
| [The morning alert](morning-alert.md) | Monday to Friday at 7:30 | Claude Code, desktop task on your folder (it sees `private-clients/`); the `morning` Skill |
| [Good morning](good-morning.md) | Monday to Friday at 7:30 | Claude (scheduled task from the chat, in the cloud) or ChatGPT/Gemini with your apps connected |
| [Pending paperwork](pending-paperwork.md) | Every Monday at 8 | Claude with the Google connector (Drive and Gmail) |
| [The Monday summary](monday-summary.md) | Every Monday at 8 | Claude Code, desktop task on your folder (the computer awake) |
| [The morning emails](morning-emails.md) | Working days at 8 | Claude, scheduled task with the Gmail connector |
| [The month-end close](month-end-close.md) | The 1st of every month | Claude Code, desktop task on your folder |
| [Relay 1 · The Friday email](friday-handoff-1-email.md) | Friday at 4 pm | Paid Claude or ChatGPT, with Gmail |
| [Relay 2 · Monday ready](friday-handoff-2-monday-ready.md) | Friday at 5 pm (one hour after relay 1) | Claude Code, desktop task on your folder |

**Relay:** the two Friday tasks work one after the other. The first one leaves a file and the second one reads it. During the first weeks, read both results.
