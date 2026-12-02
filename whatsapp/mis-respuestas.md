# My WhatsApp answers

The `whatsapp` Skill fills it in from `contexto/ficha-del-negocio.md`. All in your tone (`contexto/voz.md`). Each answer, short: 2 to 5 lines, one emoji at most. If something changes in the business sheet, ask «update my answers».

## Business profile

- **Name:** [business name]
- **Description (up to 139 characters):** [what you do and for whom, in one sentence]
- **Category:** [the closest one on WhatsApp's list]
- **Address:** [or «online service»]
- **Hours:** [from the business sheet]
- **Website or social media:** [from the business sheet]

## Welcome message

> [Typical greeting]. I'm [name] from [business name]. Tell me how I can help you and I'll get back to you as soon as possible. If you want to go faster: 1️⃣ prices · 2️⃣ hours and location · 3️⃣ book an appointment / ask for a quote.

## Away message

> Hi! Thanks for writing to [business name]. We are closed right now ([hours from the business sheet]). Leave me your question and I'll answer [first thing on the next working day]. If it's urgent: [what to do, or «write to us anyway and we'll look at it as soon as we can»].

## Quick replies (shortcut → text)

| Shortcut | When | Text |
|---|---|---|
| `/precios` | They ask how much it costs | [Short list of the services with a «fixed» price from the business sheet. Guide prices: «from». Closing: «Would you like me to put together a quote just for you?»] |
| `/horarios` | Hours | [hours from the business sheet] |
| `/ubicacion` | Where you are | [address + «I'll send you the location» or «we work online / do home visits in area X»] |
| `/turno` | They want an appointment or visit | [Ask for 2 or 3 day and time options, or your booking link if you have one. «I'll confirm as soon as I've noted it down.»] |
| `/presupuesto` | They ask for a quote | [The 3 questions you need to give a price. «With that I'll send you the quote in [timeframe].»] |
| `/pago` | How to pay | [payment methods and deposit from the business sheet] |
| `/datos` | Bank details for a transfer | [account details, account holder; only if you usually give them by WhatsApp] |
| `/faq1` | [frequent question 1] | [answer] |
| `/faq2` | [frequent question 2] | [answer] |
| `/faq3` | [frequent question 3] | [answer] |
| `/faq4` | [frequent question 4] | [answer] |
| `/faq5` | [frequent question 5] | [answer] |
| `/confirmo` | You confirm an appointment or job | [«All set, we're on for [day] at [time] at [place]. If anything changes, let me know [24 h] in advance.»] |
| `/recordatorio` | The day before | [«Just a reminder that tomorrow, [day], at [time] we have [appointment/visit]. Shall we confirm?»] |
| `/cobro` | A payment is due | [model from `plantillas/tareas.md`, adapted] |
| `/seguimiento` | You sent a quote and they didn't reply | [«Hi [name], did you get a chance to look at the quote? If you have any questions, we can go over them. It's valid until [date].»] |
| `/gracias` | You finished a job | [thank you + review request from `plantillas/resenas.md`] |
| `/nose` | You don't know the answer | [«Good question. I'll check and write back to you shortly, okay?»] |
| `/reclamo` | Someone complains | [«I'm sorry that happened. Tell me exactly what happened and we'll sort it out today.» And you follow up by hand.] |

The shortcuts can have English names if you prefer (`/prices`, `/hours`…): change them here and in WhatsApp Business at the same time.

## What the assistant does not write here

- Prices the business sheet doesn't have.
- Promises of results, deadlines you don't control, diagnoses.
- Client data.
