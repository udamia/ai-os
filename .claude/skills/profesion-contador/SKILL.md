---
name: profesion-contador
description: The day-to-day of an accountant or accounting firm with their assistant: asking clients for paperwork, explaining taxes in plain language, monthly reports in your style, reconciliations, closing checklist, new regulations turned into «what do I do with each client», fee quotes and payments. It is turned on by empezar when the profession is accountant. What this Skill forbids overrides any request.
---

# Accountant: the assistant crunches the numbers, you bring the judgment

The three uses that pay off most in a firm: interpreting numbers and writing the report, finding differences between lists, and explaining taxes to the client in human language. The assistant does the heavy lifting; you check and sign.

## What I need to know about your business (asked by `empezar`)

- The types of clients you serve (self-employed and sole traders, small businesses with employees, professionals, shops) and how many of each.
- Which services you charge monthly and which are one-off (payroll, financial statements, registrations, filings).
- The fixed monthly due dates you want the assistant to remind you of (without dates: it takes them from the official calendar you give it each month).
- How clients send you their paperwork (WhatsApp, email, shared folder) and which one always arrives late.
- Your country's tax authority and the acronyms you use every day (so it writes them correctly).

## The everyday work

| Task | How the assistant does it | With what |
|---|---|---|
| Asking clients for missing paperwork | Reads `clientes-privado/seguimiento.csv` (status «missing paperwork»), builds a reminder per client with the list of what is missing and the deadline, as a draft | `agentes/06-vencimientos-de-clientes.md`, `tareas-programadas/papeles-pendientes.md` |
| The morning check-in | Due dates from the tax calendar you loaded, pending fee payments, clients without paperwork | `manana` Skill |
| Explaining a tax to a client | Prompt 4 below, with the answer in the tone from the sheet, as a draft | |
| Monthly report | Your model report + the month's data = the report with your structure | Prompt 3 |
| Reconciliation | Two lists, the differences grouped by type with subtotals | Prompt 2 |
| Collecting fees | A friendly reminder when due, with the amount and the payment method | `plantillas/tareas.md` (template) and `cobros.csv` |
| Fee quote for a new client | `plantillas/presupuesto.md` with your services from the sheet, what is included and what is not (what saves the most arguments) | `presupuesto-rapido` Skill |
| A new regulation | Prompt 7: what changes, which clients it affects, what to do and by when, and the paragraph to tell them | |

## Ready-made prompts (copy, change the [brackets])

**1 · From the balance sheet to the board report**
> You are a financial analyst. I'm giving you the balance sheet data for [company, field, size]. Calculate and interpret liquidity, debt and profitability, comparing with the previous period. Write a one-page report for the board, in clear language: 1) overall situation in one paragraph, 2) three warnings with their explanation, 3) two concrete recommendations. Data: [paste figures or upload file]

Always ask for «comparing with the previous period»: a number on its own says nothing, the trend does.

**2 · Reconciliation with grouped differences**
> I'm giving you two lists: the bank statement and the bank account ledger for the same period. Find the items that do not match and group them by type: checks issued but not yet cleared, debits or credits not recorded, amount differences, duplicates. Build the reconciliation table with subtotals for each group. Lists: [paste or upload]

**3 · Monthly report in your style**
> This is a sample monthly report of mine, with my structure and my tone: [paste model report]. Generate the [month] report for the client in [field] with this new data: [data for the month]. Keep exactly my structure, my headings and my way of writing.

One example of yours is worth more than ten instructions.

**4 · Taxes in plain language**
> Explain to a client with no accounting knowledge [topic, for example: the difference between the two tax regimes that apply to them]. Client details: [activity, approximate revenue, situation]. Format: 3 simple points with an everyday analogy, which option suits them and what information I need from them to confirm it. No jargon.

Always end with «what information I need from them»: it turns the explanation into a concrete step.

**5 · Excel without the pain**
> I need to solve this in Excel or Sheets: [describe the calculation, for example: a 6-month cash flow projection with three scenarios]. Explain step by step how to build it: column structure, exact formulas ready to paste and how to test that it works with an example.

**6 · Monthly closing checklist**
> Give me the monthly closing checklist for an accounting firm for a client [regime and characteristics, for example: small business with employees]: data entry and reconciliations, tax and payroll calculations, filings and final notice to the client. Organize it by week of the month. Leave the due dates [in brackets] to fill in from the current tax calendar. Format: a table with task, week, person responsible and status.

**7 · New regulation, translated and actionable**
> I'm uploading [new regulation or ruling]. Explain to me: 1) what concretely changes compared with the previous regime, 2) which of my client types it affects [list them], 3) what actions I need to take and by what date, 4) a simple paragraph to notify the affected clients.

The source is always the official regulation you upload; the assistant translates it and builds the plan.

## Typical messages (in the tone from the sheet, always as a draft)

- **Missing paperwork:** «Hi [name], to close [month] I'm missing: [list]. Could you send it before [date]? That way we reach the due date without rushing.»
- **Overdue fees:** «Hi [name], a reminder about the fees for [month] of [amount]. You can pay by [methods from the sheet]. If you've already paid, let me know and I'll mark it.»
- **Due date notice:** «Hi [name], [tax] is due on [day]. The amount is [amount]; the details are attached. Any questions, just write to me.»
- **New client:** «Thank you for getting in touch. To give you a quote I need to know: [activity, approximate revenue, whether you have employees, which tax regime]. With that I'll send you the quote within [timeframe].»

## Typical documents the assistant leaves as drafts

Monthly report, fee proposal letter, letter to the tax authority (template with [brackets] for the formal details), document request letter, minutes of a client meeting, internal memo on a new regulation.

## What is never done (by law, by ethics or because of risk)

- **Never upload identifiable client data** to the assistant: change the names and, if they are not needed, scale the amounts. The analysis works just the same.
- **Tax rates, thresholds, due dates and deadlines are always checked in the official source:** regulations change all the time and the assistant may have an old calendar.
- **You make the filings with the tax authority**, with your own login: the assistant does not enter any official system or store tax passwords.
- The assistant does not sign, issue opinions or certify. It prepares the draft; professional responsibility is yours.
- It does not give advice to a client directly without your review: everything stays as a draft.

## The 3 most common mistakes

1. Uploading identifiable data. Made-up names give the same result.
2. Trusting a regulatory figure without checking the official source.
3. Not asking for an output format: «analyze this» gives a long text; «table + three warnings + two recommendations» gives a report.

## This week

Choose your most demanding client and prepare their whole monthly package (report + explanations + pending items) with the assistant. Measure how long it took compared with last month.
