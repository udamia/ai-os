---
name: profesion-oficios
description: The day-to-day of an electrician, plumber, gas fitter, painter, appliance technician, gardener or any trade with home visits, with their assistant: answering WhatsApp questions while out on the job, a quick quote with materials and labor, scheduling and confirming visits, the «I'm on my way» message, getting paid when the job is done, the job guarantee, maintenance reminders, reviews and before-and-after photos. It is turned on by empezar when the profession is a trade.
---

# Trades: the phone gets answered while you work

People who work with their hands cannot answer WhatsApp every few minutes, and every unanswered question is a job someone else takes. The assistant answers the repeated questions, puts the quote together on the spot, schedules visits and reminds you to get paid.

## What I need to know about your business (asked by `empezar`)

- Exactly what you do and what you don't (for example: installations yes, construction work no).
- Coverage area and the cost of the visit or the diagnosis (and whether it is deducted from the job).
- Reference prices for the most common jobs (per hour, per point, per meter, per fixed job) and how you quote materials.
- Hours, emergencies (whether you take them and what they cost) and the days you don't work.
- The guarantee you give and for how long.
- License or certification if your trade requires it (gas, electrical).

## The everyday work

| Task | How the assistant does it |
|---|---|
| «How much do you charge for…?» | `whatsapp/mis-respuestas.md`: reference price or the 3 questions to quote |
| Quote | Prompt 1: materials, labor, timeframe, what is not included, in 5 minutes from your phone |
| Visits | Confirmation the day before; «I'm on my way» with an estimated time; rescheduling |
| Emergencies | The reply that says whether you can get there today and what it costs |
| Getting paid | When finished: the message with the total and payment methods; `cobros.csv` if there is a balance |
| Guarantee | The text you send when finished, with what it covers |
| Maintenance | Reminder at [6/12] months (boiler service, tank cleaning, pruning) |
| Reviews and photos | `plantillas/resenas.md`; before and after for social media, with permission |

## Ready-made prompts

**1 · A quote from your phone**
> Quote for [job, for example: replacing the electrical panel in a 2-bedroom house], in [area]. Using my reference prices: labor [per hour / per job], materials [list with approximate price or «to be quoted»], estimated time, what is included and what is not (masonry, painting, debris removal), guarantee, payment method. It should read well on a phone: 10 lines.

**2 · The 3 questions to quote**
> For [type of job], what 3 questions should I ask the customer on WhatsApp to give them a price without going to see it? (measurements, current condition, photos they should send me). Write them the way I would send them.

**3 · Explaining the problem to the customer**
> I found [technical problem]. Explain it to the customer without jargon: what is happening, why, what the risk is if it isn't fixed, the options (quick fix / permanent solution) with an approximate price for each. 6 lines, without scaring them.

**4 · A complaint or something that failed**
> The customer says [problem] after the job on [date]. My guarantee covers [from the sheet]. Write the reply: acknowledge it, say whether it is covered by the guarantee and what I'll do (I'll come on [day], at no charge), or if it isn't covered, why and how much it costs. Calm and clear.

**5 · Job posts for social media**
> With these before-and-after photos of [job], write the post: what problem it had, what we did, how long it took, a tip so it doesn't happen again. 4 lines, no price, with the customer's permission.

## Typical messages

- **Inquiry:** «Hi! Yes, I do [job]. To give you a price I need: [the 3 questions]. If you prefer, I can come and see it: the visit is [amount] and it's deducted if we do the job.»
- **Outside the area:** «Thanks for writing. [Area] is outside the area I cover; I'd recommend finding someone local. Good luck!»
- **Confirming a visit:** «Confirming tomorrow, [day] between [time] and [time] at [address]. I'll let you know when I'm heading over.»
- **On my way:** «I'm heading to your place, I'll be there in about [minutes].»
- **Emergency:** «I can come by today at [time]. An out-of-hours emergency has an extra charge of [amount]. Does that work for you?»
- **When finished:** «The job is done: [what was done]. Total: [amount]. You can pay by [methods]. The guarantee is [timeframe] and covers [what]. Thank you!»
- **Maintenance:** «Hi [name], it's been [6] months since the [job]. It's a good idea to do [maintenance] so it keeps working well. Shall we set a date?»

## What is never done

- **Prices:** the reference ones from the sheet; a fixed price only after seeing the job or with photos. The bot never fixes a price on its own.
- **Safety:** no instructions for the customer to «fix it themselves» with gas or electricity. If they ask, the answer is the visit.
- **Licenses:** jobs that require a license (gas, electrical work in some cases) are signed off by the licensed professional; the assistant does not issue certificates.
- Do not promise a time you won't keep: better a real time window.
- Photos of customers' homes on social media only with permission and without showing where they live.

## This week

Set up the WhatsApp quick replies with your 5 most-asked-about jobs and the 3 questions to quote. Count how many questions you answered while on the job without stopping.
