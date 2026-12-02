---
name: ebook-de-cero
description: Creates a guide, an ebook or a downloadable resource from start to finish, with stops for approval: brief, research, offer, table of contents, full text written by the assistant, look and cover, PDF, bonuses, sales page and delivery. Use it when someone says «make a guide about X», «I want to sell an ebook», «make the PDF for X», «let's continue with [guide]». It works for selling (a digital product) or for giving away (the lead magnet on your page).
---

# An ebook from scratch, with stops

The assistant writes all the text; an image tool draws the cover and the illustrations; a script builds the PDF. You approve at each stop. **One at a time first:** a sample, the OK, and only then the rest.

## Non-negotiable

- **No stop is skipped**, not even with «keep going without stopping». If you want to skip one, you say it with its code («skip P4»).
- **Only one open stop per book.** Each message repeats the book, the code and what is being approved.
- **All progress is kept in `trabajos/<libro>/estado.md`**: phase table with traffic lights, current decisions (at most 15 lines) and a log. That is what makes it possible to pick up again.
- **Nothing made up:** facts with sources, no buyer numbers, no fake testimonials. What the cover promises (number of pages, prompts, recipes) is counted in the final PDF.
- **One single gender form and one single register** per book.
- What is rejected is not deleted: it goes to `trabajos/<libro>/descartados/`.

## The route

| Step | 🛑 | What is sent | With what |
|---|---|---|---|
| Brief | P0 | 8 to 10 lines: topic, who it is for, promise, length, language, brand, to sell or to give away; up to 3 questions | `brief-angulo-oferta` Step 1 |
| Research | P1 | What exists on the topic (3 competitors, 3 real books, what readers praise and criticize), 2 or 3 names, the recommended angle | `investigacion-y-contenido` Step 1 and `brief-angulo-oferta` |
| Offer and table of contents | P2 | Table of contents in 10 to 15 lines, each bonus in one line, the mode (short test version or full book), the price if it is sold | `brief-angulo-oferta` Steps 4 and 5 |
| Content | P2B | The «megaprompt»: what the book sells and what it does not, what is forbidden, what is required, structure, how it is written | `investigacion-y-contenido` Step 3 |
| Text | PILOT | One full sample chapter in a simple PDF. With the OK, the rest without stopping | The assistant writes; subagents per chapter if it is long |
| Review | no stop | «I reviewed 12 chapters: 0 forbidden words, 0 register changes, 3 facts verified with sources» | Grep over the `.md` files + the `traductor-nativo` if it is another language |
| Palette and cover | P3 | A single image with 3 options A, B, C and one line per option; then the chosen cover with its small thumbnail (as it looks on a phone) | Image tool; `tapas-y-mockups` |
| PDF | PDF | The PDF (if it is under 50 MB) and a sheet with all pages as thumbnails | `herramientas/armar_pdf.md` (Markdown → HTML → PDF with the browser) |
| Bonuses | BONUS | Bonus 1 as a sample; with the OK, the rest | Same method, shorter |
| Sales page | L | If it is sold: `landing-de-venta` | |
| Delivery | FINAL | Where the final file is, how the customer receives it, the link tested while logged out | `herramientas/entrega.md` |

## How the text is written

- **One `.md` per chapter** in `trabajos/<libro>/texto/`, with the megaprompt next to it. Each page or section works on its own; one idea per section.
- **Register:** the one from the sheet or the one for the market (for example US, UK or international English). Never mixed.
- **What is verified, with source and date.** Third-party tools, apps, plans and prices change: check them on the official site the day you write and note the date. What expires in months is not taught.
- **No prices or amounts with currency** inside the book (they get old), unless the book is about that.
- **Forbidden:** whatever the megaprompt forbids (in health, money or body topics: cures, weight loss figures, guaranteed timeframes). **Required:** the disclaimer wherever the megaprompt asks for it.
- **Each chapter is checked against the megaprompt** before the PDF: Grep for the forbidden words, for the other register, for the promised numbers.

## The PDF (without a designer)

1. Markdown → HTML with a CSS for the book (readable font, 11 to 12 points, wide margins, headings in the palette, boxes for prompts or tips).
2. HTML → PDF with the browser in headless mode (`chrome --headless --print-to-pdf`), with the cover as a full-bleed first page.
3. Table of contents with page numbers and bookmarks. Page numbers added when building, never «burned» into an image.
4. Check: that the PDF opens, that every chapter is there, that the total number of pages and prompts matches what the cover says.

`herramientas/armar_pdf.md` has the step-by-step and the base CSS so the assistant can write the script in your folder (about 60 lines of Python using what your computer already has plus the browser).

## If it is a giveaway (lead magnet)

The same route, shorter: 10 to 20 pages, a single topic, a single result («the list of 7 things to check before…»). P0, P2, PILOT, P3, PDF, FINAL. Delivery: the PDF link behind a form that asks for the email (your email tool does this) or directly through WhatsApp.

## Timeframes to mention up front

- A guide of about 60 pages of text, with cover and PDF: one day of the assistant's work if the answers come quickly.
- With an illustration per page: 2 or 3 days and hundreds of images (each one checked at full size).
- The bottleneck is waiting at the stops, not production: short cards, one decision per message.

## Picking up again

«let's continue with [book]» → read `estado.md`, bring the table up to date and send the card: what is done, which stop is open, what is needed.
