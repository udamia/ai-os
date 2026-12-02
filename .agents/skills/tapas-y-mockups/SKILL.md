---
name: tapas-y-mockups
description: Covers for guides, bonuses and digital products, the square mockup of the product or bundle, the «everything you get inside» infographic and the cover in another language, made with an AI image tool from an approved style, one sample first and with a numbered sheet for approval. Use it when someone says «make the cover», «the bundle mockup», «redo the mockups with the same look», «the everything-inside image», «translate the cover into [language]».
---

# Covers and mockups

A cover sells before anyone reads a single line. This Skill starts from an approved style and builds the whole family from it (bonuses, bundle, infographic, languages), with a sample first and a numbered sheet to approve everything together.

## Step 0 · Read what already exists

- The approved style: `trabajos/<producto>/marca/estilo.txt` (palette, fonts, mockup, logo, what is forbidden). If it does not exist, build it first (below, «The style file»).
- The main cover, the real logo and, if it is a store that already sells, the live mockups as reference.
- **Measure before asking** if the image goes into a place that is already built: at what size it is shown, what palette surrounds it, where it falls when scrolling on a phone. Without that, you are asking based on a guess.

## The style file (once per product)

`marca/estilo.txt`: mockup format (square 1:1 with the book upright, whole and with breathing room), palette (3 colors with their codes), fonts (one for headings, one for text), logo treatment (the real image attached and described in words, because the AI makes up letters if it only sees the image), recurring visual element, and what is forbidden: little white cards with icons («looks AI-made»), «best seller», numbers, prices, other brands' logos, recognizable faces, watermarks, bills and money signs if the topic is money.

It is built at stop P3 of `ebook-de-cero`: one image with 3 options A, B, C and one line per option. One is chosen. **Every later image starts from that file**, even if it is in another chat or on another day.

## Step 1 · The request for each piece

Each request to the image tool includes, in this order:

1. **Format:** «ONE single square 1:1 image», with the rectangular book upright (A4), whole and with breathing room. Never a collage. «Don't ask questions.»
2. **Family:** reference image = the main cover. «Make ANOTHER book from the SAME collection»: same mockup, fonts, hierarchy, logo and spine; change the big word, the subtitle, the palette and the visual element, **clearly different** from the main one.
3. **Exact texts, letter by letter,** in the market's language and register. The topic or destination is the biggest element and can be read in a phone thumbnail.
4. **The real logo** as an image and described in words.
5. **What is forbidden** from the style file.

**Each option based on a real reference** (a cover that sells in your field): take the structure and the mechanics, never its brand, its logo or its images.

## Step 2 · One sample first (🛑)

- Make **one** cover, check it and send it on its own. With the OK, the rest without stopping.
- If it is not liked, redo the design **within the approved style**, do not change style.
- If there are design doubts, 3 options on a single sheet. Never fewer than 3 when a comparison is asked for.

## Step 3 · Bundle mockups and infographic

- **Bundle:** the real covers as reference images. If the tool distorts or makes up covers, the safe route is to ask it only for the empty scene (studio, table) and paste the real covers with an image script (PIL/Pillow). Sober background; no neon.
- **«Everything you get inside»:** square, light background; at the top «THIS IS EVERYTHING YOU GET INSIDE» (INSIDE huge); the main product on a pedestal; numbered bonus cards with a mini preview; a strip of icons at the bottom. **The number in front is the total of the bundle**, counting bonuses. No made-up figures like «2,500+ customers». Testimonials only if real or labeled.

## Step 4 · Cover in another language

- First check whether it is already done.
- **Give the whole cover to the tool, with the exact texts in that language, and have it make it in the other language.** No text patches over the image.
- It is redone for real errors (misspelled word, duplicated letters, wrong logo), **not for an accent mark**. The fix: the generated cover as reference and a request to correct only that word.
- Local details are adapted (a tool that does not exist there is replaced by the one that does).

## Step 5 · Review, letter by letter

- Each piece at full size: title, subtitle, spine, logo, reflections (that is where ghost text appears).
- **Thumbnail check at 384 px wide:** the topic is read first; all text is judged there, not on the monitor.
- **Resolution:** at least twice the width at which it will be shown (phones are retina). A product card shown at 300 px needs 600 px or more.
- Palette within the style's color families; in serious fields, low-saturation accents.
- Typical errors: extra fingers, distorted text, made-up letters in the logo, made-up covers in the mockup, recognizable faces.
- **Covers are never patched by hand:** if one fails, ask for the whole thing again. The only exception: removing the footer the tool sometimes adds, by painting that corner with the background.
- Nothing incomplete is sent.

## Step 6 · Sheet and approval (🛑)

A numbered sheet with all the pieces (an image script builds it in a minute), with the reference next to it if it is the same family. The owner answers with the number: «OK», «redo 3 and 5».

## Step 7 · Save and upload

- Approved: to `trabajos/<producto>/productos/` **with a descriptive name** («mockup pack.png», «bono 2 - plantillas.png»), never the name the tool gives it (it gives away what it was made with). What is rejected goes to `descartados/`.
- Uploading to a store that already sells: with an explicit order, one at a time, only the image (title, price and file are not touched), and check from outside that the new one shows.

## Checklist

- [ ] Starts from the approved style; same family and different at the same time.
- [ ] 1:1 with the book upright, whole and with breathing room.
- [ ] Exact texts, in the market's language and register.
- [ ] Topic or destination the biggest element, readable at 384 px.
- [ ] Resolution 2× the display width.
- [ ] Every image opened and looked at before saying it is done.
- [ ] Real logo, no made-up letters.
- [ ] No price, no «best seller», no made-up figures, no little icon cards, no other brands' logos or recognizable faces.
- [ ] No cover patched by hand.
- [ ] Infographic with the bundle total.
- [ ] Descriptive name when saving.
