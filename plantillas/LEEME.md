# Templates: so the business runs on autopilot

They are empty sheets, in the format your assistant knows how to read. You copy them, fill them in once and then it keeps them up to date with your OK.

| Template | What for | Where the live copy goes |
|---|---|---|
| `presupuesto.md` | A quote that is easy to understand and to accept | `trabajos/presupuestos/` |
| `seguimiento-clientes.csv` | Who is waiting for what, and when you need to write to them | `clientes-privado/seguimiento.csv` |
| `cobros-y-vencimientos.csv` | What you are owed, when it is due, what was paid | `clientes-privado/cobros.csv` |
| `tareas.md` | Your to-dos with dates | `clientes-privado/tareas.md` |
| `caja.csv` | Every real income and expense, to know what the day and the month left you (`profit-y-caja`) | `clientes-privado/caja.csv` |
| `reclamos.csv` | Every complaint or refund with its code, so none stays open without being seen (`reclamos-y-devoluciones`) | `clientes-privado/reclamos.csv` |
| `pendientes.md` | Requested invoices, credit notes and expenses without a receipt, to sort out once a week | `clientes-privado/pendientes.md` |
| `facturas-al-contador.csv` | What you send to your accountant every month | `clientes-privado/facturas-<mes>.csv` |
| `resenas.md` | Asking for a review and answering the ones that come in | used as it is |
| `contenido-semanal.md` | What you post each week, in one single place | `trabajos/contenido/` |
| `acta-de-reunion.md` | What was discussed and who does what | `trabajos/actas/` |
| `plan-de-la-semana.md` | Monday in 10 minutes | `trabajos/semana-<fecha>.md` |

**The ones with client data** (follow-up, payments, invoices, tasks if they name clients) live in `clientes-privado/`, which is not uploaded to GitHub. The others can go in `trabajos/`.

**How the assistant fills them in:** «Add [client] to follow-up: I sent them the quote today, I'll write to them on Thursday». «Mark [client]'s payment as paid». «Make the plan for the week». It edits the file and shows you the line that changed.

**The CSV files** open with Excel, Google Sheets or Numbers. Always save them as CSV (comma separated), with the first row exactly as it is.

**Words the programs read:** the column names in the first row and a few status words stay in Spanish because the programs look for them. In `cobros.csv`, estado is `pendiente` (pending), `pagado` (paid) or `cancelado` (cancelled). In `seguimiento.csv`, estado is `abierto` (open) or `cerrado` (closed). In `tareas.md`, the due date is written «· vence YYYY-MM-DD» (vence = due).
