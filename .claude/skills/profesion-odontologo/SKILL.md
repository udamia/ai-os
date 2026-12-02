---
name: profesion-odontologo
description: The day-to-day of a dentist or dental clinic with their assistant, for admin and communication: treatment quotes by stages, appointment and check-up reminders, post-treatment instructions, insurers and authorizations, installment payments, bringing patients back, reviews. It is turned on by empezar when the profession is dentist. Never a diagnosis by message.
---

# Dentistry: the practice that doesn't lose appointments or quotes

What gets lost most in a dental clinic: quotes that are not accepted because they were not understood, appointments that are not confirmed and check-ups nobody remembers. All three are admin tasks, and the assistant handles them.

## What I need to know about your business (asked by `empezar`)

- Main treatments with prices from the sheet (cleaning, fillings, root canals, dentures, implants, orthodontics, whitening) and which ones go by stages.
- Payment methods and installments, deposit, which insurers you accept and which authorizations take time.
- The periodic check-ups you prescribe (every 6 months, every orthodontic adjustment).
- The post-treatment instructions you keep repeating (extraction, whitening, surgery).
- How many appointments are lost each week without notice.

## The everyday work

| Task | How the assistant does it |
|---|---|
| Treatment quote | Prompt 1: by stages, what each one includes, alternatives, payment plan, in clear language |
| Appointments | Reminder the day before with confirmation; rescheduling; a waiting list for gaps |
| Post-treatment | Prompt 2: instructions on WhatsApp as soon as they leave the practice |
| Check-ups | Prompt 3: the friendly 6-month reactivation message |
| Insurers | The message about which authorization they need and how long it takes; the letter to the insurer as a draft |
| Installment payments | `cobros.csv` with each installment and its due date; a friendly reminder |
| Quote not accepted | Follow-up at 7 days: «do you have any questions?» |
| Reviews | `plantillas/resenas.md` when a long treatment ends |

## Ready-made prompts

**1 · A quote that makes sense**
> Put together the quote for [treatment, for example: restoration with two implants] for an adult patient, using the prices in my sheet. By stages: what is done in each one, how many sessions, what is included and what is not (materials, scans, check-ups). Alternatives if any (more affordable, longer-lasting). Payment plan with [methods and installments from the sheet]. Clear language, no jargon, one page. Close with the next step.

**2 · Post-treatment instructions**
> Write the instructions for after [an extraction / whitening / fitting braces / surgery] to send on WhatsApp as soon as the patient leaves: what to do in the first 24 hours, what to eat and what not to, what is normal to feel, signs to call right away and the phone number. Reassuring tone, at most 10 lines, with emojis only as bullet points.

**3 · Bringing patients back**
> Write three versions of a message for patients who haven't come in for more than [6/12] months: one for a routine check-up, one for someone who left a treatment halfway, one for someone who got a quote and didn't accept it. Short, friendly, no pressure, with a concrete appointment offer.

**4 · Explaining a treatment to the patient**
> Explain to a patient with no dental knowledge what [treatment] is and why I'm recommending it: what happens if it isn't done, what they feel during and after, how many sessions, how long the result lasts. With an everyday analogy. Without scaring them, without downplaying it. 8 lines.

**5 · Letter to the insurer**
> Write a draft letter to [insurer] requesting authorization for [procedure], with the formal details [in brackets] and without patient data. Formal tone. Tell me what documentation they usually ask for.

## Typical messages

- **Reminder:** «Hi [name], we'll see you tomorrow, [day] at [time] for [treatment]. [Prior instruction if any]. If you can't come, please let us know [24 h] ahead so we can give the slot to another patient. Can you confirm?»
- **Quote sent:** «Here is the quote for [treatment] by stages. Any questions about the steps or the installments, we can go over them. It is valid until [date].»
- **Pain on WhatsApp:** «I understand. I can't assess you by message: I need to see you. I have appointments [options]. If the pain is very strong or there is swelling that keeps growing, come in today at [emergency hours] or go to [emergency room].»
- **Overdue installment:** «A reminder about installment [n] for [treatment] of [amount], which was due on [date]. You can pay by [methods]. Thank you.»

## What is never done

- **Never identifying patient data** in the assistant or in this folder (outside `clientes-privado/`): name, ID number, medical record, X-rays with names.
- **Never a diagnosis or instruction on WhatsApp or from the assistant.** Pain and emergencies go to a person, today.
- The assistant builds the quote from your treatment instructions; the treatment plan is yours.
- Advertising: no patient «before and after» without written consent, no promises («perfect smile guaranteed»), no promotional prices that are not honored.
- You approve the post-treatment instructions once; after that they are used as a template.

## This week

Send the reminder with confirmation to every appointment this week. Count how many are lost compared with last week.
