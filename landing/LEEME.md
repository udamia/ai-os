# Your sales page, built with AI in one afternoon

A single page that explains what you do, for whom, why to trust you and how to contact you. No coding: your assistant fills it in from your business sheet, you look at it on your phone, and you publish it for free by dragging a folder.

## What's here

| File | What it is |
|---|---|
| `plantilla.html` | The empty page, with the sales structure that works: promise, pain, solution, proof, offer, guarantee, button. The assistant replaces the `{{fields}}` |
| `publicar.md` | How to upload it for free, step by step, with three options |
| `../herramientas/revisar_landing.py` | The check before publishing: that no field is left unfilled, that the buttons lead somewhere, that the WhatsApp link is written correctly |

## The 4 steps

### 1 · Ask for it (10 minutes)

In your assistant: **«Build my sales page»** (`landing-de-venta` Skill). It will ask you 5 questions (who you are talking to, what problem you solve for them, the main service you want to sell, what proof you have, what guarantee you give) and it will write the page in `trabajos/landing/index.html` with your details from the business sheet.

### 2 · Look at it on your phone (10 minutes)

The assistant leaves you screenshots of each section. If you want to see it «for real»: open `trabajos/landing/index.html` with a double click on your computer, or publish it as a draft (step 4 with Netlify Drop takes 1 minute) and open it from your phone. Almost all your clients will see it on a phone: judge it there.

Tell it what to change by block number: «B2 shorter», «B5 remove the second testimonial». Repeat until you like it.

### 3 · Have someone who didn't write it review it (5 minutes)

«Run the reviewer on the landing» → the `revisor-de-landing` subagent runs `herramientas/revisar_landing.py` and looks at it with judgment: a clear promise, nothing made up, a single action button, prices only from the business sheet. It returns PASS or FAIL with the list. It is published only with PASS.

### 4 · Publish it for free (10 minutes)

`publicar.md`. The easiest: **Netlify Drop**, you drag the folder and you have a public address with a padlock (https) in one minute. Later, if you want, your own domain.

## What the page has and what it doesn't

**It has:** a headline that promises something specific, the problem you solve in your clients' words, how you solve it in 3 steps, proof (real testimonials with permission, work done, years, number of clients if it's real), the offer (what it includes, starting price or «free quote»), the guarantee or commitment, frequent questions from your business sheet and **a button to your WhatsApp** repeated at the top, in the middle and at the end.

**It doesn't have:** fake counters, «only 3 spots left», made-up testimonials, logos of media you never appeared in, prices that are not in the business sheet, promises of results you can't keep. If you don't have testimonials yet, the section says «What people who already worked with me say» with a space for the first three, and it stays hidden in the meantime.

## The videos for each step (recorded later)

- 📹 **«Ask for your page»** (45 s): the conversation with the assistant, the 5 questions, the file that appears. *[placeholder]*
- 📹 **«Look at it and fix it by blocks»** (45 s): opening the HTML, the view on the phone, «B3 shorter». *[placeholder]*
- 📹 **«Publish it in one minute»** (60 s): Netlify Drop, dragging the folder, the link, testing it on the phone. *[placeholder]*
- 📹 **«Your own domain»** (60 s): buying the domain, the two DNS records, waiting. *[placeholder]*

## Once it's working

- Each change: «change the price of X on the landing» → the assistant edits the HTML, runs the reviewer and tells you to drag the folder again (or does it by itself if you use GitHub Pages with the repository).
- To know if it works: how many people wrote to you on WhatsApp saying «I saw your page». Add it to `clientes-privado/seguimiento.csv` with the note «landing». After a month, ask «how many came from the page?».
- Ads: a page like this is what you need before paying for advertising. Before running ads, ask the assistant «review the landing for ads» (`evaluar-landing` Skill): it checks what ad platforms reject.
