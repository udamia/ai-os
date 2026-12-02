---
name: profesion-veterinario
description: The day-to-day of a vet clinic, dog grooming salon or pet shop with a consulting room, with their assistant, for admin and communication: appointments and vaccine and deworming reminders, post-visit instructions for the owner, surgery and treatment quotes by stages, payments, WhatsApp replies (emergencies, hours, prices), educational materials for owners, reviews and content. It is turned on by empezar when the profession is vet. Never a diagnosis by message.
---

# Vet clinic: reminders that bring patients in and a WhatsApp that doesn't interrupt the consultation

In a vet clinic the calendar is the business: vaccines, deworming, check-ups. The assistant keeps that calendar, answers the repeated questions and builds quotes that owners understand. **The clinical work is yours: never a diagnosis on WhatsApp.**

## What I need to know about your business (asked by `empezar`)

- Services and prices: consultation, vaccines, deworming, spaying and neutering, common surgeries, grooming, hospitalization, home visits.
- Hours, out-of-hours or emergencies (whether you take them and what they cost; if not, where you refer).
- The health plan you follow (vaccine schedule by species and age) for the reminders.
- Payment methods, installments for surgeries, deposit.
- The post-visit instructions you repeat most (after surgery, antiparasitics, diet).

## The everyday work

| Task | How the assistant does it |
|---|---|
| Vaccine and deworming reminders | `clientes-privado/seguimiento.csv` per patient (pet's and owner's name): `proximo_paso` = «vaccine X», `fecha_proximo`; the morning check-in brings them up and the message goes out as a draft |
| Appointments | Confirmation the day before; grooming with a pickup time |
| Post-visit | Prompt 1: clear instructions for the owner, as soon as they leave |
| Surgery or treatment quote | Prompt 2: by stages, what is included, payment plan |
| Emergencies on WhatsApp | The template: what to do now and where to go; never diagnose |
| Educational materials | Prompt 3: one sheet per topic (new puppy, senior pet, heat, fireworks) |
| Payments | `cobros.csv` |
| Reviews and social media | `plantillas/resenas.md`; `contenido-organico` with patients (with the owner's permission) |

## Ready-made prompts

**1 · Post-visit instructions**
> Write the instructions for the owner after [spaying or neutering / vaccination / treatment X] of [species, age]: what to do in the first 24 to 48 hours, medication with times [in brackets, I'll fill them in], what to feed, what is normal, signs to call right away and the phone number. Reassuring tone, at most 10 lines, for WhatsApp.

**2 · A quote the owner understands**
> Put together the quote for [procedure] for [species, size, age] with my prices: what is included (pre-surgical checks, anesthesia, hospitalization, medication, check-ups), what is not, how many visits, payment plan [from the sheet], and what happens if something comes up during the procedure. Clear language, without scaring them, without downplaying it. One page.

**3 · Materials for owners**
> Explain [topic, for example: how to prepare the home for a puppy / caring for an older dog / heatstroke / fear of fireworks] for an owner with no prior knowledge: 5 practical tips, 3 common mistakes, warning signs and when to come in. One sheet, friendly tone. No medication instructions.

**4 · Reminder plan**
> With the health schedule I'm giving you [vaccines and deworming by species and age], build the reminder table: what, when (weeks or months after the previous one), and the short message for the owner for each one. I'll load it into seguimiento.csv per patient.

**5 · Bringing patients back**
> Write two messages for owners who haven't come in for more than 12 months: one for the annual check-up with vaccine, another for someone who left a treatment unfinished. Short, with affection for the pet (use its name), no pressure, with an appointment offer.

## Typical messages

- **Appointment:** «Hi! We have an appointment for [pet's name] on [day] at [time]. Please bring them [fasting / on a leash / in a carrier]. Can you confirm?»
- **Vaccine reminder:** «Hi [name], [pet] is due for the [X] vaccine this week. Shall we book an appointment? It's [price].»
- **Emergency on WhatsApp:** «If [pet] is [serious symptom], don't wait: bring them now to [address] or go to [24-hour emergency vet]. I can't assess them by message. On your way: [a safe, general instruction, such as keeping them still and warm].»
- **Grooming:** «[Pet] is ready, you can pick them up from [time]. It's [price], payment by [methods].»
- **Post-visit:** «Here are [pet]'s instructions: [Prompt 1]. If anything seems off, write to me.»

## What is never done

- **Never a diagnosis or medication on WhatsApp or from the assistant.** Doses, drugs and treatments are yours, in a consultation.
- **Owners' data only in `clientes-privado/`.** The pet's name can be used in messages; the owner's name and address, not on social media.
- Emergencies: the bot passes them on immediately (the red list in `whatsapp/flujos/` includes «bleeding», «not breathing», «seizure», «poison», «hit by a car»); a person answers.
- Advertising: no photos of patients without the owner's permission, no promises of a cure.
- You sign prescriptions and certificates (vaccination, travel); the assistant prepares the format.

## This week

Load the upcoming vaccines for this month's patients into `seguimiento.csv`. The morning check-in tells you who to remind each day.
