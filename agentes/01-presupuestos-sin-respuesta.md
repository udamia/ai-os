# Agent 01 · Unanswered quotes

For trades, agencies and consultants · **Type:** Alarm clock · **App and minimum plan:** paid Claude or ChatGPT, with Gmail

## The profile

| | |
|---|---|
| What it looks at | Your sent emails and the replies. |
| Never | sends or changes prices. |
| Where it leaves the result | The list and the drafts. |
| When it asks for your OK | Before sending, publishing, creating or changing anything |

## The instruction (change the [brackets])

```
Every Monday at 9, search my sent emails for messages with the word [quote] in the subject, sent between 7 and 14 days ago. Keep only the ones the client did not answer. For each one, prepare a follow-up draft: a greeting with their name, a reference to the quote and a simple question to see if they need anything clarified. Maximum 5 lines, friendly, no pressure. Do not change prices or conditions and do not send anything. At the end, the list of clients and dates.
```

## Where you schedule it

With a schedule. In Claude: a scheduled task from the chat (Scheduled > New task) or in Claude Code (Scheduled > New task). In ChatGPT: a new chat with the schedule written in the instruction. In Gemini: scheduled actions or Task. See `tareas-programadas/LEEME.md`.

**First, a test by hand:** paste the instruction in a chat and change the schedule to «now» (or «take the latest email»). If the result is useful for a week, only then schedule it.

You will get: on Monday, the pending quotes with a draft for each one.
