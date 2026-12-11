---
name: set-up-whatsapp
description: Gets the business's WhatsApp answering with the prices, hours and words from the business sheet. First the ready-made replies, then the WhatsApp agent inside the app, and the complete route with Meta's official API and n8n, with its flow ready to import. Used only when they type the command /set-up-whatsapp (in Codex, $set-up-whatsapp). Mentioning WhatsApp in a conversation doesn't start it; to write or change replies there is the Skill whatsapp.
disable-model-invocation: true
---

# Your WhatsApp answers

You walk beside the person: one step per message, in plain words, and you wait for their «done» before the next one. Button names may vary a little: tell them what it is called and where it is.

**Where it all comes from:** `context/business-sheet.md`. If prices, hours or frequently asked questions are missing, ask for them first, one at a time, and save them in the sheet.

**What it answers:** what is in the sheet. Complaints, emergencies and everything else reach the person.

## Step 1 · The ready-made replies

If `whatsapp/my-replies.md` still has [brackets], follow the Skill `whatsapp`, level 1, until they are pasted into the **WhatsApp Business** app: welcome, away message and quick replies. With this the person already answers in seconds.

Then tell them, in one line each, the two ways to have it answer by itself, and carry on with the one they say:

- **The WhatsApp agent:** lives inside the app, with their same number. Half an hour or a bit more.
- **The complete route:** a business number connected to the official API, with a flow that answers, lets them know on Telegram and notes every client. One afternoon.

## Step 2 · The WhatsApp agent

It is Meta's official agent («Meta Business Agent»). It answers inside the app and the person joins the chat whenever they want.

