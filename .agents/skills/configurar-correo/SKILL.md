---
name: configurar-correo
description: Collega l'e-mail e il calendario della persona, perché l'assistente le dica a cosa rispondere e chi vede oggi. Si usa soltanto quando scrivono il comando /configurar-correo (in Codex, $configurar-correo). Nominare un'e-mail in una conversazione non la attiva.
disable-model-invocation: true
---

# La tua e-mail e il tuo calendario

1. Raccontale cosa ottiene: ogni mattina sa quali e-mail aspettano una risposta e cosa ha in agenda. L'assistente legge e prepara bozze; le manda lei.
2. Nell'app di Claude: **Impostazioni > Connettori > Gmail > Connetti**. Si apre una finestra di Google: sceglie il suo account e accetta. La sua password la scrive solo lì.
3. Che chiuda e riapra questa cartella. Prova: «Quali e-mail di oggi aspettano una risposta?». Mostragliene tre, una riga ciascuna.
4. Lo stesso con **Google Calendar**. Prova: «Cosa ho domani?».
5. Se usa Outlook o un'altra posta, cercala in quello stesso elenco di connettori. Più dettagli: `referencias/conectores.md`.
6. Esegui la Skill `manana`: adesso comprende e-mail e agenda.

Per chiudere, aggiungi `- [x] /configurar-correo` in `contexto/mis-opciones.md` (crea il file se non c'è).
