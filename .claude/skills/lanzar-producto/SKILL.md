---
name: lanzar-producto
description: The parent Skill for launching a new product or service, from the brief to the first repeatable sale: it builds the 14-piece checklist in an estado.md and calls each child Skill in order, with three stops of its own (kickoff, going out to sell, first sale that repeats). Use it when someone says «launch X», «we're starting a new product», «what does X still need before going out?», «the checklist for X», «how is the launch going?».
---

# Launch a product or service

It is a parent Skill: **it does not make the pieces, it puts them in order.** Each piece is made by its child Skill with its own stops. This one holds the checklist, knows what comes next and for whom, and has three stops of its own: LP0 (kickoff), GO (going out to sell) and W (the first sale that repeats).

## Step 0 · Read what already exists

`trabajos/<producto>/` (it may be a launch already started), `contexto/`, `decisiones/registro.md`, similar products you already sold. One line: what there is and at which piece it starts.

## Step 1 · 🛑 LP0 · Kickoff (up to 3 questions with options)

- **What it is:** a service, a physical product, a digital one (guide, course), a subscription.
- **Brand:** the usual one or a new one.
- **Market to start with:** just one (your city, your country, another language). Never «all of them».
- **Mode:** minimum version to test (cheap, fast) or full version. Recommended: test cheaply first.
- **Entry cost** in days and money, stated up front.

## Step 2 · The checklist in `estado.md`

| # | Piece | Child Skill | Done when |
|---|---|---|---|
| LP1 | Brief, potential and format | `brief-angulo-oferta` (P0 and the 10-question check) | brief approved; verdict GO |
| LP2 | Research and template | `investigacion-y-contenido` Step 1, `viralidad` if there will be video | 3 to 5 references of what sells, with what format and what angle |
| LP3 | Name and angle | `brief-angulo-oferta` P1 | decision noted |
| LP4 | Offer and price | `brief-angulo-oferta` P2 and 💲 | offer with the total; price in the sheet |
| LP5 | Brand and social media (if new) | `contenido-organico` (bio, at least 3 posts) | a profile that is not empty when people arrive |
| LP6 | Content or scope of the service | `investigacion-y-contenido` (megaprompt) or the written scope | what it includes and what it does not, in writing |
| LP7 | Look and cover or main image | `tapas-y-mockups` | style approved and main piece |
| LP8 | The product | `ebook-de-cero` if it is digital; for a service, the procedure and the materials | ready to deliver or provide |
| LP9 | Bonuses, mockups, «everything you get» | `tapas-y-mockups` | images of the bundle |
| LP10 | Social proof and sales format | a simple page by default; `quiz-funnel` or `video-de-venta-y-testimonios` if the field calls for it | real testimonials or the honest section without them |
| LP11 | Sales page | `landing-de-venta` + `evaluar-landing` (PASS) | published and checked on a phone |
| LP12 | Payment and delivery | your payment gateway or store, the checkout tested with a real purchase | end to end: pay, receive, the email that arrives |
| LP13 | Traffic channel | WhatsApp (`whatsapp`), social media (`contenido-organico`), ads (`guiones-y-copys` for the pieces; the owner uploads them to the platform) | at least one channel running on GO day |
| LP14 | Reading and first repeatable sale | `profit-y-caja`, `comentarios-y-dms`, `casilla-de-soporte` | W exit or «not validated» |

**Order and parallel work:** LP1 to LP4 in a row (without angle and offer there is nothing to produce). LP13 starts when there is an angle and a main image: the traffic pieces are produced while the product and the page are being made. LP5 before LP11. LP11 and LP12 together, both before GO.

Each piece: 🟢 done and verified · 🟡 waiting for the owner · 🔴 blocked · ⚪ not started · ⏸️ paused on purpose.

## Step 3 · 🛑 GO · Going out to sell (with an order)

All of this in 🟢 before spending a single dollar on bringing people in:

- [ ] LP11: page evaluated (PASS) and published.
- [ ] LP12: a real test purchase or order done end to end; the confirmation email or message arrives correctly.
- [ ] LP13: the channel ready (WhatsApp replies, 3 posts, or the ads written and reviewed).
- [ ] What the page, the ad and the checkout promise is in the product.
- [ ] `clientes-privado/` with the follow-up and payment files ready.

With GO, the channel is turned on. One line in `decisiones/registro.md`.

## Step 4 · Reading

Every day, 10 minutes (`manana` Skill + `profit-y-caja`): how many arrived, how many asked, how many bought, how much it cost to bring them. By channel and, if there are ads, by ad (spend, sales, cost per sale). **Numbers from the source, never from memory.**

- If people arrive and do not ask: the page.
- If they ask and do not buy: the offer or the price.
- If they buy and complain: the product or the expectation the page created.
- If nobody arrives: the channel.

Only one thing is changed at a time.

## Step 5 · 🛑 W · The first sale that repeats

Criterion: **4 or more sales from the same channel or ad, with a cost per sale lower than the margin each sale leaves** (`brief-angulo-oferta`, real economics). That means something is working.

With W:
1. The template is saved: which ad or message, which angle, which audience, which page. It is your winner and what gets iterated.
2. Scale little by little: more budget to what works (20% every 2 or 3 days while it keeps winning), never changing three things at once.
3. Only after that, the second market or the second channel.

## Step 6 · If it has not validated yet

Close with the table by channel and what was learned. **Next step, one of three, the owner decides:** another angle (`brief-angulo-oferta` Step 3, open angles) · another sales format · pause. What is paused stays paused. When to call it «not validated»: when total spend goes over 2 times the margin of one sale with no sales, or after 7 days with no signal.

## The card («how is X going?»)

```
📦 [product] · launch ([date])
🟢 LP1 to LP4 · brief, template, angle and offer
🟡 LP7 cover · waiting for your OK on option B
⚪ LP8 product · starts with the cover
🟡 LP13 channel · WhatsApp replies ready, 2 of 3 posts
Next: your OK on the cover
```
