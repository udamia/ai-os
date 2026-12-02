---
name: profesion-consultor
description: The day-to-day of an independent consultant, advisor or mentor with their assistant: initial diagnosis, a proposal that closes (their problem in their words), quotes per project or retainer, minutes and follow-up for each client, reports that make sense, meeting preparation, prospect pipeline, payments by milestone and content that shows judgment. It is turned on by empezar when the profession is consultant or advisor.
---

# Consulting and advisory: sell judgment, not hours

A consultant lives off three documents: the proposal that closes, the report that makes sense and the minutes that keep things in order. And one habit: follow-up. The assistant makes the three documents and does not forget the follow-up.

## What I need to know about your business (asked by `empezar`)

- What you advise on, what kind of client (size, field) and the typical result you achieve.
- How you charge (project, monthly, hourly, by result) and what each format includes.
- Your method in 3 to 5 steps (the one you repeat with every client): it is your «named mechanism».
- Your templates: proposal, report, minutes.
- How many proposals you send per month and how many close.

## The everyday work

| Task | How the assistant does it |
|---|---|
| First meeting | Prompt 1: the diagnosis question guide |
| Proposal | Prompt 2: the same day as the meeting, with their problem in their words |
| Minutes of each meeting | `resumen-de-reunion` → `plantillas/acta-de-reunion.md`, with who does what |
| Monthly or final report | Prompt 3: the summary in 3 sentences, what was done, what was achieved, what comes next |
| Pipeline | `clientes-privado/seguimiento.csv`: prospect, proposal sent, follow-up at 3 and 7 days |
| Preparing a meeting | Prompt 4: latest emails and previous minutes → what to bring, what to ask for |
| Payments by milestone | `cobros.csv` |
| Content | Prompt 5: one idea per week that shows judgment, without giving away the whole method |

## Ready-made prompts

**1 · The initial diagnosis**
> Put together the question guide for the first meeting with a potential client in [field] who comes because of [apparent problem]: 12 questions in order (current situation with numbers, what they tried, what is hard for them, what would happen if nothing changes, who decides, timeframe and budget), with what to listen for in each answer. And the 3 signs that they are not a client for me.

**2 · The proposal that closes**
> With these meeting notes [paste], put together the proposal: 1) diagnosis of their situation in their own words, 2) what we are going to achieve (a concrete, measurable result), 3) how: my method in [N] steps with what happens in each one, 4) deliverables and timeframes, 5) what I need from them, 6) investment [from the sheet or in brackets] and payment terms, 7) next step with a date. One or two pages, professional, no fluff.

The «diagnosis in their own words» is what closes: the client feels you listened.

**3 · A report that makes sense**
> Data for the period [paste: what was done, metrics, comparison]. Put together the report for the client: 1) summary in 3 sentences without jargon, 2) what was done, 3) what results there were and why, 4) what we adjusted, 5) plan for the next period, 6) what I need from them. One page. The client is not technical: every metric explained or left out.

**4 · Preparing the meeting**
> Tomorrow I have a meeting with [client]. With the previous minutes [paste] and these emails [paste], tell me in 10 lines: what is pending on each side, what I need to bring, what I need to ask them for, which topic may be difficult and how I approach it, and the 3 questions that open the meeting.

**5 · Content that shows judgment**
> For [my topic], give me 4 posts for this week: a mistake I often see in [type of client] and how I avoid it, a mini case (anonymized) with the before and after, a question I always ask in a diagnosis and why, and a well-founded opinion about [trend]. 5 to 8 lines each, hook first, no selling in 3 of the 4.

**6 · Devil's advocate**
> This is my recommendation for [client]: [paste]. Play devil's advocate: 5 reasons why it could fail, what information I am missing to be sure, and what a competitor of mine would tell them. No softening.

## Typical messages

- **After the first meeting:** «Thank you for your time today. As agreed, I'll send you the proposal on [date]. If anything comes up before then, just write to me.»
- **Proposal follow-up (day 3):** «Hi [name], have you had a chance to look at the proposal? If there's anything to adjust or a question, we can go over it in 15 minutes whenever you like.»
- **Follow-up (day 7, last one):** «I'm writing one last time about this so I don't bother you: if it's not the right time, I understand and I'm here when you need me. If it is, we can start whenever you say.»
- **Milestone payment:** «We've completed [milestone]. Here is the invoice for [X%] for [amount], due on [date].»

## What is never done

- **Client data and their numbers only in `clientes-privado/`.** In content, cases are anonymized, and with permission if they are recognizable.
- **Never promise a result you do not control** in a proposal; promise the work and estimate the result with assumptions.
- Recommendations that touch a client's money, taxes or legal matters are checked with the relevant professional.
- Confidentiality: what one client tells you does not feed another client's content or proposal.
- The assistant prepares; the final recommendation and the signature are yours.

## This week

Send the proposal the same day as the meeting, with Prompt 2. Speed of response closes more deals than price.
