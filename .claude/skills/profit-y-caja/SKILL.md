---
name: profit-y-caja
description: How much money the day, the week or the month really left: real income collected minus real expenses paid, by product or service and by channel, with the business Cash Book up to date. Use it when someone says «how are we doing?», «how much did we make this month?», «yesterday's profit», «update the Cash Book», «this number doesn't add up», «how much did each service leave me?», «how much money is there?». It never estimates: if a figure is missing, it says so.
---

# Profit and Cash Book

**Profit = what really came in minus what really went out.** Never by average, never with a fixed exchange rate, never «more or less». If a source does not respond, the number comes out with that source marked as pending, not with a zero or a made-up figure.

## Where the numbers live

- **The Cash Book:** `clientes-privado/caja.csv` (fecha, tipo, concepto, canal, producto_o_servicio, cliente, monto, moneda, forma_de_pago, comprobante, nota). `tipo` is `ingreso` (income) or `egreso` (expense). If you use a Google Sheet, same structure, and the assistant reads it through the connector.
- **The sources:** the payment gateway (Stripe, PayPal, your store), the bank, cash, petty cash. What the gateway shows you as «net» (after its fee) is what came in. Refunds are subtracted on the day they are made.
- **Expenses:** advertising (the ad platform's dashboard, day by day), supplies, suppliers, fees, shipping. The **fixed costs of the month** (rent, salaries, subscriptions) are not subtracted from the day: they go to the month's result.

## Before giving a number

1. **Which day and which cutoff.** «How are we doing?» is today so far; «yesterday's» is the closed day. If they do not say, today.
2. **Never an earlier number.** Every time they ask, look at the source again. Not the one from the conversation, not the one in the Cash Book.
3. **If there is foreign currency,** the real exchange rate of the day from the source you always use (the same one, noted in the row). Without an exchange rate, the number comes out in the original currency and that is stated.

## P1 · The day's profit

```
💰 [day] [date] · cutoff [time]

Income collected: [amount] ([N] sales · by channel: …)
Refunds: −[amount]
Expenses for the day: −[amount] (advertising [x] · supplies [y] · fees [z])
PROFIT FOR THE DAY: [amount] 🟢/🔴

By product or service: [each one with sales, income, direct expense and profit, even if it is 0]
Pending: [source that did not respond, if any]
```

- **All products or services, even if they are at 0.** One that is missing is an entry error, not a zero.
- If you sell in two circuits (home country and abroad, two stores, two currencies), **each one separately and never mixed**; the total at the bottom, in a single currency with the exchange rate stated.
- Sales from an ad are attributed by what the gateway or the store says (the order's origin), not by what it «seems».

## P2 · Update the Cash Book

- One row per real movement. The assistant proposes them from the sources; you confirm them and it writes them. It never enters anything «by eye».
- An expense without a receipt is entered anyway, with `comprobante` = «sin» (none), and goes onto the list for the accountant.
- A closed day is not rewritten: if a refund or an expense arrives late, **it goes in as a row dated today with the note «belongs to [day]»**. That way the trail stays.

## P3 · The week and the month

```
📊 [month]
Income collected · Refunds · Direct expenses · OPERATING PROFIT
Fixed costs of the month (by category) · RESULT FOR THE MONTH
By product or service: table
By channel: table
What left the most · What left the least · What changed compared with last month
```

- Before closing a month: make sure all expenses are there (subscriptions, bank fees, taxes paid). The list of subscriptions lives in `contexto/ficha-del-negocio.md` or in `clientes-privado/suscripciones.md`.
- If you put in money from your own pocket, it goes separately as a «contribution», not as income.

## P4 · «How much money is there?» (fixed format)

```
TOTAL: [sum of everything]
Available (today): bank [x] · gateway already released [y] · cash [z]
To collect: gateway pending release [a] · customers who owe [b] (from clientes-privado/cobros.csv)
To pay this week: [c]
```

## P5 · A number that does not add up

1. Where each version comes from (which source, which cutoff time).
2. Look at the live source again.
3. The usual causes: gross versus net (the gateway takes its fee), the ad account's day versus your day (time zones), a sale counted twice (the store and the gateway are the same payment), a refund that was already subtracted.
4. Answer in three lines: the number, where it comes from and why it differs.

## P6 · Audit (once a month, 20 minutes)

Each source against the Cash Book: gateway, bank, cash, ad dashboard. A table source by source, difference and cause. Whatever cannot be explained is said as such.

## Rules

- Profit = real income minus real expenses. Nothing estimated.
- Never count the same payment twice (store and gateway).
- Circuits and currencies kept separate; the total with the exchange rate stated.
- All products, even if they are at 0.
- No source, «no data», never zero.
- This Skill reads and updates the Cash Book. It does not touch gateways, move money or pay.
- Customer data only in `clientes-privado/`. Business numbers are not sent by Telegram or email unless you ask.
