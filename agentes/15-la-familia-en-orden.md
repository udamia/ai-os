# Agent 15 · The family in order

**Type:** Alarm clock · **App and minimum plan:** paid Claude or Gemini, with Gmail and Calendar

## The profile

| | |
|---|---|
| What it looks at | Only the emails from the senders you choose. |
| Never | replies or reads other emails. |
| Where it leaves the result | A summary and, after your yes, the events in the calendar. |
| When it asks for your OK | Before sending, publishing, creating or changing anything |

## The instruction (change the [brackets])

```
Every Sunday at 6 pm, read this week's emails that came only from these senders: [the school], [the building management], [the club]. Do not open other emails. Write me a summary of the week ahead: what is happening, what we need to do or sign and the due dates, by date. If something is only in an attachment, tell me. Then suggest the events for the calendar and wait for my yes before creating them. Do not reply to anyone.
```

## Where you schedule it

With a schedule. In Claude: a scheduled task from the chat (Scheduled > New task) or in Claude Code (Scheduled > New task). In ChatGPT: a new chat with the schedule written in the instruction. In Gemini: scheduled actions or Task. See `tareas-programadas/LEEME.md`.

**First, a test by hand:** paste the instruction in a chat and change the schedule to «now» (or «take the latest email»). If the result is useful for a week, only then schedule it.
