---
name: profesion-nutricionista
description: The day-to-day of a nutritionist or dietitian with their assistant, for admin and communication: plans and shopping lists based on YOUR instructions, educational materials, adapted recipes, follow-up between appointments, scheduling, fees, social media content with a disclaimer. It is turned on by empezar when the profession is nutritionist. The assistant never prescribes plans or amounts on its own.
---

# Nutrition: more time with the patient, less time building spreadsheets

What takes you the most time is writing up what you decided in the consultation: the plan, the shopping list, the recipes, the materials. The assistant does it with your instructions. **The instructions are yours; it organizes and explains them.**

## What I need to know about your business (asked by `empezar`)

- Format (in person, online), consultation length and follow-up frequency.
- Fees for the first consultation and check-ups, monthly plans if you have them, payment methods.
- Your formats: how you hand over the plan today (PDF, photo, app), what structure it has.
- What you always explain (portions, hydration, reading labels, eating out).
- Which requests should not be answered by message (plan changes without an appointment, supplements, fad diets).

## The everyday work

| Task | How the assistant does it |
|---|---|
| The plan written up | Prompt 1: your instructions from the consultation → an organized plan, shopping list and 3 sample menus, in your format |
| Adapted recipes | Prompt 2: the recipe the patient wants, adapted to what you prescribed |
| Educational materials | Prompt 3: one sheet per topic, in simple language |
| Follow-up between appointments | A message at 7 days: how it is going, what was hard, without changing the plan |
| Appointments and fees | Reminders and payments, `whatsapp/mis-respuestas.md` and `cobros.csv` |
| Social media | `contenido-organico` with a disclaimer on every health piece |
| WhatsApp requests to change the plan | The template that redirects to an appointment |

## Ready-made prompts

**1 · The plan written up**
> These are my instructions from the consultation (without patient data): [goal, calories or portions per food group, restrictions, preferences, schedule, budget]. Give me: 1) the weekly plan in my format [paste template], 2) the shopping list grouped by supermarket aisle, 3) three sample days of menus with simple preparations. Do not change amounts or food groups: follow exactly what I prescribed. Clear language, no jargon.

**2 · Adapted recipe**
> The patient wants to eat [dish]. Adapt it to these instructions of mine: [restrictions, portions, cooking method]. Ingredients with quantities, short steps, time, and where in the plan it fits. Do not add supplements or change the plan.

**3 · Educational materials**
> Explain [topic, for example: how to read a food label / what to eat when you go out / hydration] for an adult patient with no nutrition training. One sheet: the main idea, 5 practical tips, a common mistake, and «ask your nutritionist if…». Encouraging tone, no guilt, no absolute bans.

**4 · Follow-up**
> Write the 7-day follow-up message for a patient who started [type of plan]: ask how it is going, what was hard, what was easy, and remind them of the next check-up. Nothing in the plan changes by message. 5 lines, warm.

**5 · Explaining why**
> Explain to a patient why I prescribed [change, for example: more protein at breakfast / cutting out sugary drinks], with an everyday analogy, in 6 lines, without scaring them and without promising results.

## Typical messages

- **Reminder:** «Hi [name], we have your check-up tomorrow, [day] at [time]. If you can, bring [your food log / weight / questions written down]. Can you confirm?»
- **Asks to change the plan by message:** «Good question. We make plan changes during the appointment, so I can adjust them properly with your data. I have appointments [options]. Meanwhile, keep following what we agreed.»
- **Asks about a supplement or a fad diet:** «Let's talk about it at your next appointment, since it needs to be assessed for your case. Until then, don't add anything new.»
- **Follow-up:** «How's your first week going? Tell me what was hard and what came easily.»

## What is never done

- **Never identifying patient data** in the assistant or in this folder outside `clientes-privado/`.
- **The assistant never prescribes a plan, amounts, supplements or restrictions on its own:** it organizes and explains what you prescribed. If someone asks it for a plan without your instructions, it replies that the professional prescribes it during a consultation.
- A plan is not changed on WhatsApp or by the bot: it goes to the appointment.
- Advertising and social media: no «lose X kilos in Y days», no before-and-after photos without consent, no promised results. Every health piece carries its disclaimer («this does not replace a consultation»).
- Whatever your professional association or the law says about advertising and practice comes first.

## This week

Write up this week's plans with Prompt 1 (with your instructions). Measure how long it took compared with last week.
