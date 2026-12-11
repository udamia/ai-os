# Un WhatsApp che risponde con i tuoi prezzi, i tuoi orari e il tuo modo di parlare

Per farlo con il tuo assistente accanto, un passo alla volta, scrivi `/configurar-whatsapp`: contiene il flusso pronto da importare.

Tre livelli. Inizia dal livello 1: ci vuole mezz'ora e risolve l'80 % dei messaggi ripetuti. I livelli 2 e 3 sono per quando il volume lo chiede.

| Livello | Cosa fa | Cosa serve | Quanto ci vuole |
|---|---|---|---|
| **1 · Risposte pronte** | WhatsApp Business saluta da solo, avvisa quando non ci sei e tu rispondi con scorciatoie (`/precios`, `/turno`) che il tuo assistente ha scritto dalla scheda dell'attività | L'app **WhatsApp Business** (gratuita) e la scheda dell'attività completa | 30 minuti |
| **2 · Automazione vera** | Un flusso che riceve ogni messaggio e risponde da solo solo alle domande frequenti, ti passa il resto e registra il cliente nel tuo foglio | L'**API ufficiale di WhatsApp** (Meta) e uno strumento senza codice (Make, Zapier o n8n) | Un pomeriggio, più l'approvazione di Meta |
| **3 · Quello che ragiona** | Il flusso del livello 2, ma le risposte le scrive Claude con la tua scheda dell'attività, entro limiti che decidi tu | Tutto quello del livello 2 più una chiave API di Claude (`apis/`) | Un altro pomeriggio |

**La tua regola fissa, nei tre livelli:** il bot risponde solo quello che c'è in `contexto/ficha-del-negocio.md`. Prezzi, reclami, urgenze e tutto quello che non c'è passano a una persona. Non inventa mai, non promette mai, non chiede mai dati della carta.

---

## Livello 1 · Risposte pronte (oggi)

### Cosa ti prepara l'assistente

Chiediglielo: **«Prepara le mie risposte di WhatsApp»** (Skill `whatsapp`). Ti lascia `whatsapp/mis-respuestas.md` con, nel tuo tono e con i tuoi dati:

- il **messaggio di benvenuto** (si invia solo la prima volta che qualcuno scrive),
- il **messaggio di assenza** (fuori orario),
- tra **10 e 20 risposte rapide** con la loro scorciatoia: `/precios`, `/horarios`, `/ubicacion`, `/turno`, `/pago`, `/presupuesto`, `/gracias`, `/seguimiento`, e quelle delle tue domande frequenti,
- la **risposta per quello che non sa** («te lo confermo a breve»), e
- il **testo del profilo** (descrizione, orari, indirizzo, sito).

Puoi rinominare le scorciatoie con parole italiane (`/prezzi`, `/orari`, `/appuntamento`…): servono solo a te per scriverle nella chat.

### Come incollarle in WhatsApp Business

I menù cambiano un po' tra Android e iPhone; se un nome non torna, cerca quello più simile.

