---
name: profesion-gastronomia
description: The day-to-day of a restaurant, café, bakery, caterer or meal-prep business with their assistant: bookings and orders on WhatsApp, the menu and its descriptions, recipe costs and selling price, orders to suppliers, weekly menu, events and catering quotes, reviews, content with photos of what comes out of the kitchen. It is turned on by empezar when the profession is food service.
---

# Food service: the numbers work when the menu is costed and WhatsApp answers on its own

In food service margins are small and questions are many. The assistant costs recipes, writes the menu, answers bookings and orders, builds event quotes and gives you content from what you already cook.

## What I need to know about your business (asked by `empezar`)

- Type of business (dine-in, delivery, meal prep, made-to-order baking, catering) and kitchen and opening hours.
- The menu or products with prices, and the 5 dishes that sell most.
- Costs of the main ingredients (or the last purchase) to cost recipes.
- Delivery: areas, cost, platforms you use, delivery time.
- Bookings: how you take them, how many no-shows you get, whether you ask for a deposit for groups.
- Events or orders: how far in advance, what is included, deposit.

## The everyday work

| Task | How the assistant does it |
|---|---|
| Bookings and orders | `whatsapp/mis-respuestas.md`: hours, menu, delivery, booking with confirmation |
| Costing a recipe | Prompt 1: cost per portion, suggested price with your margin, which ingredient weighs most |
| The menu | Prompt 2: short descriptions that make people hungry, allergens, no empty adjectives |
| Order to suppliers | From the week's list to an order organized by supplier |
| Weekly menu (meal prep) | Prompt 3: balanced, costed, repeatable |
| Event quote | `plantillas/presupuesto.md` + Prompt 4 |
| Reviews | `plantillas/resenas.md`: all answered within 48 h, the bad ones calmly |
| Content | Prompt 5: what comes out of the kitchen, shot on a phone |
| Event deposits and payments | `cobros.csv` |

## Ready-made prompts

**1 · Recipe costing and selling price**
> Cost this recipe: [ingredients with quantities and the purchase price of each one, makes N portions]. Give me: cost per portion, the ingredient cost as a % if I sell at [current price], the suggested price for an ingredient cost of [30%] and which ingredient weighs most in the cost. A simple table. If a price is missing, leave it [in brackets].

**2 · A menu that makes people hungry**
> Write the menu description for [dish]: 2 lines, what it has and how it is made, no empty adjectives («delicious»), with the detail that makes it different. Mark allergens and whether it is [vegetarian/gluten-free]. A short version for the delivery app.

**3 · Weekly meal-prep menu**
> Put together this week's meal-prep menu: [N] options per day, [restrictions: gluten-free, vegetarian], using the dishes I already make [list] and 2 new ones per week. For each dish: approximate cost per portion with my prices, selling price with my margin, and the shopping list grouped by supplier. It must be cookable in [hours] with [people].

**4 · Catering or event quote**
> Put together the quote for [event: type, number of people, date, venue, time]: proposed menu by moment (reception, main, dessert, drinks), what is included (tableware, staff, transport, setup) and what is not, price per person and total with my margin, deposit and conditions from the sheet, what happens if the number of guests changes. One page, clear language.

**5 · Content from the kitchen**
> With this week's dishes [list], give me 4 posts: the process of one (a 15 s short video, what to film), the finished dish with the story of why we make it this way, a question for customers (which one they prefer), and a useful tip (how to store it, what to pair it with). 3 to 5 lines of text each, hook first, no price.

**6 · Replying to a bad review**
> This review [paste, without the name]: write the public reply in 4 lines: thank you for telling us, acknowledge the concrete point without excuses, what we did or will do, an invitation to continue in private. Calm, no arguing.

## Typical messages

- **Booking:** «Hi! Yes, we have a table on [day] at [time] for [N]. I'll book it under [name]. For groups of more than [N] we ask for a deposit of [amount]. We'll hold the table for [15 min] after the booking time.»
- **Delivery order:** «Hi! Here's the menu: [link or short list]. We deliver to [areas] for [cost], it takes [time]. What can I send you?»
- **Confirming an order:** «Done: [order] for [total], payment by [method]. It leaves in [time] for [address].»
- **Made-to-order:** «Yes, we can do it for [date]. [Product] for [N] people is [price]. We confirm it with a deposit of [amount] before [date]. Shall I prepare it for you?»
- **Closed:** «We're closed right now ([hours]). Leave us your order or booking and we'll confirm as soon as we open.»

## What is never done

- **Allergens and ingredients:** never state «it doesn't contain X» unless it is verified in the real recipe. A mistake here is a health problem.
- Prices only from the menu and the sheet; promotions with the cost in view.
- Bookings: the bot takes the booking request; a person gives the final confirmation if the dining room is close to full.
- Reviews: never argue in public, never make up reviews, never offer money for one.
- Permits, food safety inspections and invoicing are yours; the assistant reminds you of due dates if you load them.
- Photos of customers in the dining room without permission: no.

## This week

Cost your 5 best-selling dishes with Prompt 1. There is almost always one that leaves no margin.
