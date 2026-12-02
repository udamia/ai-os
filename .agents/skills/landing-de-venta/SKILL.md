---
name: landing-de-venta
description: Builds, fixes or translates the business's sales page in an afternoon, from the sheet and the template in landing/. Use it when someone says «build my sales page», «build my landing page», «I want a page to sell X», «change [something] on the landing page», «translate the landing page into [language]», «redo the page». It writes trabajos/landing/index.html, checks it with herramientas/revisar_landing.py and the revisor-de-landing, and explains how to publish it (landing/publicar.md). It does not publish on its own.
---

# The sales page

Read `landing/LEEME.md`, `landing/plantilla.html`, `contexto/ficha-del-negocio.md`, `contexto/voz.md` and `contexto/negocio.md`. If the sheet has [brackets] in prices or hours, ask for that information before writing.

## The 3 non-negotiable rules

1. **Nothing made up:** no testimonials, no numbers («500+ customers»), no logos, no urgency. If there is no real fact, the section is adapted or hidden (`clase_testimonios` = `oculto`).
2. **Prices only from the sheet.** «Approximate» prices go as «from» or «free quote».
3. **A single call to action,** repeated: the WhatsApp button (`https://wa.me/<number>?text=<pre-filled message>`), at the top, in the middle, in the offer, at the close and floating. The button text names what happens when you tap it: «Get a quote on WhatsApp», not «Send».

## Step 1 · The 5 questions (one at a time)

1. Who are you speaking to? (one concrete person: «owners of small shops who fall behind on their paperwork»)
2. What problem do you solve for them, in the words that person uses when they call you?
3. What is the main service you want to sell with this page? (one; the others go in the FAQ)
4. What proof do you have? (years, real number of customers or jobs, testimonials with permission, photos of jobs)
5. What guarantee or commitment do you give? (from the sheet: refund, free revision, «if you're not happy…»)

The rest comes from the sheet: name, city, hours, prices, payment methods, FAQ, WhatsApp, email, tone.

## Step 2 · Write the page

Copy `landing/plantilla.html` to `trabajos/landing/index.html` and replace **all** the `{{campos}}`. Guide per block:

| Block | What goes in | Rule |
|---|---|---|
| B1 Promise | `titulo_promesa`: concrete result + for whom + how or how fast («Your books up to date, without you having to think about them»). `subtitulo`: one clarifying sentence. `etiqueta_arriba`: profession and area | No empty adjectives («the best»). It must make sense in 3 seconds |
| B2 Problem | 2 short paragraphs using the words from question 2. Told in general, never claiming something about the reader | No scaring: describe, do not threaten |
| B3 Solution | 3 steps: what the customer does, what you do, what they get | Simple verbs |
| B4 Proof | 3 **real** numbers (years, jobs, area) and up to 3 testimonials with first name and field, **with permission**. If there are none, `clase_testimonios` = `oculto` and `nota_prueba` = «Our first testimonials, coming soon» | Never made up |
| B5 Offer | The main service with 4 things it includes; `precio_texto` from the sheet («From USD X», «Free quote»); `condiciones_precio` (deposit, validity) | What it does not include goes in the FAQ |
| B6 Guarantee | The one from question 5, in 2 lines | Only if it is really honored |
| B7 About | Who you are, years, why you do this, in the first person, 4 lines | No made-up diploma |
| B8 Questions | The 5 from the sheet | Exactly as you answer them |
| B9 Close | Repeats the promise in other words + button + hours and area | |
| Colors | `color_marca` and `color_marca_oscuro`: if there is no brand, a sober blue or green (`#1f5fbf` / `#174a94`) | Never a loud red for a professional service |
| `link_whatsapp` | `https://wa.me/XXXXXXXXXXXX?text=Hi%2C%20I%20saw%20your%20page%20and%20I%27d%20like%20to%20ask%20about%20[service]` (the number from the sheet, digits only with country code; the text encoded) | The pre-filled text tells you they came from the page |
| `pie_legal` | Name, city and, if the country requires it, license or tax details | Without cookies, no notice is needed |

Register: the one from the sheet, **only one across the whole page.** In English, choose one spelling (US or UK) and one tone (formal or friendly) and keep it.

## Step 3 · Look and correct

1. Run `python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md`. Fix until it says PASS.
2. Show the owner the text of each block, numbered B1 to B9 (not the HTML). If you can capture the page at phone width (390 px), better: one image per block.
3. Feedback comes by number («B2 shorter»). Apply it, run the reviewer again and show only what changed.

## Step 4 · The reviewer who did not write it

Before publishing, launch the `revisor-de-landing` subagent with the HTML, the sheet and the criteria list from `evaluar-landing`. It is only published with **PASS**. If it says FAIL, fix it and run the whole review again.

## Step 5 · Publish

Explain `landing/publicar.md` option 1 (Netlify Drop) in 4 lines, or option 2 if they already use GitHub. **Publishing is the owner's job** (they drag the folder) unless they ask you to make the commit in their GitHub Pages repository, with their explicit OK.

## Changes and translations

- «Change X» → edit only that, run the reviewer and tell them to drag the folder again. Save the previous version in `archivo/landing-YYYY-MM-DD.html`.
- «Translate it into [language]» → copy to `trabajos/landing/<idioma>/index.html`, translate **everything** (also `<title>`, the pre-filled WhatsApp text and the questions), adapt currency and expressions, and run the result through the `traductor-nativo`. No word from the original language left in view.
- «Why isn't anyone messaging me?» → before redoing the page, check whether the bottleneck is somewhere else: are people arriving (visits)? Is the offer clear? Is the price in line with the market? Changing the page without data is wasted time. Suggest only one thing to test at a time.

## What it does not do

- It does not make up social proof or urgency. It does not use prices outside the sheet. It does not publish on its own. It does not add pixels or analytics unless asked.
