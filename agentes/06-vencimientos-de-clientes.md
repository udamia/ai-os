# Agent 06 · Client deadlines

For accountants, consultants and agencies with regular clients · **Type:** Alarm clock · **App and minimum plan:** paid Claude, with Drive and Gmail

## The profile

| | |
|---|---|
| What it looks at | The deadlines spreadsheet. |
| Never | changes the spreadsheet or sends. |
| Where it leaves the result | The list for the week and the reminders. |
| When it asks for your OK | Before sending, publishing, creating or changing anything |

## The instruction (change the [brackets])

```
Every Friday at 10, open the spreadsheet [Client deadlines] in Google Drive (columns: client, email, what is due, date). Make me the list, by date, of next week's deadlines. For each client prepare a reminder as a draft: a greeting with their name, what is due and when, what I need and [by when], and a thank you. Maximum 5 lines. If a date is not clear, tell me and skip that reminder. Do not change the spreadsheet and do not send anything.
```

## Where you schedule it

With a schedule. In Claude: a scheduled task from the chat (Scheduled > New task) or in Claude Code (Scheduled > New task). In ChatGPT: a new chat with the schedule written in the instruction. In Gemini: scheduled actions or Task. See `tareas-programadas/LEEME.md`.

**First, a test by hand:** paste the instruction in a chat and change the schedule to «now» (or «take the latest email»). If the result is useful for a week, only then schedule it.

You will get: on Friday, next week at a glance and the reminders ready. It does not replace your deadline calendar: it goes with it.
