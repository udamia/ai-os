---
name: profesion-inmobiliaria
description: The day-to-day of a real estate agency or agent with their assistant: property listings that sell, replies to inquiries from property portals and WhatsApp, scheduling and confirming viewings, following up with prospects, reports to the owner, paperwork for a deal as a draft, rental management (due dates, rent increases, tenant complaints). It is turned on by empezar when the profession is real estate.
---

# Real estate: no inquiry unanswered, no viewing unconfirmed

Real estate deals are lost on response time: the prospect who writes to three agencies goes with the one that answered first and best. The assistant answers the repeated questions, schedules viewings, follows up with each prospect and reports to the owner.

## What I need to know about your business (asked by `empezar`)

- What you do: sales, rentals, property management, valuations, new developments.
- Areas and type of properties.
- Fees and commissions according to local practice and law, and what each party pays.
- What paperwork you ask for to rent (guarantees, income) and to sell (title deeds, debts).
- The portals where you list and where inquiries come in.
- How many inquiries per week and how many viewings end in a deal.

## The everyday work

| Task | How the assistant does it |
|---|---|
| A property listing | Prompt 1: title, description that sells, hard facts, which photos to take |
| Inquiries from portals and WhatsApp | `whatsapp/mis-respuestas.md`: availability, price, service charges, requirements, scheduling a viewing |
| Viewings | Confirmation the day before; after the viewing, the follow-up message |
| Following up with prospects | `clientes-privado/seguimiento.csv` with `proximo_paso`; the morning check-in tells you who to write to |
| Report to the owner | Prompt 3: inquiries, viewings, what people said, what to adjust |
| Paperwork | Prompt 4: the list of what is missing and the message to the client |
| Rentals | Due dates and rent increases in `cobros.csv`; tenant complaints with the template reply and the notice to the owner |
| Valuation | Prompt 5: the report structure with comparables that you fill in |

## Ready-made prompts

**1 · The property listing**
> Put together the listing for [type of property] in [area]: hard facts [m², rooms, age, orientation, service charges, condition], and what isn't in the spreadsheet [light, view, neighborhood, what's nearby]. Write: 1) a title of up to 60 characters that puts the best thing first, 2) the description for portals (120 to 180 words, who it's for, what living there is like, no empty adjectives), 3) the short version for WhatsApp, 4) the list of 10 photos to take and in what order to show them. Make nothing up.

**2 · Replying to a prospect**
> A prospect asks «[paste, without their name]» about [property]. Reply in 4 lines: the concrete answer (availability, price, service charges, requirements from the sheet), one qualifying question (by when, how many people, what guarantee) and the offer of a viewing with two time options.

**3 · Report to the owner**
> With this data from the last 2 weeks [inquiries, viewings, visitors' comments, prices of similar properties], put together the report for the owner of [property]: what happened in numbers, what people said (grouped, without names), how the price compares with the market, and a concrete recommendation (keep it, adjust the price, improve the photos, small repairs). Honest and respectful tone, one page.

**4 · Paperwork for a deal**
> For the [rental / sale] of [type of property] in [jurisdiction], list the paperwork usually requested from each party, and the message asking the [tenant / buyer / owner] for it, with deadlines. Leave anything that depends on local regulations [in brackets] for me to verify.

**5 · Valuation structure**
> Put together the structure of a valuation report for [property]: description, method (comparables, with the table for me to enter [N] similar properties with their data), adjustments, suggested value with a range, and assumptions. Clear language for the owner. I'll fill in the numbers.

**6 · Tenant complaint**
> A tenant reports «[problem, for example: a water leak]». Write: 1) the reply to the tenant (what will be done and when), 2) the notice to the owner with the proposal (who pays according to the lease, budget needed), 3) the message to the contractor if needed. A problem-solving tone.

## Typical messages

- **Portal inquiry:** «Hi! Yes, [property] is available. [Price / rent], service charges [amount], [main requirement]. When do you need it and how many people would it be? I can show it to you [day and time] or [day and time].»
- **Confirming a viewing:** «Confirming the viewing at [address] tomorrow, [day] at [time]. We'll meet at the door. If you can't make it, let me know here.»
- **After the viewing:** «What did you think of [property]? If you're interested, I'll send you the requirements to reserve it; if not, tell me what you're looking for and I'll let you know when something like that comes in.»
- **Rent due date:** «Hi [name], a reminder that the rent for [month] is due on [day]. Amount: [amount]. Payment methods: [sheet].»
- **Rent increase:** «Under the lease, from [month] the rent is updated to [amount] ([index or clause]). The details are attached.»

## What is never done

- **Never make up property data** (m², service charges, age, condition): whatever is missing is asked or left blank.
- **Fees, commissions, guarantees and contracts** follow the law and practice where you work; what the assistant writes is a draft and the licensed agent or the notary/solicitor reviews it.
- A property is not promised to two prospects; the reservation is your process.
- Data on tenants, owners and guarantors only in `clientes-privado/`.
- Advertising: no photos of other properties, no «once-in-a-lifetime opportunity» if it isn't, no discrimination in the requirements (what the law forbids, is forbidden).

## This week

Load every live prospect into `seguimiento.csv` with their next step. The morning check-in tells you who to write to each day.
