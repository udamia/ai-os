---
name: investigacion-y-contenido
description: The research and content for a guide, a course or a resource: real books and sources to study, research with sources marked [V] or [I], the «megaprompt» that defines the product (what it sells and what it does not, what is forbidden, what is required, structure, how it is written) and the 5 ad texts. Use it when someone says «research X», «build the megaprompt», «find real books on X», «write the test version», «the 5 launch copies».
---

# Research and content

It sits between the name and angle (P1 of `ebook-de-cero`) and the written text. This is where what the product promises comes from: it is not cut down.

## Step 0 · Read what already exists

`trabajos/<producto>/00-brief.md`, the P1 research, the customer's voice bank if it exists (`brief-angulo-oferta`). What already exists is reviewed, not redone.

## Step 1 · Real books and sources

- The 3 or more books, courses or sources an expert would read on the topic: title, author, link and **why it is useful**. In `contenido/fuentes.md`.
- What readers praise and criticize: **3-star reviews are the honest ones**; buyers' questions («does it include X?») tell you what the buyer missed. What they ask for and the book does not have is a table of contents for ours.
- **What is free and why it is not enough:** the most-watched free tutorial on the topic and its most-liked comments. What people still cannot solve after watching it («I can't get it to work») is what the product has to solve step by step.
- If the **category anchor** shows up (the book the whole audience knows), read it before writing.
- Buying a competitor's product to study it, yes. **To take its content, never.**

## Step 2 · Content research with sources

`contenido/investigacion.md`:

- One block per product topic, with concrete facts.
- **Each fact marked [V]** (verified, with the URL of the page where it was read) **or [I]** (inferred). **A search engine's summary is not the source:** it helps find the URL; the fact is read on the page and copied exactly, with its number and its unit.
- If a fact cannot be found: «Missing fact» and what to look for. It is never made up.
- At the end: the sources, **«Open questions»** (the «missing facts» together) and **«Refuted»** (what was taken as true and the sources disprove: it is not written in the product).
- A source only half read (paywall, video without a transcript) is marked «partial», never treated as read.
- Search in the market's language and with people's own words; the search engine's autocomplete and «people also ask» tell you what the audience asks: each repeated question is a candidate section.
- **Third-party tools, apps, plans and prices are verified on their official site, with date.** What expires in months is not taught.
- Technical content that cannot be made up (recipes, doses, patterns, regulations): the decision on how it is done belongs to the owner, in writing (required source or AI with strict control, case by case).

## Step 3 · The megaprompt

`contenido/megaprompt.md`. The product is not written in the chat: it is written with this document next to it. Sections, in order:

1. **Header:** name, brand, version and date. Market and register. Audience.
2. **ROLE:** who writes, for whom, in what tone. No hype, never condescending, short sentences, no jargon. If it is an impulse buy (low price): none of the logic of an expensive course (long author story, deep objections); the failed attempts mentioned are everyday ones («I tried three times and it came out wrong»).
3. **WHAT IT SELLS (and what it does NOT):** the promise and the mechanism **with its own name** («without its own name it is not a mechanism, it is an interchangeable promise»). And why what is free is not enough.
4. **FORBIDDEN:** words and promises that do not go in. In health, money or body topics: cures, weight loss figures, guaranteed timeframes, medicines, brands.
5. **REQUIRED:** disclaimers and notices, with the page where each one goes.
6. **STRUCTURE:** blocks with how many pages and what each one includes. One idea per section; each section works on its own. The result is already high in the promise: what the structure moves is **time and effort** (a plan by days, short steps, ready-made templates).
7. **BONUSES** (up to 5): free, practical, each one tied to an objection («bonus 2 answers “I don't have time”»).
8. **PAID ADD-ONS:** never bonuses; each one covers a different dimension of the same job (more content, the step-by-step, what shows the result). Prices in the sheet, not here.
9. **HOW TO WRITE:** register, units, length, no «as we saw on page 14».
10. **WHAT TO CHECK before calling it finished:** everything the page and the ads promise is inside; zero forbidden words; the advertised total matches what it includes; zero [I] or refuted facts stated as facts; **that it has not drifted out of its niche** («digital product» is the format, not the niche: if «entrepreneur», «scale», «guru» show up when the niche is not that, it is rewritten).

The owner's idea is **organized, completed and strengthened**, not replaced.

## Step 4 · The 5 ad texts

- Base: the texts of those who have been advertising the longest in your field: which is the winner and since when, what secondary angles it keeps running, what it is testing this week, what friction it answers («how does it arrive», «does it work if…»). The ones that include the price are studied only for structure: yours go without price.
- 5 variants, **a different angle each**, with primary text, headline and description, ready to paste. Hook in the first line, concrete benefits, a clear call. At least one removes the main friction.
- Rules from `guiones-y-copys` G2: no price, the problem in general (never claiming something about the person), delivery described as the normal thing, urgency only if real, a single register.

## 🛑 P2 · Content and copy

What is shown: table of contents in 10 to 15 lines, each bonus and add-on in one line, the mode (test version or full), the tentative sales format, the 5 copies as a document. The owner corrects the table of contents, bonuses and copy. Prices are not asked for here.

## Step 5 · The test version (only if the mode is «test cheaply»)

- Scope cut down by the owner: the main product and 1 or 2 bonuses; the rest, after the first winner.
- Text: one `.md` per megaprompt block in `contenido/texto/`.
- Check against the megaprompt, noted: zero forbidden words, zero promises from the list, disclaimers where needed, zero slips into the other register (Grep limited to `contenido/`).
- Simple PDF: `ebook-de-cero`, «The PDF».

## 🛑 P2B · Written text

One line with the count («14,500 words, 0 forbidden words, 0 register changes») and the PDF.

## Checklist

- [ ] P0 and P1 closed before writing.
- [ ] Each fact with a source and marked [V] or [I]; what is missing says «Missing fact»; what is partial, «partial».
- [ ] No fact comes only from a search engine's summary.
- [ ] Megaprompt with the 10 sections, a single register, a forbidden list if the niche is sensitive.
- [ ] Free bonuses and paid add-ons, kept separate; each bonus with its objection.
- [ ] No jargon from outside the niche.
- [ ] 5 copies, one angle each, no price.
- [ ] Everything that will be promised is inside.
