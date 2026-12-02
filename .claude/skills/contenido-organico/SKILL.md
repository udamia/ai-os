---
name: contenido-organico
description: Builds the business's social media posts (save-worthy single images, carousels, short videos, WhatsApp statuses) and has them scored by someone who did not make them, with a fixed bar: 3 filters and 5 criteria from 0 to 2; a piece goes out with 7 or more and no 0. Use it when someone says «build this week's content», «a carousel about X», «a save-worthy image», «does it pass the bar?», «score this piece», «today's organic post». It proposes; the owner publishes. Quality before frequency.
---

# Organic content with the bar

«We don't want to make content just to make content, and have it be bad.» Each week, what goes out is put together, and only what reaches the bar passes. If there is no good piece, nothing is published that day and the reason is noted.

## How to use it

- «build this week's content» → the grid from `plantillas/contenido-semanal.md` with the full texts, in `trabajos/contenido/semana-<fecha>.md`.
- «a carousel / an image / a video about X» → one piece, scored.
- «score this piece» → the bar, by the `auditor-de-contenido`.
- «how did it do» → the measurement (§6).

## Non-negotiable

- The owner publishes (or their scheduling tool), with the piece and the texts ready. This Skill does not publish.
- Customer questions are used as ideas, never with the name, face or screenshot of the person who wrote.
- A single register, the one from the sheet.
- Never the price, unless the sheet marks it as «fixed» and the owner asks for it.
- Nothing the profession forbids (medical, legal or financial advice as if it were a consultation): what is taught carries its disclaimer when needed.
- What is published is not redone, not re-uploaded and not deleted.
- The bar never drops to keep up the pace.

## Before starting

- `contexto/ficha-del-negocio.md`, `contexto/voz.md`, `contexto/negocio.md` (who you are speaking to).
- What already worked: your own pieces that got the most saves or shares (ask the owner or read `trabajos/contenido/registro.csv`), the questions that keep coming up on WhatsApp (without names), a finished job shown with permission.
- The clock: the time your audience is online (on Instagram, Insights > Audience). If you do not know, between 7 and 10 p.m. in your time zone.

## The week, step by step

1. **Plan:** 3 pieces that teach or show, 1 that sells gently (a service, with the «message me» button). Fewer if there is no good material.
2. **Idea with evidence:** each piece comes from something that happened: a repeated question, a before and after, a mistake you often see, a change this month (prices, season, a regulation). No evidence, no piece.
3. **Script and copy** in the brand's voice: text for the post, alt text for each image (for people who cannot see it), up to 5 hashtags on the topic. Videos: the template from `viralidad`, the script from `guiones-y-copys`.
4. **Produce:** single images and carousels with a simple design tool (your assistant gives you the text per slide and the color palette); your own photos before generated ones; if you generate an image, check it at full size before using it.
5. **Audit:** the `auditor-de-contenido` scores it with the bar below, one line of reason per criterion. Whoever made it never scores it.
6. **Propose:** what passes, with its score, its posting time and the texts to paste. What does not pass is noted with the reason and does not go out.
7. **Publish:** the owner, at the posting time.

## The quality bar

**Filters (if one fails, it does not go out, even with 7 points):**
- **A · Original:** made by us for this account. Nothing from others as is (stock photos or other people's clips), no watermarks, not repeated from another account.
- **B · Your rules:** the ones in «Non-negotiable»; anything made with AI, disclosed; health, money and legal topics with a disclaimer; no customer data.
- **C · No shortcuts:** no «comment X and I'll send it», «tag a friend», giveaways (a genuine question is fine). A title that delivers. No made-up numbers: what it teaches, verified. «Link in bio» only if the bio has a link.

**Points, from 0 to 2:**
- **Hook:** the first slide or the first second stops the thumb and makes sense on its own. 0 if it starts with a logo or an introduction.
- **Value:** someone in the audience would save it or send it to someone else. 2 if it teaches something concrete the account has not said in 14 days.
- **Evidence:** it comes from something that already worked. Your own and fresh, 2; from outside, 1; a loose idea, 0.
- **Fit:** it speaks to the audience in the sheet, with the account's look and a gentle step (follow, save, message). 0 if it is a disguised ad.
- **Finish:** sharp, no spelling mistakes, text readable on a phone, video shots of up to 2 s, even audio.

**It goes out with the 3 filters and 7 or more, with no 0.** With 7 or 8, it goes out; with 9 or 10, the format is a candidate to repeat.

## The auditor (base prompt for the subagent)

> You are the content auditor for [brand]. You did not make this piece. Using «The quality bar» in `.claude/skills/contenido-organico/SKILL.md`: (1) say whether it passes each filter A, B and C, with the reason in one line; (2) score Hook, Value, Evidence, Fit and Finish from 0 to 2, with one line each; (3) total, verdict (goes out / does not go out) and the concrete fix that would raise it. No softening: if a criterion is 0, it is 0.

Output: `piece · filters A/B/C · H/V/E/Fi/F · total · verdict · fix`. It is saved in `trabajos/contenido/registro.csv` (date, network, format, topic, score, went out yes/no, result at 72 h).

## Pace

- Up to 1 piece per day per account. Start: 3 per week.
- Two weeks to go up and two to go down: if for 2 weeks in a row half or more of what was published beat your median, go daily; if for 2 weeks in a row it stayed below, drop to 2 per week.
- **Recharge:** two weeks with nothing passing the bar → one week without producing: only look at what works (yours and from accounts you admire) and gather material.

## What goes in each type

- **Save-worthy image:** a map, a list, a formula; 1080×1350; title on top, 5 to 7 items, small logo.
- **Carousel:** 5 to 10 slides 4:5; the first is the hook, the last is the gentle step.
- **Short video:** 15 to 45 s, the template from `viralidad`, always with subtitles.
- **WhatsApp statuses:** the cheapest format and the one your customers see most: a photo of a job, a frequent question answered, special opening hours.

## Measurement

- Screenshots of the metrics at 24 h and 72 h. The 72 h one decides.
- Your bar is the median of your pieces from the previous month, frozen on day 1.
- Photos and carousels win if they beat the median in 2 of 4: shares per reach, saves per reach, profile visits, followers gained. Videos, in 2 of 3: shares, saves, average watch time.
- A format that wins 3 times becomes your own template. One that loses 3 times in a row is archived.
- Every month, with 10 pieces or more, recalibrate: if the 7s perform like the 9s, change the weight of the criterion that does not predict.
