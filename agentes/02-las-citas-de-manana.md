# Agent 02 · Tomorrow's appointments

For offices, real estate agencies and trades with visits · **Type:** Alarm clock · **App and minimum plan:** paid Claude or ChatGPT, with Gmail and Calendar

## The profile

| | |
|---|---|
| What it looks at | Tomorrow's calendar and the emails with those people. |
| Never | sends or changes the calendar. |
| Where it leaves the result | The calendar and the confirmations. |
| When it asks for your OK | Before sending, publishing, creating or changing anything |

## The instruction (change the [brackets])

```
Monday to Friday at 5 pm, look at my appointments for the next working day (on Friday, Monday's). For each appointment with a client: 1) prepare a confirmation as a draft, short and friendly, with day, time and [address or video call link]; 2) find the latest emails with that person and tell me in 2 lines what I need to prepare. If the name or the email is missing, tell me. Do not send anything and do not change the calendar.
```

## Where you schedule it

With a schedule. In Claude: a scheduled task from the chat (Scheduled > New task) or in Claude Code (Scheduled > New task). In ChatGPT: a new chat with the schedule written in the instruction. In Gemini: scheduled actions or Task. See `tareas-programadas/LEEME.md`.

**First, a test by hand:** paste the instruction in a chat and change the schedule to «now» (or «take the latest email»). If the result is useful for a week, only then schedule it.

You will get: at 5 pm, tomorrow's calendar with what you need to prepare and the confirmations ready.
