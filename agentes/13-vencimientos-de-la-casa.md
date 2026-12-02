# Agent 13 · Household due dates

**Type:** Alarm clock · **App and minimum plan:** paid Claude, with Drive and Calendar

## The profile

| | |
|---|---|
| What it looks at | The due dates spreadsheet and your calendar. |
| Never | pays or logs into websites, including the bank. |
| Where it leaves the result | The list and, after your yes, the reminders. |
| When it asks for your OK | Before sending, publishing, creating or changing anything |

## The instruction (change the [brackets])

```
Every Monday at 9, open the spreadsheet [Household due dates] in Google Drive (columns: what, due date, notes). Make me the list, by date, of the due dates in the next 30 days and what I need to do for each one. For the ones that have no reminder in my calendar, suggest one [7] days before and wait for my yes before creating it. Do not pay anything and do not log into any website.
```

## Where you schedule it

With a schedule. In Claude: a scheduled task from the chat (Scheduled > New task) or in Claude Code (Scheduled > New task). In ChatGPT: a new chat with the schedule written in the instruction. In Gemini: scheduled actions or Task. See `tareas-programadas/LEEME.md`.

**First, a test by hand:** paste the instruction in a chat and change the schedule to «now» (or «take the latest email»). If the result is useful for a week, only then schedule it.

In the spreadsheet, no ID numbers, codes or passwords.
