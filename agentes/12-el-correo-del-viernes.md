# Agent 12 · The Friday email

For anyone who ends the week with a full inbox · **Type:** Alarm clock · **App and minimum plan:** paid Claude or ChatGPT, with Gmail

## The profile

| | |
|---|---|
| What it looks at | The week's emails. |
| Never | replies, archives or deletes. |
| Where it leaves the result | Three short lists. |
| When it asks for your OK | Before sending, publishing, creating or changing anything |

## The instruction (change the [brackets])

```
Every Friday at 4 pm, read the emails that arrived this week, skip newsletters and advertising and split the rest into three lists. TO DO: what I need to do, for whom and by when, starting with the most urgent. WAITING: where I am waiting for an answer, from whom and for how many days. TO ARCHIVE: the ones that don't ask for anything, one line each. Do not reply, do not archive and do not delete anything.
```

## Where you schedule it

With a schedule. In Claude: a scheduled task from the chat (Scheduled > New task) or in Claude Code (Scheduled > New task). In ChatGPT: a new chat with the schedule written in the instruction. In Gemini: scheduled actions or Task. See `tareas-programadas/LEEME.md`.

**First, a test by hand:** paste the instruction in a chat and change the schedule to «now» (or «take the latest email»). If the result is useful for a week, only then schedule it.

You will get: three short lists. With Claude you can add: «Put the labels To do, Waiting and To archive in Gmail.» Labels do not move any email. It is the first relay in `tareas-programadas/`.
