---
name: reclamos-y-devoluciones
description: Lists everything that could end in money returned (claims in the payment gateway, emails or messages asking for a refund, customers who expected something else), proposes what to do with each one with its code, and only acts with an explicit order, one at a time, through the right channel. Use it when someone says «are there complaints?», «R3 refund», «they want their money back», «they expected something else», «how many refunds were there this month?», and when the inbox or a DM passes on a complaint.
---

# Complaints and refunds

**No complaint stays open without being seen, each refund is done only once, through the right channel, without taking away from the customer what they already have, and the message they receive puts them at ease.** A complaint is what costs: money, time and reputation.

## Non-negotiable

- **A refund needs an explicit order from the owner, for each case, never in bulk or by inference.** «Refund all three» is not valid: each one is confirmed with its code.
- **The order is never canceled** if that takes away access to the product or service: the money is returned and the customer keeps what they had. (In almost every gateway and store, «cancel» and «refund» are different buttons.)
- **A claim open in the gateway is resolved in the gateway** (Stripe, PayPal, your store): if there is an open mediation or dispute, a refund made from somewhere else gets rejected by the gateway or counted twice.
- **A bank chargeback is not fought or refunded again:** it is already money returned. It is noted and you move on.
- The assistant reads the gateways; **the owner presses the refund button**, unless there is a tested script of your own and the owner gives the order with the code.

## Step 1 · List

1. Sources: the claims or disputes inbox of every gateway and store you use (check them from their dashboard or with a read-only connector), plus what comes in by email (`casilla-de-soporte`), DM or comment (`comentarios-y-dms`) asking for the money or expecting something else.
2. Each case with its **R#** (numbered in order within the month), order or payment, amount and currency, product, what the customer is asking for and **how long they have been waiting**. The record lives in `clientes-privado/reclamos.csv` (fecha, R#, cliente, pedido, monto, moneda, motivo, estado, resuelto_el, nota).
3. To look at one: its row, without card details.

## Step 2 · What is proposed in each case

| Case | What is proposed | Through where |
|---|---|---|
| **Claim or mediation open in the gateway** | «R1: I'll refund it, OK?», as what is going to be done, not as an open question. Fighting a mediation over a small amount almost always ends up costing more | From the gateway |
| **Bank chargeback** | One line, ⏸️. No refund, no fight, no message to them | Nothing |
| **Expected something else** (a physical object, another service) | Refund + short apology message, **double OK:** one before refunding, another before sending the message | From wherever you charged |
| **Asks for the money with no open claim** («I changed my mind», «it's not useful to me») | Within your guarantee period: refund on request, with its R#. Outside the period: the owner decides case by case; the assistant brings the facts (when they bought, whether they used the product) | From wherever you charged |
| **Complaint without asking for the money** | A human reply, the same day, with a concrete solution (`casilla-de-soporte`, draft structure). If it is not solved in 2 messages, offer the refund | Email or WhatsApp |
| **Card dispute on Stripe or similar** | It is listed. If you have clear evidence (confirmed delivery, usage), it is submitted; if not, it is accepted. The owner decides | From the gateway |

- **Do not ask again** what they expected to receive. If it is clear, it gets solved; if not, the owner looks at it.
- If they clearly expected something else, the refund goes ahead without making them wait.

## Step 3 · Before acting

1. **Has it already been refunded?** Check the gateway live and `reclamos.csv`. A refund made twice is money given away.
2. **The footprint:** show the owner the order, amount, currency, date, product and whether there is an open claim or «NO CLAIM». And the question: «R3: I'll refund the full [amount], OK?».
3. With «R3 refund», that one and only that one is done, for the full amount (a partial refund is requested separately, with an explicit amount) and in the currency they paid in.

## Step 4 · After refunding

- Check live that it shows as refunded and reply with the result.
- **The message to the customer, with its own order** (the second of the double OK): apology first, confirmation of the refund with the time it takes to show on their card (the gateway says it: 5 to 10 business days is common), and an open door. If the customer keeps the product, say so as the normal thing («the guide is still yours to use»). Register from the sheet, business signature. Always a draft.
- If your invoicing requires it, the credit note: a row in `clientes-privado/pendientes.md` for the accountant.
- Update `reclamos.csv` and, if it exists, the customer's row in `seguimiento.csv`.

## Step 5 · The monthly rate

«How many refunds were there this month?» → refunds in the month over sales in the month, by gateway, with the reasons grouped. It is the number that tells you whether there is an expectations problem (what the page or the ad promises is not what arrives) or a product problem. More than 3 to 5% in digital products calls for looking at the sales page first.

## Rules

- [ ] Complaints first, in every pass and in the morning check-in.
- [ ] Claim open in the gateway: refund proposed as a fact, not presented as a question.
- [ ] Chargeback: ⏸️, nothing more.
- [ ] Explicit order for each refund, one at a time, with its R#. Never in bulk.
- [ ] Never cancel an order in a way that removes access. Never a partial refund without an explicit amount.
- [ ] Before acting, check whether it has already been refunded.
- [ ] Expected something else: double OK; apology message without the phrase «we don't…».
- [ ] Never card details in the chat, in the report or in a file.
- [ ] Calm vocabulary: the facts as they are, the tone without drama.
