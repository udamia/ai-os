---
name: whatsapp
description: Gets WhatsApp answering with the prices, hours and way of talking from the business sheet. Use it when someone says «build my WhatsApp replies», «WhatsApp that answers on its own», «welcome message», «quick replies», «I want a WhatsApp bot», «prepare the sheet for the flow», «build the bot prompt». Level 1 writes whatsapp/mis-respuestas.md; level 2 the flow sheet for Make, Zapier or n8n; level 3 the bot prompt with Claude. It does not connect accounts or handle tokens.
---

# WhatsApp that answers

First read `whatsapp/LEEME.md` (the three levels) and `contexto/ficha-del-negocio.md`. If the sheet has [brackets] in prices, hours or frequently asked questions, stop and ask for that information first: a bot with gaps makes things up.

## Level 1 · «Build my WhatsApp replies»

1. Read `contexto/voz.md` (form of address, tone, greeting, words that are not used) and the real message pasted there.
2. Fill in all of `whatsapp/mis-respuestas.md`: profile, welcome, away message and the quick replies table. Rules:
   - Each reply, 2 to 5 lines. It is read on a phone. One emoji at most, and only if the voice uses them.
   - **Prices:** only the ones in the sheet. «Approximate» ones go as «from». If there are no prices, `/precios` says how quotes are made and how long they take.
   - **Shortcuts:** one word, no accents or spaces. The frequently asked questions in the sheet replace `/faq1`… with a shortcut that names them (`/parking`, `/insurance`).
   - What the sheet passes to a person has no automatic reply other than `/reclamo` or `/nose`.
   - No «dear customer», no promises, no diagnoses.
3. Show the welcome, the away message and 3 replies, and ask: «Does this sound like you? Tell me what you'd change.» Adjust and save.
4. Tell them how to paste them (`whatsapp/LEEME.md`, level 1, steps 1 to 7) in 5 lines, and that video 1 shows it.
5. Note in `decisiones/registro.md`: «[date] · WhatsApp replies v1 built from the sheet».

## Level 2 · «Prepare the sheet for the flow»

Write `whatsapp/flujos/ficha-del-flujo.md` with:

1. **The branch table:** for each quick reply, the keywords in lowercase and without accents (at least 5 per branch, with the variants people use: «how much», «price?», «how much do you charge»).
2. **The exact text** of each reply (copied from `mis-respuestas.md`).
3. **The red list:** words that are not answered automatically (complaint, refund, scam, urgent, pain, report…) and what the flow does (urgent alert).
4. **The spreadsheet fields:** the column names in `plantillas/seguimiento-clientes.csv`, so the flow writes the same way as the morning check-in.
5. **Which alert the owner gets** and where (Telegram, email or spreadsheet), based on what they already use (`contexto/sobre-mi.md`).

Then, if they ask, guide them through `whatsapp/flujos/flujo-faq.md` block by block. **Tokens, IDs and keys are pasted into Make, Zapier or n8n; if they paste one into the chat, tell them to delete it from there and change it in Meta** (a token in a chat is considered leaked).

## Level 3 · «Build the bot prompt»

1. Fill in `whatsapp/flujos/prompt-del-bot.md` with the sheet. The «THE ONLY THINGS YOU KNOW» block holds only what is in the sheet, word for word.
2. Test it yourself: take 15 customer messages (made up but realistic, without names), answer the way the prompt would and show the table message → reply or DERIVAR (hand off to a person). The ones that are not in the sheet and the trick ones must give DERIVAR.
3. Explain the shadow week and the spending cap on the key (`apis/LEEME.md`). This assistant does not ask for the key and it is not stored here.

## Maintenance

- «I changed the prices» → update the sheet first, then regenerate `mis-respuestas.md` and, if they exist, `ficha-del-flujo.md` and `prompt-del-bot.md`. Say which replies changed.
- Once a month: «what new questions came up?» → they are added to the sheet and to the replies.

## What this Skill does not do

- It does not read WhatsApp or send messages: there is no connector. You see what comes in (or the level 2 flow alerts you).
- It does not create accounts on Meta or Make. It guides, it does not operate.
- It does not make up prices or policies.
