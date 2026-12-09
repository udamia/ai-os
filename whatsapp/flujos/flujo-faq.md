# Il flusso di WhatsApp che risponde alle domande frequenti

Va bene per Make, Zapier o n8n: cambiano i nomi dei blocchi, la logica è la stessa. Prima di costruirlo, chiedi all'assistente «prepara la scheda per il flusso» per avere `ficha-del-flujo.md` con i tuoi testi e le parole chiave.

## Cosa devi avere prima

1. **Un account Meta for Developers** (developers.facebook.com) con il tuo account Facebook o Meta Business.
2. **Un'app** di tipo «Business» con il prodotto **WhatsApp** aggiunto. Lì vedrai: il **numero di prova** (ti permette di costruire tutto gratis), l'**ID del tuo numero di telefono**, il **token** (prima uno temporaneo; poi uno permanente da un «utente di sistema» in Meta Business Suite) e la schermata **Webhooks**.
3. **Il tuo numero vero** verificato in quell'app (quando il flusso funziona con il numero di prova).
4. Un account su **Make** (o Zapier o n8n).
5. Un **foglio** dei follow-up (Google Sheets) o il CSV di `clientes-privado/`.

**Regola:** il token e l'ID del telefono si incollano **dentro Make/n8n**, nella connessione. Mai in una chat con il tuo assistente né in questa cartella.

## I blocchi, in ordine

### 1 · Attivatore: «è arrivato un messaggio»

- **Make:** modulo *WhatsApp Business Cloud > Watch Events* (crea il webhook). Copia l'URL che ti dà e incollalo in Meta > WhatsApp > Configuration > Webhooks, con il «verify token» che ti mostra Make. Spunta il campo `messages`.
- **n8n:** nodo *WhatsApp Trigger* (stessa procedura).
- **Zapier:** *Webhooks by Zapier > Catch Hook* e incolli l'URL in Meta.

Provalo mandandoti un messaggio dal telefono al numero di prova: deve comparire nel flusso con il testo e il numero di chi scrive.

### 2 · Filtro: è un messaggio di testo di una persona?

Fai passare solo `type = text`. Dal webhook arrivano anche conferme di consegna e stati che non hanno bisogno di risposta. Se è un audio o un'immagine: rispondi con `/nose` («lo leggo a breve») e avvisa te.

### 3 · È la prima volta che scrive?

Cerca il numero nel tuo foglio (*Google Sheets > Search rows*). Se non c'è:
- manda il **messaggio di benvenuto** di `mis-respuestas.md`,
- aggiungi la riga al foglio (`cliente` = nome del profilo, `ultimo_contacto` = oggi, `estado` = abierto, `notas` = primo messaggio).

### 4 · Classificare per parole chiave (un «Router» in Make, uno «Switch» in n8n, «Paths» in Zapier)

Un ramo per ogni domanda frequente. Ogni ramo ha il suo elenco di parole (in minuscolo e senza accenti, perché il flusso le confronta così):

| Ramo | Se il testo contiene… | Risponde con |
|---|---|---|
| prezzi | prezzo, quanto costa, costo, tariffa, listino | `/precios` |
| orari | orari, orario, aperto, chiuso, quando | `/horarios` |
| dove | dove, indirizzo, posizione, come arrivo | `/ubicacion` |
| appuntamento | appuntamento, prenotare, prenotazione, visita, sopralluogo | `/turno` |
| pagamento | pagamento, pagare, bonifico, carta, rate, contanti, satispay | `/pago` |
| faq1… | [parole della tua scheda dell'attività] | `/faq1`… |
| grazie | grazie, ottimo, perfetto, fatto | `/gracias` breve |
| **resto** | nessuna delle precedenti | `/nose` + **avvisa te** (blocco 6) |

Se il testo contiene **«reclamo», «rimborso», «truffa», «pessimo», «urgente»**: non manda niente di automatico tranne `/reclamo` e ti avvisa segnandolo come urgente.

### 5 · Rispondere

Modulo *WhatsApp Business Cloud > Send a Message*, tipo testo, al numero di chi ha scritto. Entro 24 ore dal suo ultimo messaggio non ti serve un modello approvato.

### 6 · Avvisarti di quello che non ha saputo rispondere

Uno di questi, quello che usi già:
- **Telegram:** modulo *Telegram Bot > Send a Message* alla tua chat (crea il bot con @BotFather e salva il token in Make, non qui).
- **E-mail:** *Gmail > Send an Email* a te stesso, oggetto «WhatsApp senza risposta: [nome]».
- **Foglio:** una riga nuova in un foglio chiamato «Da rispondere».

L'avviso porta: nome, numero, ora e il messaggio esatto. È per te: non va a nessun altro.

### 7 · Registrare

A ogni messaggio, aggiorna `ultimo_contacto` = oggi nel foglio. Se il ramo era «appuntamento» o «preventivo», metti `proximo_paso` = «confermare appuntamento» / «mandare preventivo» e `fecha_proximo` = oggi. Così l'avviso del mattino (Skill `manana`) te lo porta senza che tu faccia niente.

## Prova prima di accenderlo

1. Con il **numero di prova**, mandati 10 messaggi diversi: uno per ramo e tre che non c'entrano. Ognuno deve ricevere la risposta prevista e i tre «strani» devono avvisarti.
2. Manda «voglio un rimborso», «è una truffa»: non manda niente di automatico tranne `/reclamo` e ti avvisa come urgente.
3. Manda un audio: risponde `/nose` e ti avvisa.
4. Passa al numero vero. Lascialo una settimana con una persona che guarda ogni avviso.

## Quando vuoi che ragioni (livello 3)

Nel ramo **resto**, prima di `/nose`, aggiungi un modulo HTTP verso l'API di Claude (`apis/LEEME.md` per creare la chiave con un limite; si salva in Make) con il prompt di `prompt-del-bot.md`. Se la risposta è `DERIVAR`, continua con `/nose` e l'avviso; altrimenti, manda il testo. Prima una settimana in modalità ombra: la risposta di Claude arriva a te, non al cliente.
