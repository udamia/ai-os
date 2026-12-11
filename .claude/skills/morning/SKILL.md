---
name: morning
description: The morning check-in, what you have to do today. Use it when someone says «how are we doing?», «what's on today», «let's get going», «the morning check-in», or when a scheduled task triggers it. It gathers payments and due dates, customer follow-ups, tasks, and if there are connectors, unanswered emails and today's calendar. It leaves the detail in work/ and, if set up, sends a short message to Telegram.
---

# The morning check-in

Goal: in 2 minutes you know what matters today, without opening five things. Urgent first. Nothing is sent to customers: it is only prepared.

## Step 1 · What is already in the folder (always)

Run:

```
python tools/morning_alert.py
```

(On Mac, `python3`.) It reads `private-clients/payments.csv`, `private-clients/follow-up.csv` and `private-clients/tasks.md`, and builds:

- 🔴 Overdue: payments with a past date and pending status.
- 🟡 Due today or tomorrow.
- 📞 Follow-ups with `fecha_proximo` today or earlier.
- ☐ Open tasks due this week.
- ⏰ Today's reminders, if they recorded any (`/set-up-reminders`).

If one of the three files is missing, the script says so: copy the template from `templates/` with the name it shows (it is in the `start` Skill, Step 3). Do not make up data to fill the gap.

## Step 2 · What comes from outside (only if there are connectors)

If Gmail or Google Calendar (or their equivalent) are connected in the session, add:

- **Emails from the last 24 h that need an answer** and do not have one: sender (name only), subject and what they ask for, in one line each. Mark [URGENT] if there is a date or anger. Do not open promotional emails.
- **Today's calendar:** time, with whom and what needs preparing (look up the latest emails with that person if needed).
- **WhatsApp messages:** they are not read from here. If you use WhatsApp Business, the `whatsapp/` folder has the replies ready; the check-in only reminds you to look.

If there are no connectors, do not mention it every day: just once, suggest connecting Gmail (`references/connectors.md`).

## Step 3 · The report

Fixed format, in the chat and saved in `work/morning-YYYY-MM-DD.md`:

```
☀️ Today, [day] [date]

First things first:
1. [the most urgent, with the next step on the same line]
2. ...
3. ...

💰 Payments: [N overdue · N due today] (detail below)
📞 Follow-ups: [N for today]
☐ Tasks: [N open this week]
📧 Unanswered emails: [N, or «no connector»]
📅 Calendar: [N appointments, the first at HH:MM]

Drafts ready for you to review: [N, in work/drafts/]
```

At the bottom, always, the line the script brings: «Type /see-options to see everything you can add.»

Below, the detail by block, one line per item. At most 25 lines in total: if there are more, group them («and 6 more payments under [amount]»).

## Step 4 · What you prepare without being asked

For the 3 most urgent items, leave the draft ready in `work/drafts/YYYY-MM-DD-<cliente>.md`:

- Overdue payment: a short, friendly payment reminder, with the amount and the payment method from the sheet (`templates/payments-and-due-dates.csv` has the sample text).
- Follow-up: the next-step message that `follow-up.csv` says.
- Urgent email: a short reply in your tone (`context/voice.md`).

Always a draft. Nothing is ever sent from here.

## Step 5 · The message to your phone (optional)

If the notification bot is set up (`telegram/README.md`, part 2), send the short summary, without customer names:

```
python tools/morning_alert.py --telegram
```

It sends only the counts and «the detail is in work/morning-<fecha>.md». If you want names on your phone, add `--con-nombres` (your decision: it stays in your Telegram).

## Rules

- Read only on emails, calendar and files. The only things written are the report and the drafts in `work/`.
- Customer data: read from `private-clients/` and kept there and in `work/`, which is also yours. Through Telegram, only counts unless you ask for `--con-nombres`.
- If a number does not add up (a payment that shows as both paid and overdue), say so; do not fix it on your own.
- If a scheduled task triggers it, do not ask questions: with whatever there is, the report still goes out and anything doubtful is marked «[check]».
