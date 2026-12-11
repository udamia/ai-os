---
name: configurar-whatsapp
description: Fa rispondere il WhatsApp dell'attività con i prezzi, gli orari e le parole della scheda. Prima le risposte pronte, poi l'agente di WhatsApp dentro l'app, e il percorso completo con l'API ufficiale di Meta e n8n, con il suo flusso pronto da importare. Si usa soltanto quando scrivono il comando /configurar-whatsapp (in Codex, $configurar-whatsapp). Nominare WhatsApp in una conversazione non la attiva; per scrivere o cambiare le risposte c'è la Skill whatsapp.
disable-model-invocation: true
---

# Il tuo WhatsApp risponde

Sei accanto alla persona: un passo per messaggio, con parole semplici, e aspetti che ti dica «fatto» prima del successivo. I nomi dei pulsanti possono variare un po': dille come si chiama e dove si trova.

**Da dove viene tutto:** `contexto/ficha-del-negocio.md`. Se mancano prezzi, orari o domande frequenti, chiedili prima, uno alla volta, e salvali nella scheda.

**A cosa risponde:** a quello che c'è nella scheda. Reclami, urgenze e tutto il resto arrivano alla persona.

## Passo 1 · Le risposte pronte

Se `whatsapp/mis-respuestas.md` ha ancora delle [parentesi quadre], segui la Skill `whatsapp`, livello 1, finché non sono incollate nell'app **WhatsApp Business**: benvenuto, messaggio di assenza e risposte rapide. Già così la persona risponde in pochi secondi.

Poi raccontale, in una riga ciascuno, i due modi per farlo rispondere da solo, e prosegui con quello che ti dice:

- **L'agente di WhatsApp:** vive dentro l'app, con il suo stesso numero. Mezz'ora o poco più.
- **Il percorso completo:** un numero dell'attività collegato all'API ufficiale, con un flusso che risponde, la avvisa su Telegram e segna ogni cliente. Un pomeriggio.

## Passo 2 · L'agente di WhatsApp

È l'agente ufficiale di Meta («Meta Business Agent»). Risponde dentro l'app e la persona entra nella chat quando vuole.

