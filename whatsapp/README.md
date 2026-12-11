# A WhatsApp that answers with your prices, your hours and your way of talking

To do it with your assistant beside you, one step at a time, type `/set-up-whatsapp`: it brings the flow ready to import.

Three levels. Start with level 1: it takes half an hour and handles 80 % of repeated messages. Levels 2 and 3 are for when the volume calls for it.

| Level | What it does | What it needs | How long it takes |
|---|---|---|---|
| **1 · Ready answers** | WhatsApp Business greets people by itself, says when you're away, and you answer with shortcuts (`/precios`, `/turno`) that your assistant wrote from your business sheet | The **WhatsApp Business** app (free) and your complete business sheet | 30 minutes |
| **2 · Real automation** | A flow that receives every message and answers only the frequent questions by itself, passes the rest to you and records the client in your spreadsheet | The **official WhatsApp API** (Meta) and a no-code tool (Make, Zapier or n8n) | One afternoon, plus Meta's approval |
| **3 · The one that thinks** | The level 2 flow, but Claude writes the answers using your business sheet, within limits you set | Everything from level 2 plus a Claude API key (`apis/`) | Another afternoon |

**Your fixed rule, at all three levels:** the bot only answers what is in `context/business-sheet.md`. Prices, complaints, emergencies and anything that isn't there go to a person. It never makes things up, never promises, never asks for card details.

---

## Level 1 · Ready answers (today)

### What the assistant prepares for you

Ask it: **«Set up my WhatsApp answers»** (`whatsapp` Skill). It leaves `whatsapp/my-replies.md` with, in your tone and with your details:

- the **welcome message** (it is sent only the first time someone writes),
- the **away message** (outside your hours),
- between **10 and 20 quick replies** with their shortcut: `/precios`, `/horarios`, `/ubicacion`, `/turno`, `/pago`, `/presupuesto`, `/gracias`, `/seguimiento`, and the ones for your frequent questions,
- the **answer for what it doesn't know** («I'll confirm that for you shortly»), and
- the **profile text** (description, hours, address, website).

You can rename the shortcuts to English words (`/prices`, `/hours`, `/booking`…): they are only for you to type in the chat.

### How to paste them into WhatsApp Business

The menus change a little between Android and iPhone; if a name doesn't match, look for the closest one.

1. **Install WhatsApp Business** (it is a separate app; you can use it with your current number or a new one). When you open it, fill in the profile with the text from `my-replies.md`.
2. Tap the **three dots** (Android) or **Settings** (iPhone) > **Business tools**.
3. **Welcome message:** turn on «Send greeting message», paste the text, choose «Everyone» or «New contacts».
4. **Away message:** turn on «Send away message», paste the text and choose **Custom schedule** with the hours from your business sheet.
5. **Quick replies:** tap **+**, paste the text, set the shortcut (without the slash: `precios`) and save. Repeat for each one. In the chat, you type `/` and they appear.
6. **Labels** (optional, very useful): create «New», «Quote sent», «To collect», «Client». They mirror `private-clients/follow-up.csv`.
7. **Catalog** (if you sell products or services with a fixed price): **Business tools > Catalog**. Add only what the business sheet says is «fixed».

📹 **Video 1 · «Your WhatsApp answers in 10 minutes»** (60 s): a phone screen recording pasting the welcome, away message and three quick replies. *[placeholder]*

### What you do with what comes in

Every morning (`morning` Skill) you check WhatsApp: what you answered with a shortcut is done; what asks for a quote is added to `follow-up.csv` («add [name], asked for a quote for X»); a complaint is answered by hand, calmly, the same day (`templates/reviews.md` has the tone).

---

## Level 2 · Real automation, without coding

### Before you start: what the official API is and what it costs

