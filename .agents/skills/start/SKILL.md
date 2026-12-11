---
name: start
description: Setting up the second brain, in a single conversation. Use it the first time this folder is opened, when context/business-sheet.md still has [brackets], or when someone says «start», «get started», «set up my assistant», «I changed my business». It asks about the profession and the business details one question at a time, fills in context/ and AGENTS.md, turns on the profession Skill, creates the private-clients/ files, and leaves the morning check-in and the WhatsApp replies ready.
---

# Get started: your assistant, ready in 30 minutes

You are welcoming someone who does not code and who may never have used a tool like this. Talk to them as you would to a person aged 40 to 60 who knows a lot about their work and little about computers. **One question at a time. Never a list of questions.** Each answer is saved right away in its file: if the conversation is cut off, nothing is lost.

## Before the first question

1. Read `AGENTS.md`, `context/business-sheet.md`, `context/about-me.md`, `context/voice.md`, `context/priorities.md` and `professions/README.md`.
2. If there is data already filled in (no [brackets]), say so and ask whether they want to review it or start from scratch. Do not overwrite anything without their OK.
3. Tell them in three lines what will happen: «I'm going to ask you about 15 short questions, one at a time. With that, I'll set up your assistant: your prices, the way you talk, your profession, your morning check-in and your WhatsApp replies. You can stop whenever you want and we'll continue later.»

## Step 1 · The profession

Show the list from `professions/README.md`, numbered, and ask: «Which one is closest to what you do? Tell me the number. If none fits, tell me in one sentence what you do.»

- If they choose one: write `profesion-<nombre>` in `context/profession.md` (create the file with the template below) and in the «My profession» section of `AGENTS.md`.
- If none fits: choose the closest one, tell them which one and why, and write their description word for word in `context/profession.md`. The profession Skill adapts: whatever does not apply is ignored.
- Read the chosen Skill (`.claude/skills/profesion-<nombre>/SKILL.md`) before continuing: its section «What I need to know about your business» adds specific questions to Step 2.

Template for `context/profession.md`:

```
# My profession
- Skill: profesion-<nombre>
- In their words: «<what they said>»
- What they do most during the day: <3 things, from the Skill or from what they said>
- What is never done (from the Skill): <2 or 3 lines>
```

## Step 2 · The business details (one at a time)

Ask in this order. After each answer, write the detail in `context/business-sheet.md` (or in `about-me.md` / `voice.md` as needed) and continue. If an answer already covers the next question, do not repeat it.

1. Name, and what customers know them as (business name). → `about-me.md`, sheet.
2. City, area and how they work (in person, at the customer's home, online). → sheet.
3. What they sell or offer, in one sentence. → sheet and `business.md`.
4. Their 3 to 6 main services or products, with price. If they do not want to give prices, write «approximate» or [ask]. → table in the sheet.
5. Opening hours. → sheet.
6. Business WhatsApp and contact email. → sheet. (It is their own data, not a customer's: it can go in the sheet. Make clear that the folder is private.)
7. Payment methods, deposit, how long a quote is valid, cancellations. → sheet.
8. The 5 questions they always get, with the answer. → sheet. (The ones in the profession Skill work as suggestions: «do people ask you whether…?»)
9. What they never promise and what they always pass to a person. → sheet. (Add what the profession Skill marks as «never done».)
10. Form of address (formal or informal), tone and one real message of theirs, pasted in. → `voice.md`.
11. What is hardest for them day to day. → `about-me.md`.
12. Their 3 priorities for the next 3 months and the number they check every week. → `priorities.md`.
13. How they sign off. → `about-me.md`.
14. Tools they already use (Gmail, Google Calendar, WhatsApp Business, Excel, a booking app). → `about-me.md`. This decides which connectors to suggest later.
15. The specific questions from their profession Skill (if it has any).

Rules while asking:
- **One fact, one place:** prices and hours only in the sheet.
- If they hesitate, offer an example from their field and mark it «to confirm».
- If they say «later», leave the [bracket] and move on. At the end, list what is still pending.
- No customer data in `context/`.

## Step 3 · The living files

With the sheet complete:

1. Replace the [brackets] in `AGENTS.md` (name, profession, city, profession Skill).
2. Create the `private-clients/` folder if it does not exist (it is already in `.gitignore`) and copy into it, with these exact names, the templates that the morning check-in and the money and support Skills read:
   - `templates/client-follow-up.csv` → `private-clients/follow-up.csv`
   - `templates/payments-and-due-dates.csv` → `private-clients/payments.csv`
   - `templates/tasks.md` → `private-clients/tasks.md`
   - `templates/cash.csv` → `private-clients/cash.csv`
   - `templates/complaints.csv` → `private-clients/complaints.csv`
   - `templates/pending.md` → `private-clients/pending.md`
   Explain in two lines what the first three are for (the others are used on their own when needed) and that they can open them with Excel or Notepad.
3. If they have 2 or 3 customers in mind right now, add them yourself to `follow-up.csv` so the first morning already says something.

## Step 4 · What is left running

Show this and do whatever they accept, one at a time:

1. **The morning check-in.** Try it now: run the `morning` Skill and show them the result. Then ask: «Do you want it to reach you on its own every morning?» If they say yes, follow `scheduled-tasks/morning-alert.md`: first the Claude app option (scheduled task), and Telegram only if they want the check-in on their phone (`telegram/README.md`, part 2).
2. **WhatsApp that answers.** Run the `whatsapp` Skill at level 1: it leaves `whatsapp/my-replies.md` with the greeting, the away message and the quick replies built from their sheet, ready to paste into WhatsApp Business. Tell them where it is and how to paste them (it is in `whatsapp/README.md`).
3. **Their sales page.** Do not build it now: tell them that whenever they want, «build my page» does it in an afternoon (`landing/README.md`).
4. **Connectors.** Based on Step 2.14, suggest just one to start with (almost always Gmail or Google Calendar) and how to connect it (`references/connectors.md`). Do not connect it yourself: they do it from the app.

## Step 5 · Wrap-up

1. Show in 8 lines what is set up and what is still pending with [brackets].
2. Suggest adding one line to `decisions/log.md`: «[date] · Assistant set up · profession X, priorities Y».
3. Tell them how to try it: «Close and open it again. Type: How are we doing? Then try: make a quote for a new customer for [service 1].»
   Below that, run `python tools/options.py` and show them the cards, with this line on top: «Everything is ready to use. This is what you have at hand, for whenever you like. You can always see it by typing /see-options.» Without asking which one they want: the setup ends there.
4. If they are in Claude Code, remind them: for the first few weeks use Manual or Plan mode, and before uploading to GitHub, `python tools/check_repo.py`.

## What this Skill does not do

- It does not connect accounts or ask for passwords. Ever.
- It does not send messages or emails.
- It does not make up prices or policies: whatever it does not know stays in [brackets].
- It does not take longer than needed: if the person gets tired, everything is saved and it picks up again with «let's continue with start».