1. Sul telefono: **WhatsApp Business > Strumenti > Meta Business Agent** (può comparire come agente IA o IA per le aziende). Meta lo attiva account per account: se il pulsante non c'è ancora, che aggiorni l'app e guardi di nuovo; se continua a non comparire, va con il percorso completo.
2. Che lo tocchi, acceda e colleghi il suo account se glielo chiede. In quella schermata Meta mostra cosa include il suo piano: lo leggete insieme prima di **Conferma**. Piani e prezzi aggiornati: https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/
3. Nel frattempo, scrivi `whatsapp/para-el-agente-de-meta.md` con quattro blocchi da copiare e incollare: **Conoscenze** (servizi, prezzi segnati come «fisso», orari, zona, metodi di pagamento e le domande frequenti), **Personalità** (tu o Lei e tono di `contexto/voz.md`), **Istruzioni** («se non è in queste informazioni, di' che lo conferma [nome]»; «gli appuntamenti li conferma [nome]»; «massimo 4 righe») e **Quando passarmi la chat** (reclami, rimborsi, urgenze, richieste di parlare con una persona).
4. Che incolli ogni blocco al suo posto e faccia cinque domande nella prova dell'app: un prezzo, un orario, qualcosa che non è nella scheda, un reclamo e «voglio parlare con una persona». Sistema i testi finché tutte e cinque vengono bene.
5. Che lo attivi per i clienti nuovi e spenga il messaggio di assenza, così a ogni ora risponde l'agente. I primi giorni, che legga le chat: quello che vuole cambiare, lo correggi nel testo.

Informazioni ufficiali: https://faq.whatsapp.com/291930066973116

## Passo 3 · Il percorso completo

Il WhatsApp dell'attività si collega con l'API ufficiale di Meta. Risponde di giorno e di notte, anche a computer spento, perché il flusso vive in **n8n**, uno strumento online. Al resto risponde la persona da Telegram: fa scorrere il messaggio, scrive, e al suo cliente arriva su WhatsApp.

**Cosa userà:**
- Un numero per l'attività che non sia in un'app di WhatsApp: una SIM a parte è la soluzione più comoda. Il suo numero attuale resta uguale sul suo telefono.
- La sua applicazione di Meta. Se non ce l'ha, prima `/configurar-meta`.
- Un account su n8n: ha una prova gratuita e poi un piano mensile. Prezzo aggiornato: https://n8n.io/pricing/
- Una carta registrata su Meta. Ogni numero ha delle risposte gratis tutti i mesi; quelle successive si pagano secondo il paese. Prezzi aggiornati: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### 3a · Il suo bot per gli avvisi
Uno apposta per questo, diverso da quello di `/configurar-telegram`. Su Telegram, **@BotFather** > `/newbot` > nome «WhatsApp di [attività]» > nome utente che finisce in `bot`. Che apra la chat del bot e tocchi **Avvia**. La chiave che le dà BotFather si incolla in n8n (passo 3d).

Gli avvisi vanno al numero della sua chat. Se ha fatto `/configurar-telegram`, è già salvato. Se no, che scriva a **@userinfobot** e ti passi il numero che le risponde (è un numero utente, non una chiave): va nella scheda del flusso come `telegram_chat`.

### 3b · La scheda del flusso
Scrivi `whatsapp/flujos/mi-ficha.json` con la stessa forma di `whatsapp/flujos/ficha-de-ejemplo.json`:
- Un tema per ogni cosa che chiedono (prezzi, orari, zona, appuntamenti, pagamenti e ogni domanda frequente), con il testo di `mis-respuestas.md`.
- In `palabras`, come lo scrive la gente: più d'una per tema, con frasi brevi («quanto costa», «che giorni») piuttosto che parole isolate che vanno bene per tutto.
- Solo prezzi segnati come «fisso»; gli altri, con «a partire da».
- `modo`: `"mirando"`.

Esegui `python whatsapp/armar_flujo.py --revisar` e completa quello che chiede. Mostrale tre risposte: «Ti ci riconosci?».

### 3c · Preparare
`python whatsapp/armar_flujo.py` crea `whatsapp/flujos/mi-flujo-n8n.json`.

### 3d · n8n
1. Che crei il suo account su **n8n.io** ed entri nel suo spazio.
2. **Create workflow** > menù **⋯** in alto a destra > **Import from File** > `mi-flujo-n8n.json` (è nella sua cartella, in `whatsapp/flujos`).
3. Eseguire **Prova con esempi** e guardare insieme, nel blocco **Quello che esce**, cosa risponde a ogni messaggio. Per cambiare qualcosa: correggi `mi-ficha.json`, ripeti il passo 3c e incolli `mi-ficha-para-pegar.txt` dentro il blocco **La mia scheda**.
4. Le chiavi si incollano in n8n, in ogni blocco, in **Credential > Create new credential**:
   - **Arriva un WhatsApp** (WhatsApp OAuth): *Client ID* = App ID e *Client Secret* = App Secret. Sono nella sua applicazione di Meta, **App settings > Basic**.
   - **Rispondi su WhatsApp** e **Manda la mia risposta** (WhatsApp API): *Access Token* = la chiave permanente, e *Business Account ID*. Tutte e due arrivano da `/configurar-meta`.
   - **I blocchi di Telegram**: *Access Token* = la chiave del bot del passo 3a.
5. Toccare **Publish** (o **Activate**).

Le chiavi vanno direttamente da Meta o da BotFather a n8n. Se qualcuna compare nella chat, accompagnala a generarne un'altra: così quella valida ce l'ha soltanto lei.

### 3e · La prima conversazione
1. Che scriva da un altro telefono al numero dell'attività: «Ciao, quanto costa…?». In **modalità «mirando»** al cliente non esce niente: a lei arrivano su Telegram il messaggio e quello che l'assistente avrebbe risposto.
2. Che faccia scorrere quell'avviso e scriva una risposta: deve arrivare all'altro telefono.
3. Se il messaggio non arriva a n8n, esegui `python whatsapp/revisar_conexion.py --abrir`: in una finestra a parte controlla il collegamento con Meta e lo completa. Guarda anche che l'applicazione sia pubblicata (`/configurar-meta`, passo 4).

### 3f · Farlo rispondere da solo
Dopo qualche giorno di lettura degli avvisi, quando ti dice che le risposte le piacciono: cambia `modo` in `"solo"`, ripeti il passo 3c e incolla `mi-ficha-para-pegar.txt` nel blocco **La mia scheda** > salvare e **Publish**.

Quando lei risponde a qualcuno da Telegram, l'assistente le lascia quella chat per qualche ora. Con «continua tu» come risposta all'avviso, torna a rispondere lui.

WhatsApp permette di rispondere nelle 24 ore che seguono l'ultimo messaggio di ogni cliente. Per scrivergli più tardi, la persona lo fa dal suo telefono: l'avviso contiene il link.

### 3g · I suoi clienti, nella sua cartella
In n8n, **Data tables > Clienti di WhatsApp > ⋯ > Download CSV**, e poi `python whatsapp/traer_clientes.py <file>`: aggiunge ogni persona in `clientes-privado/seguimiento.csv`, e la mattina dopo `/manana` dice già a chi scrivere.

### Far ragionare anche Claude
Per le domande a cui la scheda risponde ma che arrivano con altre parole. In `mi-ficha.json`, `"usar_claude": true`; ripeti il passo 3c, importa il flusso e inserisci nel blocco **Chiedi a Claude** una chiave API con un tetto di spesa (`apis/LEEME.md`). Quello che Claude scrive viene controllato prima di uscire: se nomina un numero che non è nella scheda, il messaggio arriva alla persona.

## Quando cambiano i prezzi
Prima la scheda dell'attività, poi `mis-respuestas.md`, `para-el-agente-de-meta.md` e `mi-ficha.json` (quelli che usa), e incollare quello che serve. Dille quali risposte sono cambiate.

## Sempre
- Il numero si collega con i percorsi ufficiali di Meta, quelli di questa guida: così resta sempre al sicuro.
- Annota in `decisiones/registro.md`: «[data] · WhatsApp: [percorso] in funzione».
