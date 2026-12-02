# The WhatsApp flow that answers frequent questions

It works for Make, Zapier or n8n: the names of the blocks change, the logic is the same. Before building it, ask the assistant «prepare the sheet for the flow» to have `ficha-del-flujo.md` with your texts and keywords.

## What you need to have first

1. **A Meta for Developers account** (developers.facebook.com) with your Facebook or Meta Business account.
2. **An app** of type «Business» with the **WhatsApp** product added. There you will see: the **test number** (it lets you build everything for free), your **phone number ID**, the **token** (first a temporary one; then a permanent one from a «system user» in Meta Business Suite) and the **Webhooks** screen.
3. **Your real number** verified in that app (once the flow works with the test number).
4. An account on **Make** (or Zapier or n8n).
5. A follow-up **spreadsheet** (Google Sheets) or the CSV in `clientes-privado/`.

**Rule:** the token and the phone ID are pasted **inside Make/n8n**, in the connection. Never in a chat with your assistant or in this folder.

## The blocks, in order

### 1 · Trigger: «a message arrived»

- **Make:** module *WhatsApp Business Cloud > Watch Events* (it creates the webhook). Copy the URL it gives you and paste it in Meta > WhatsApp > Configuration > Webhooks, with the «verify token» Make shows you. Check the `messages` field.
- **n8n:** node *WhatsApp Trigger* (same procedure).
- **Zapier:** *Webhooks by Zapier > Catch Hook* and you paste the URL in Meta.

Test it by sending yourself a message from your phone to the test number: it must appear in the flow with the text and the sender's number.

### 2 · Filter: is it a text message from a person?

Let only `type = text` through. Delivery confirmations and statuses also arrive through the webhook and don't need an answer. If it is audio or an image: reply with `/nose` («I'll read this shortly») and notify you.

### 3 · Is it the first time they write?

Look up the number in your spreadsheet (*Google Sheets > Search rows*). If it is not there:
- send the **welcome message** from `mis-respuestas.md`,
- add the row to the spreadsheet (`cliente` = their profile name, `ultimo_contacto` = today, `estado` = abierto, `notas` = first message).

### 4 · Classify by keywords (a «Router» in Make, a «Switch» in n8n, «Paths» in Zapier)

One branch per frequent question. Each branch has its list of words (in lowercase and without accents, so the flow compares them that way):

| Branch | If the text contains… | Answers with |
|---|---|---|
| prices | price, how much, cost, rate, fee | `/precios` |
| hours | hours, time, open, close, when | `/horarios` |
| location | where, address, location, how do i get | `/ubicacion` |
| appointment | appointment, booking, book, schedule, visit | `/turno` |
| payment | payment, pay, transfer, card, installments, cash, upi | `/pago` |
| faq1… | [words from your business sheet] | `/faq1`… |
| thanks | thanks, thank you, great, perfect, done | `/gracias` short |
| **rest** | none of the above | `/nose` + **notify you** (block 6) |

If the text contains **«complaint», «refund», «scam», «bad», «urgent»**: it sends nothing automatic except `/reclamo`, and notifies you marked as urgent.

### 5 · Reply

Module *WhatsApp Business Cloud > Send a Message*, text type, to the sender's number. Within 24 hours of their last message you don't need an approved template.

### 6 · Notify you about what it couldn't answer

One of these, whichever you already use:
- **Telegram:** module *Telegram Bot > Send a Message* to your chat (create the bot with @BotFather and save the token in Make, not here).
- **Email:** *Gmail > Send an Email* to yourself, subject «WhatsApp without an answer: [name]».
- **Spreadsheet:** a new row in a sheet called «To answer».

The notification includes: name, number, time and the exact message. It is for you: it goes to no one else.

### 7 · Record

On every message, update `ultimo_contacto` = today in the spreadsheet. If the branch was «appointment» or «quote», set `proximo_paso` = «confirm appointment» / «send quote» and `fecha_proximo` = today. That way the morning alert (`manana` Skill) brings it to you without you doing anything.

## Test before switching it on

1. With the **test number**, send yourself 10 different messages: one per branch and three that don't fit. Each one must get the expected answer and the three «odd» ones must notify you.
2. Send «I want a refund», «this is a scam»: it sends nothing automatic except `/reclamo` and notifies you as urgent.
3. Send an audio: it replies `/nose` and notifies you.
4. Switch to the real number. Leave it for a week with a person watching every notification.

## When you want it to think (level 3)

In the **rest** branch, before `/nose`, add an HTTP module to the Claude API (`apis/LEEME.md` to create the key with a limit; it is saved in Make) with the prompt from `prompt-del-bot.md`. If the answer is `DERIVAR`, continue with `/nose` and the notification; if not, send the text. First one week in shadow mode: Claude's answer comes to you, not to the client.