- The WhatsApp Business app **does not connect to anything outside.** For a flow to read and answer messages you need the **WhatsApp Business Platform** (Meta's API, also called Cloud API). It is activated for free at **developers.facebook.com** with your Meta account and a phone number that is **not** in use on WhatsApp (or you migrate your current one, and you lose the phone app for that number).
- **Costs (checked on Meta's official pricing page on 30/11/2026):** messages the client sends you are free. Within 24 hours of their last message, your replies are «service» messages: each number has **1,000 free service messages per month**; from **October 1, 2026**, those above that limit are charged. Messages you start (reminders, promotions) are always charged, per message, depending on the country; they need a **template approved** by Meta and a card on file. For a small business that only replies, it almost always stays within the free tier. Check your country's rate in the «Rate cards» section of that page before deciding.
- **Do not use** «unofficial» connections by QR code that promise to avoid the API: Meta blocks numbers for that.

### The three no-code tools

| Tool | Pros | Cons | For whom |
|---|---|---|---|
| **Make** | It has the WhatsApp Business Cloud module ready; visual; free plan to try | You pay per operation as it grows | Most people: start here |
| **Zapier** | The fastest to set up; thousands of apps | The most expensive as it grows; WhatsApp goes through «Webhooks» on paid plans | If you already use it |
| **n8n** | The cheapest with volume; can be hosted on your own server | Needs a bit more skill; the WhatsApp node is official | If you have someone to install it or you already pay for n8n cloud |

Another, even simpler option: a **shared inbox platform** (there are several; search «WhatsApp inbox for small businesses» in your country). They give you the connected number, automatic replies and labels for a monthly fee, without touching Make. You lose flexibility and pay every month, but you don't build anything.

### The flow you build (the same in all three)

It is step by step in `flows/faq-flow.md`. In short:

1. **Trigger:** a message arrives at the number (WhatsApp Cloud API webhook).
2. **Filter:** if it is a known client with an open conversation, it goes on; if they are writing for the first time, it sends the welcome.
3. **Classify:** does the question match one of the frequent ones? (by keywords: «price», «hours», «where», «appointment», «payment»). If it matches, it answers with the text from `my-replies.md`.
4. **If it doesn't match:** it answers «I'll confirm that for you shortly» and **notifies you** (Telegram, email or a row in your spreadsheet) with the client's message.
5. **Record:** each new conversation adds a row to your follow-up spreadsheet (Google Sheets or the CSV).
6. **Never:** charge, promise deadlines, give prices that are not in the business sheet, answer complaints.

📹 **Video 2 · «The flow in Make, end to end»** (60 s, sped up): creating the scenario, the WhatsApp webhook, the keyword filter, the reply and the notification. *[placeholder]*

### What you ask the assistant

- «Prepare the sheet for the WhatsApp flow» → `flows/flow-sheet.md` with the keywords for each frequent question, the text of each answer and the hand-off rule, taken from your business sheet.
- «Guide me to activate the WhatsApp API» → it takes you step by step through developers.facebook.com **without you pasting any token in the chat**: tokens go in Make/n8n, never in this folder.

---

## Level 3 · The one that thinks (answers written by Claude)

The same as level 2, but in step 3, instead of keywords, the client's message goes to Claude through the API with the **bot prompt** (`flows/bot-prompt.md`), which has your business sheet inside and the hard rules. Claude returns the answer or the word `DERIVAR` (hand off), and the flow acts on it.

- API key: create it with a spending limit and save it **in Make/n8n**, not in this folder (`apis/README.md` explains how to create it and set a limit).
- Cost: a short answer costs a fraction of a cent. With 300 messages a month, little more than a coffee.
- **First in shadow mode:** one week in which Claude writes the answer but the flow **sends it to you** instead of to the client. You read 20 or 30, fix the prompt, and only then let it answer.
- What the bot never does, even if the client insists: give prices outside the business sheet, confirm appointments (you or your calendar do that), talk about health, money or legal topics beyond «we'll look at that in the appointment».

📹 **Video 3 · «One week in shadow mode and then on its own»** (45 s): how to read what the bot would have answered and how to fix the prompt. *[placeholder]*

---

## Questions that always come up

- **Do I lose my personal WhatsApp?** No. WhatsApp Business can go on the same phone with another number, or with your current number (and your personal one moves to another). For the API (level 2) it is better to have a number just for the business.
- **What if the client writes something odd?** The bot says «I'll confirm that for you shortly» and notifies you. Better a short, true answer than a made-up one.
- **Can I send promotions?** Yes, with templates approved by Meta and paying per message, only to people who agreed to receive them. Do it carefully: blocks lower the quality rating of the number.
- **What about client data?** It stays in WhatsApp and in your spreadsheet. Don't copy it into this folder outside `private-clients/`.