1. **Installa WhatsApp Business** (è un'app separata; puoi usarla con il tuo numero attuale o con uno nuovo). Quando la apri, compila il profilo con il testo di `mis-respuestas.md`.
2. Tocca i **tre puntini** (Android) o **Impostazioni** (iPhone) > **Strumenti per l'azienda**.
3. **Messaggio di benvenuto:** attiva «Invia messaggio di benvenuto», incolla il testo, scegli «Tutti» o «Nuovi contatti».
4. **Messaggio di assenza:** attiva «Invia messaggio di assenza», incolla il testo e scegli **Orario personalizzato** con gli orari della tua scheda.
5. **Risposte rapide:** tocca **+**, incolla il testo, metti la scorciatoia (senza la barra: `precios`) e salva. Ripeti per ognuna. Nella chat scrivi `/` e compaiono.
6. **Etichette** (facoltative, utilissime): crea «Nuovo», «Preventivo inviato», «Da incassare», «Cliente». Rispecchiano `clientes-privado/seguimiento.csv`.
7. **Catalogo** (se vendi prodotti o servizi a prezzo fisso): **Strumenti per l'azienda > Catalogo**. Aggiungi solo quello che la scheda dell'attività dice «fisso».

📹 **Video 1 · «Le tue risposte di WhatsApp in 10 minuti»** (60 s): una registrazione dello schermo del telefono mentre incolli benvenuto, assenza e tre risposte rapide. *[segnaposto]*

### Cosa fai con quello che arriva

Ogni mattina (Skill `manana`) guardi WhatsApp: quello a cui hai risposto con una scorciatoia è fatto; chi chiede un preventivo si aggiunge a `seguimiento.csv` («aggiungi [nome], ha chiesto un preventivo per X»); un reclamo si risponde a mano, con calma, il giorno stesso (`plantillas/resenas.md` ha il tono).

---

## Livello 2 · Automazione vera, senza programmare

### Prima di iniziare: cos'è l'API ufficiale e quanto costa

- L'app WhatsApp Business **non si collega a niente dall'esterno.** Perché un flusso legga e risponda ai messaggi serve la **WhatsApp Business Platform** (l'API di Meta, detta anche Cloud API). Si attiva gratis su **developers.facebook.com** con il tuo account Meta e un numero di telefono che **non** sia in uso su WhatsApp (oppure migri quello attuale, e perdi l'app del telefono per quel numero).
- **Costi (verificati sulla pagina ufficiale dei prezzi di Meta il 30/11/2026):** i messaggi che ti manda il cliente sono gratuiti. Entro 24 ore dal suo ultimo messaggio, le tue risposte sono messaggi di «servizio»: ogni numero ha **1.000 messaggi di servizio gratuiti al mese**; dal **1° ottobre 2026** quelli oltre quel limite si pagano. I messaggi che inizi tu (promemoria, promozioni) si pagano sempre, a messaggio, a seconda del Paese; hanno bisogno di un **modello approvato** da Meta e di una carta registrata. Per una piccola attività che risponde e basta, quasi sempre resta nella parte gratuita. Prima di decidere, guarda la tariffa dell'Italia nella sezione «Rate cards» di quella pagina.
- **Non usare** collegamenti «non ufficiali» con codice QR che promettono di evitare l'API: Meta blocca i numeri per questo.

### I tre strumenti senza codice

| Strumento | Pro | Contro | Per chi |
|---|---|---|---|
| **Make** | Ha già il modulo WhatsApp Business Cloud; visuale; piano gratuito per provare | Si paga per operazione man mano che cresci | La maggior parte: inizia da qui |
| **Zapier** | Il più veloce da montare; migliaia di app | Il più caro quando cresci; WhatsApp passa da «Webhooks» nei piani a pagamento | Se lo usi già |
| **n8n** | Il più economico con volume; si può ospitare su un server tuo | Richiede un po' più di pratica; il nodo di WhatsApp è ufficiale | Se hai qualcuno che lo installa o paghi già n8n cloud |

Un'altra opzione, ancora più semplice: una **piattaforma di casella condivisa** (ce ne sono diverse; cerca «inbox WhatsApp per piccole aziende»). Ti danno il numero collegato, risposte automatiche ed etichette a canone mensile, senza toccare Make. Perdi flessibilità e paghi ogni mese, ma non costruisci niente.

### Il flusso che costruisci (uguale nei tre)

È passo dopo passo in `flujos/flujo-faq.md`. In breve:

1. **Attivatore:** arriva un messaggio al numero (webhook della WhatsApp Cloud API).
2. **Filtro:** se è un cliente noto con una conversazione aperta, va avanti; se scrive per la prima volta, manda il benvenuto.
3. **Classificare:** la domanda coincide con una di quelle frequenti? (per parole chiave: «prezzo», «orari», «dove», «appuntamento», «pagamento»). Se coincide, risponde con il testo di `mis-respuestas.md`.
4. **Se non coincide:** risponde «te lo confermo a breve» e **ti avvisa** (Telegram, e-mail o una riga nel tuo foglio) con il messaggio del cliente.
5. **Registrare:** ogni conversazione nuova aggiunge una riga al tuo foglio dei follow-up (Google Sheets o il CSV).
6. **Mai:** incassare, promettere tempi, dare prezzi che non sono nella scheda, rispondere ai reclami.

📹 **Video 2 · «Il flusso in Make, dall'inizio alla fine»** (60 s, accelerato): creare lo scenario, il webhook di WhatsApp, il filtro per parole chiave, la risposta e l'avviso. *[segnaposto]*

### Cosa chiedi all'assistente

- «Prepara la scheda per il flusso di WhatsApp» → `flujos/ficha-del-flujo.md` con le parole chiave di ogni domanda frequente, il testo di ogni risposta e la regola per passare la conversazione, presi dalla tua scheda dell'attività.
- «Guidami ad attivare l'API di WhatsApp» → ti accompagna passo dopo passo su developers.facebook.com **senza che tu incolli nessun token nella chat**: i token vanno in Make/n8n, mai in questa cartella.

---

## Livello 3 · Quello che ragiona (risposte scritte da Claude)

Uguale al livello 2, ma al passo 3, invece delle parole chiave, il messaggio del cliente va a Claude tramite l'API con il **prompt del bot** (`flujos/prompt-del-bot.md`), che contiene la tua scheda dell'attività e le regole fisse. Claude restituisce la risposta o la parola `DERIVAR` (passa a una persona), e il flusso agisce di conseguenza.

- Chiave API: creala con un limite di spesa e salvala **in Make/n8n**, non in questa cartella (`apis/LEEME.md` spiega come crearla e mettere un limite).
- Costo: una risposta breve costa una frazione di centesimo. Con 300 messaggi al mese, poco più di un caffè.
- **Prima in modalità ombra:** una settimana in cui Claude scrive la risposta ma il flusso **la manda a te** invece che al cliente. Ne leggi 20 o 30, sistemi il prompt e solo allora lo lasci rispondere.
- Cosa non fa mai il bot, anche se il cliente insiste: dare prezzi fuori dalla scheda, confermare appuntamenti (lo fai tu o il tuo calendario), parlare di salute, soldi o temi legali oltre a «lo vediamo all'appuntamento».

📹 **Video 3 · «Una settimana in ombra e poi da solo»** (45 s): come leggere quello che il bot avrebbe risposto e come sistemare il prompt. *[segnaposto]*

---

## Domande che arrivano sempre

- **Perdo il mio WhatsApp personale?** No. WhatsApp Business può stare sullo stesso telefono con un altro numero, oppure con il tuo numero attuale (e il personale passa a un altro). Per l'API (livello 2) è meglio avere un numero solo per l'attività.
- **E se il cliente scrive qualcosa di strano?** Il bot dice «te lo confermo a breve» e ti avvisa. Meglio una risposta breve e vera che una inventata.
- **Posso mandare promozioni?** Sì, con modelli approvati da Meta e pagando a messaggio, solo a chi ha accettato di riceverle (in Italia serve il consenso, come dice il GDPR). Fallo con attenzione: i blocchi abbassano la valutazione di qualità del numero.
- **E i dati dei clienti?** Restano su WhatsApp e nel tuo foglio. Non copiarli in questa cartella fuori da `clientes-privado/`.
