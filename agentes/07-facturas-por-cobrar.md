# Agent 07 · Unpaid invoices

For trades, consultants and small companies · **Type:** Alarm clock · **App and minimum plan:** paid Claude, with Drive and Gmail

## The profile

| | |
|---|---|
| What it looks at | The spreadsheet of issued invoices. |
| Never | sends or touches the bank or e-invoicing. |
| Where it leaves the result | The overdue ones, the total and the reminders. |
| When it asks for your OK | Before sending, publishing, creating or changing anything |

## The instruction (change the [brackets])

```
Every Thursday at 9, open the spreadsheet [Issued invoices] in Google Drive (columns: client, email, number, amount, due date, status). Find the invoices marked «unpaid» that have been overdue for at least [7] days. For each one prepare a payment reminder as a draft: a greeting with their name, number, amount and due date, a kind sentence and my contact for questions. Maximum 5 lines, never in a harsh tone. Do not write bank details: I add them myself. Do not change the spreadsheet and do not send anything. At the end, tell me the total.
```

## Where you schedule it

With a schedule. In Claude: a scheduled task from the chat (Scheduled > New task) or in Claude Code (Scheduled > New task). In ChatGPT: a new chat with the schedule written in the instruction. In Gemini: scheduled actions or Task. See `tareas-programadas/LEEME.md`.

**First, a test by hand:** paste the instruction in a chat and change the schedule to «now» (or «take the latest email»). If the result is useful for a week, only then schedule it.

You will get: the overdue invoices, the total to collect and a friendly reminder for each one. A client with several? Add: «Prepare a single reminder with the list of all of them.»
