---
name: profesion-comerciante
description: The day-to-day of a shopkeeper, store or distributor with their assistant: answering price and stock questions on WhatsApp, product descriptions, promotions that don't give away margin, orders to suppliers, stock and margin tracking in a spreadsheet, reviews, product content, payments and shipping. It is turned on by empezar when the profession is shopkeeper or store.
---

# Retail: every question answered and every sale leaving a margin

In a shop the assistant is worth it for three things: answering repeated questions fast (price, stock, shipping), writing what sells (descriptions, promotions, posts) and keeping the numbers at hand (margin, stock, what customers who buy on credit owe you).

## What I need to know about your business (asked by `empezar`)

- What you sell, how many products and whether you have a catalog (spreadsheet, online store, a printed price list).
- Channels: shop, WhatsApp, online store, social media, marketplaces.
- Shipping: areas, costs, timeframes, in-store pickup.
- Payment methods, installments, discounts for cash or quantity, exchange policy.
- Main suppliers and how often you restock.
- The approximate margin per product family (so promotions do not give money away).

## The everyday work

| Task | How the assistant does it |
|---|---|
| «How much is it? Do you have it?» | `whatsapp/mis-respuestas.md` with fixed prices from the sheet and the catalog; you confirm stock, or the flow reads your spreadsheet |
| Product descriptions | Prompt 1: benefits, dimensions, who it is for, in your tone |
| Promotions | Prompt 2: with the margin in view, never below cost |
| Orders to suppliers | Prompt 3: from your stock spreadsheet to an organized order |
| Restocking | An alert in the morning check-in when a product drops below the minimum (if you keep stock in a spreadsheet) |
| Reviews and posts | `plantillas/resenas.md`, `contenido-organico` (one piece per product, with real use) |
| Customer accounts | `cobros.csv` per customer; a friendly reminder |
| Exchanges and complaints | The policy from the sheet, applied the same to everyone; anything unusual, to you (`reclamos-y-devoluciones`) |

## Ready-made prompts

**1 · A description that sells**
> Write the description of [product] for [online store / WhatsApp catalog / post]: who it is for, what problem it solves or what moment it goes with, 3 features turned into benefits, dimensions or technical details, how to care for it, what it includes. Tone from my sheet. Two versions: one of 4 lines and one of 10. No exaggerating and no made-up features.

**2 · A promotion that doesn't give away margin**
> I want to run a promotion on [product or family] for [reason: a date, slow-moving stock, a launch]. My cost is [x], my price [y]. Suggest 3 mechanics (for example: 2-for-1 on the one that's overstocked, a bundle with a high-margin item, a quantity discount), with the margin each one leaves and how many units I have to sell for it to pay off. Text for WhatsApp and for a post. No «last few units» if it isn't true.

**3 · Order to a supplier**
> With this stock spreadsheet [paste: product, current stock, minimum, sales this month] put together the order to [supplier]: what to order, how much (to cover [N] weeks based on sales), and the email or message to the supplier with the order sorted by code. Flag what is below the minimum.

**4 · Margin and stock spreadsheet**
> Give me a simple spreadsheet to track stock and margin in my shop: exact columns, formulas ready to paste into Excel or Sheets (margin per product, turnover, minimum alert), how to update it in 10 minutes a week, and the 3 alerts I should check every month.

**5 · Replying to a complaint about a product**
> A customer writes: «[paste, without their name]». My exchange policy is [from the sheet]. Write the reply: acknowledge it, apply the policy clearly, offer the concrete solution (exchange, refund, repair) and the next step. Calm tone, 5 lines, for WhatsApp.

**6 · Product content**
> For [product], give me 4 post ideas with real use: how it is used, who it is for, a common mistake when choosing it, before and after or an honest comparison. Each one with a hook, 4 to 6 lines of text and which photo or video to take with your phone. No price (it goes by private message).

## Typical messages

- **Price and stock:** «Hi! [Product] is [price]. We have [colors/sizes/variants]. Shipping to [area] [cost and timeframe] or pick it up at [address]. Shall I put one aside for you?»
- **Out of stock:** «It just sold out. More arrive around [approximate date]; if you like, I'll let you know as soon as it's in. Meanwhile, I have [alternative].»
- **Confirming an order:** «Done: [product × quantity] for [total]. Payment by [method]. We'll ship it on [day] by [carrier] and send you the tracking.»
- **Customer account:** «Hi [name], a reminder about the balance of [amount] from [date]. You can pay by [methods]. Thank you!»
- **Exchange:** «Yes, you have [timeframe] to exchange it with the receipt and unused. Bring it whenever you like or we can arrange a pickup.»

## What is never done

- **Prices only from the sheet or the catalog.** The assistant never «estimates» a price or promises a discount you did not give.
- **Stock:** the bot does not confirm stock unless it reads your spreadsheet in real time; it says «I'll confirm it shortly».
- «Last few units» or «today only» promotions only if they are true: your country's consumer protection law regulates them, and customers notice.
- The exchange policy applies the same to everyone; you decide the exceptions.
- Card details are never asked for or stored on WhatsApp.
- You or your system do the invoicing and charging; the assistant prepares, it does not charge.

## This week

Build the WhatsApp quick replies for your 10 most-asked-about products. Count how many questions you answered with a shortcut.