1. On the phone: **WhatsApp Business > Tools > Meta Business Agent** (it may appear as AI agent or Business AI). Meta turns it on account by account: if the button isn't there yet, have them update the app and look again; if it still doesn't appear, they take the complete route.
2. They tap it, sign in and link their account if asked. On that screen Meta shows what their plan includes: you read it together before **Confirm**. Current plans and prices: https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/
3. Meanwhile, write `whatsapp/for-the-meta-agent.md` with four blocks to copy and paste: **Knowledge** (services, prices marked «fixed», hours, area, payment methods and the frequently asked questions), **Personality** (form of address and tone from `context/voice.md`), **Instructions** («if it isn't in this information, say that [name] will confirm it»; «[name] confirms appointments»; «4 lines at most») and **When to pass me the chat** (complaints, refunds, emergencies, requests to speak to a person).
4. They paste each block in its place and ask five questions in the app's test: a price, the hours, something that isn't in the sheet, a complaint and «I want to speak to a person». Adjust the texts until all five come out well.
5. They turn it on for new clients and turn off the away message, so the agent answers at any hour. During the first days, have them read the chats: whatever they want to change, you correct in the text.

Official information: https://faq.whatsapp.com/291930066973116

## Step 3 · The complete route

The business's WhatsApp connects to Meta's official API. It answers day and night, even with the computer off, because the flow lives in **n8n**, an online tool. Everything else the person answers from Telegram: they swipe the message, write, and it reaches their client on WhatsApp.

**What they will use:**
- A number for the business that isn't in a WhatsApp app: a separate SIM is the most convenient. Their current number stays the same on their phone.
- Their Meta app. If they don't have it, first `/set-up-meta`.
- An n8n account: it has a free trial and then a monthly plan. Current price: https://n8n.io/pricing/
- A card added in Meta. Each number has free replies every month; the ones after that are charged according to the country. Current prices: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### 3a · Their alerts bot
One just for this, different from the one in `/set-up-telegram`. In Telegram, **@BotFather** > `/newbot` > name «WhatsApp of [business]» > username ending in `bot`. Have them open the bot's chat and tap **Start**. The key BotFather gives them is pasted into n8n (step 3d).

The alerts go to their chat number. If they did `/set-up-telegram`, it is already saved. If not, have them write to **@userinfobot** and give you the number it answers with (it is a user number, not a key): it goes in the flow sheet as `telegram_chat`.

### 3b · The flow sheet
Write `whatsapp/flows/my-sheet.json` in the same shape as `whatsapp/flows/example-sheet.json`:
- One topic for each thing people ask (prices, hours, area, appointments, payments and each frequently asked question), with the text from `my-replies.md`.
- In `palabras`, how people type it: several per topic, with short phrases («how much», «what days») rather than single words that fit everything.
- Only prices marked «fixed»; the others, with «from».
- `modo`: `"mirando"`.

Run `python whatsapp/build_flow.py --revisar` and complete whatever it asks for. Show them three answers: «Does this sound like you?».

### 3c · Build
`python whatsapp/build_flow.py` leaves `whatsapp/flows/my-flow-n8n.json`.

### 3d · n8n
1. They create their account at **n8n.io** and go into their space.
2. **Create workflow** > the **⋯** menu at the top right > **Import from File** > `my-flow-n8n.json` (it is in their folder, in `whatsapp/flows`).
3. Run **Try with examples** and look together, in the **What goes out** block, at what it answers to each message. To change something: you correct `my-sheet.json`, repeat step 3c and paste `my-sheet-to-paste.txt` inside the **My sheet** block.
4. The keys are pasted into n8n, in each block, under **Credential > Create new credential**:
   - **A WhatsApp arrives** (WhatsApp OAuth): *Client ID* = App ID and *Client Secret* = App Secret. They are in their Meta app, **App settings > Basic**.
   - **Answer on WhatsApp** and **Send my reply** (WhatsApp API): *Access Token* = the permanent key, and *Business Account ID*. Both come from `/set-up-meta`.
   - **The Telegram blocks**: *Access Token* = the key of the bot from step 3a.
5. Tap **Publish** (or **Activate**).

The keys go straight from Meta or BotFather to n8n. If one shows up in the chat, walk them through generating another: that way only they have the one that works.

### 3e · The first conversation
1. Have them write from another phone to the business number: «Hi, how much is…?». In **«mirando» mode** nothing goes out to the client: they receive on Telegram the message and what the assistant would have answered.
2. Have them swipe that alert and write a reply: it has to reach the other phone.
3. If the message doesn't reach n8n, run `python whatsapp/check_connection.py --abrir`: in a separate window it checks the connection with Meta and completes it. Also check that the app is published (`/set-up-meta`, step 4).

### 3f · Let it answer by itself
After a few days of reading the alerts, when they tell you they like the answers: change `modo` to `"solo"`, repeat step 3c and paste `my-sheet-to-paste.txt` into the **My sheet** block > save and **Publish**.

When they answer someone from Telegram, the assistant leaves that chat to them for a few hours. With «you carry on» as a reply to the alert, it goes back to answering.

WhatsApp lets you reply during the 24 hours after each client's last message. To write to them later, the person uses their own phone: the alert brings the link.

### 3g · Their clients, in their folder
In n8n, **Data tables > WhatsApp clients > ⋯ > Download CSV**, and then `python whatsapp/bring_clients.py <file>`: it adds each person to `private-clients/follow-up.csv`, and the next morning `/morning` already says who to write to.

### Have Claude think it over too
For questions the sheet does answer but that arrive in other words. In `my-sheet.json`, `"usar_claude": true`; repeat step 3c, import the flow and enter in the **Ask Claude** block an API key with a spending cap (`apis/README.md`). What Claude writes is checked before it goes out: if it names a number that isn't in the sheet, the message reaches the person.

## When prices change
First the business sheet, then `my-replies.md`, `for-the-meta-agent.md` and `my-sheet.json` (the ones they use), and paste what applies. Tell them which answers changed.

## Always
- The number connects through Meta's official routes, the ones in this guide: that keeps it safe at all times.
- Note in `decisions/log.md`: «[date] · WhatsApp: [route] running».
