# Templates: so the business runs on autopilot

They are empty sheets, in the format your assistant knows how to read. You copy them, fill them in once and then it keeps them up to date with your OK.

| Template | What for | Where the live copy goes |
|---|---|---|
| `quote.md` | A quote that is easy to understand and to accept | `work/quotes/` |
| `client-follow-up.csv` | Who is waiting for what, and when you need to write to them | `private-clients/follow-up.csv` |
| `payments-and-due-dates.csv` | What you are owed, when it is due, what was paid | `private-clients/payments.csv` |
| `tasks.md` | Your to-dos with dates | `private-clients/tasks.md` |
| `cash.csv` | Every real income and expense, to know what the day and the month left you (`profit-and-cash`) | `private-clients/cash.csv` |
| `complaints.csv` | Every complaint or refund with its code, so none stays open without being seen (`complaints-and-refunds`) | `private-clients/complaints.csv` |
| `pending.md` | Requested invoices, credit notes and expenses without a receipt, to sort out once a week | `private-clients/pending.md` |
| `invoices-for-the-accountant.csv` | What you send to your accountant every month | `private-clients/invoices-<mes>.csv` |
| `reviews.md` | Asking for a review and answering the ones that come in | used as it is |
| `weekly-content.md` | What you post each week, in one single place | `work/content/` |
| `meeting-minutes.md` | What was discussed and who does what | `work/minutes/` |
| `weekly-plan.md` | Monday in 10 minutes | `work/week-<fecha>.md` |

**The ones with client data** (follow-up, payments, invoices, tasks if they name clients) live in `private-clients/`, which is not uploaded to GitHub. The others can go in `work/`.

**How the assistant fills them in:** «Add [client] to follow-up: I sent them the quote today, I'll write to them on Thursday». «Mark [client]'s payment as paid». «Make the plan for the week». It edits the file and shows you the line that changed.

**The CSV files** open with Excel, Google Sheets or Numbers. Always save them as CSV (comma separated), with the first row exactly as it is.

**Words the programs read:** the column names in the first row and a few status words stay as they are because the programs look for them. In `payments.csv`, estado is `pendiente` (pending), `pagado` (paid) or `cancelado` (cancelled). In `follow-up.csv`, estado is `abierto` (open) or `cerrado` (closed). In `tasks.md`, the due date is written «· vence YYYY-MM-DD» (vence = due).
