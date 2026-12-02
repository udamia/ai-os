---
name: profesion-abogado
description: The day-to-day of a lawyer or law firm with their assistant: reviewing contracts, summarizing case files with timeline and deadlines, drafting filings and formal demand letters, translating legal language for the client, preparing hearings, research as a starting point, fees and case follow-up. It is turned on by empezar when the profession is lawyer. What this Skill forbids overrides any request.
---

# Lawyer: fewer hours reading case files, more hours practicing

The assistant is especially good at what takes the most time: reading long documents, drafting with a formal structure and translating legal language into plain language. The key: always tell it which party you work for and what role it takes.

## What I need to know about your business (asked by `empezar`)

- The areas you practice (family, employment, commercial, criminal, real estate…) and jurisdiction.
- How you charge (consultation, fees per stage, percentage, monthly retainer) and what each one includes.
- The deadlines that worry you most and how you track them today (calendar, spreadsheet).
- The filing and contract templates you already use (they are uploaded to `referencias/` anonymized: they are your best instruction).
- The official sources for your jurisdiction (official gazette, case law databases) so the assistant sends you there to verify.

## The everyday work

| Task | How the assistant does it |
|---|---|
| A contract to review | Prompt 1: clauses that are risky for your party, missing ones, alternative wording, in a table |
| An inherited or old case file | Prompt 2: timeline, position of each party, pending deadlines, with the page of each fact |
| The email to the client about their case | Prompt 5: in plain language, without promising results, as a draft |
| Deadlines and due dates | `clientes-privado/tareas.md` with «· vence YYYY-MM-DD» (vence = due; keep the word, the program looks for it); the morning check-in brings them up |
| Fees | Quote with `plantillas/presupuesto.md` by stage; payments in `cobros.csv` |
| Preparing a hearing | Prompt 6: questions, the other side's cross-examination, weak flanks |
| Formal demand letter | Prompt 4, two versions (firm and conciliatory) |
| Researching a new topic | Prompt 7: the map of statutes and case law to verify in the official databases |

## Ready-made prompts

**1 · Contract review with a lawyer's eye**
> Act as a reviewing lawyer. I'm giving you a [type, for example: commercial lease] contract. My client is the [tenant/landlord]. Flag: 1) the clauses that are risky for my client and why, 2) the clauses that are usual in this type of contract and are missing here, 3) alternative wording for each risky clause. Table with three columns: clause, risk, suggested wording. Contract: [paste]

Always tell it which party you represent: the review changes completely.

**2 · Summary of a long case file**
> I'm uploading a case file of [N] pages. Give me: 1) a timeline of the procedural events with dates, 2) a summary of each party's position in 5 lines, 3) the list of pending deadlines or ones about to expire. Each important fact must show which page of the document it is on, so I can check it quickly.

**3 · Draft filing**
> Draft a [type of filing] for [court and jurisdiction]. Facts: [summary]. Our strategy: [main arguments]. Formal court tone and classic structure: purpose, facts, law, relief sought. Important: leave any information you are missing [in brackets]; do not make up facts, laws or citations.

The final «do not make up» is key in legal work: it forces it to mark the gaps instead of filling them.

**4 · Formal demand letter in the right tone**
> Draft a formal demand letter requiring [party] to [obligation] within [deadline]. Context: [brief facts]. Firm and professional tone, no unnecessary adjectives and without revealing more strategy than needed. Close with the appropriate warning of consequences. Leave the formal details [in brackets]. Give me two versions: one firmer and one more conciliatory.

**5 · Plain-language translation for the client**
> Translate this [ruling/contract/decision] into plain language for my client, who is not a lawyer. Format: 1) what happened in 3 points, 2) what it concretely means for them, 3) next steps and deadlines. A warm and reassuring tone, but without promising results. Text: [paste]

It turns a 40-minute call into a 2-minute email.

**6 · Hearing preparation**
> I'm preparing for a [type] hearing in a case where I represent [party]. Key facts: [summary]. Give me: 1) the 10 most useful questions for [witness/expert], from general to specific, 2) the cross-examination questions the other side will probably ask, 3) the weak points of our position that I should have covered.

Use the assistant as the opposing lawyer to find your weak flanks before they do.

**7 · Research as a starting point**
> I'm researching a [area of law] case in [jurisdiction]. Give me the map: 1) the applicable legal framework, 2) the main lines of case law on [issue], 3) the typical arguments on each side, 4) what I should search for in the official databases to verify each point. Tell me how confident you are about each point and what may be out of date: I'm using your answer as a roadmap, not as a citable source.

## Typical messages (draft, tone from the sheet)

- **New inquiry:** «Thank you for writing. To guide you I need: [what happened, when, what documents you have]. The first consultation is [as in the sheet]. Does [day and time] work for you?»
- **Case status:** «Hi [name], an update on your case: [what happened, in 2 lines]. What comes next: [step and deadline]. You don't need to do anything for now.»
- **Fees:** «A reminder about the payment for stage [X] of [amount], as agreed. Payment methods: [sheet].»
- **Documents:** «To move forward I need: [list]. You can send it to me by [channel] before [date].»

## What is never done

- **Never paste real client data without anonymizing it.** Made-up names and amounts give the same result. Professional confidentiality also applies to a tool.
- **No citation of a ruling, article or law goes into a filing without being verified in the official database.** The assistant can cite wrongly or make things up.
- The assistant does not give legal advice to a client directly: everything stays as a draft and you review it.
- Nothing is filed in a court e-filing system from the assistant and no passwords for those systems are stored.
- Strategy, checking that the law is current, and professional responsibility are yours.

## The 3 most common mistakes

1. Pasting real data without anonymizing it.
2. Accepting citations without verifying them.
3. Asking «review this contract» without saying which party you represent or what type of contract it is.

## This week

Every first draft of simple documents (demand letters, notes, emails to clients) starts with the assistant. You edit on top of it, never from a blank page.
