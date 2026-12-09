---
name: profesion-marketing
description: Il quotidiano di un social media manager, di un freelance del marketing o di una piccola agenzia con il suo assistente. Calendario dei contenuti per marchio, la voce di ogni marchio clonata, analisi a posteriori di annunci e post, copioni di reel, proposte ai clienti, relazioni mensili che il cliente capisce, ricerca sui concorrenti, approvazioni e incassi. La attiva empezar quando la professione è marketing o social.
---

# Marketing e social: un mese di contenuti in un pomeriggio, con la voce di ogni marchio

L'assistente è il tuo team creativo di turno: calendari, copioni, annunci e relazioni. La differenza tra un contenuto generico e uno che converte sta nel dargli la voce del marchio e i dati di cosa ha funzionato prima.

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Quanti marchi segui e di quali settori; cosa fai per ciascuno (contenuti, annunci, tutti e due).
- Come ti fai pagare (canone mensile per pacchetto, per campagna, % sulla spesa pubblicitaria) e cosa include ogni pacchetto (pezzi, reel, relazioni, gestione annunci).
- Il tuo processo di approvazione con il cliente (quando, da quale canale, quanti giri).
- Gli strumenti che usi (programmazione, grafica, relazioni).
- Un esempio di relazione mensile e una proposta che ti hanno funzionato.

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Il calendario del mese per marchio | Prompt 1, il 25 del mese |
| La voce di ogni marchio | Prompt 2, una volta per marchio; resta in `referencias/voz-<marca>.md` |
| Pezzi e copioni | `contenido-organico` (l'asticella) e `guiones-y-copys`; `viralidad` per il modello dei reel |
| Annunci | Prompt 3: analisi a posteriori di quello che è girato e 5 nuovi con il DNA dei vincenti |
| Relazione mensile | Prompt 4: perché il cliente capisca e rinnovi |
| Proposta a un cliente nuovo | Prompt 5 |
| Concorrenti | Prompt 6: lo spazio che non occupa nessuno |
| Approvazioni e incassi | `seguimiento.csv` (pezzo inviato, approvato), `cobros.csv` (canone) |

## Prompt pronti

**1 · Il calendario dei contenuti del mese**
> Prepara il calendario di [mese] per [marchio]: settore [settore], pubblico [descrizione], obiettivo del mese [vendite / copertura / community]. [N] pezzi mescolando educativi (40 %), intrattenimento o tendenze (30 %), prova sociale (15 %) e vendita diretta (15 %). Tabella: data, formato (reel, carosello, storia, post), il gancio del pezzo, invito all'azione. Ogni pezzo nasce da qualcosa di vero del marchio (una domanda frequente, un lavoro, una stagione).

Account nuovo, più educativi; pubblico caldo, più vendita.

**2 · La voce del marchio, clonata**
> Questa è la voce di [marchio]. Esempi veri di come scrive: [incolla 3 testi]. Prima elenca le regole che noti (tono, tu o Lei, lunghezza, parole che usa, parole che non usa, emoji). Poi riscrivi questi testi mantenendo esattamente quella voce: [incolla]. Salva le regole per riutilizzarle.

Il passo «prima elenca le regole» rende l'imitazione due volte più precisa.

**3 · Analisi a posteriori degli annunci**
> Ecco i testi e le metriche dei miei ultimi [N] annunci su [piattaforma]: [testo + copertura, CTR, costo per risultato di ciascuno]. 1) Che schemi vedi nei vincenti? (gancio, lunghezza, angolo, invito all'azione) 2) Cosa hanno in comune i perdenti? 3) Scrivi 5 annunci nuovi basati sul DNA dei vincenti, con angoli diversi tra loro, senza prezzo.

Fallo ogni 15 giorni: è la riunione di ottimizzazione che nessuno ha il tempo di fare.

**4 · Una relazione mensile che il cliente capisce**
> Dati del mese di [marchio]: [metriche principali e confronto con il mese prima]. Prepara la relazione: 1) il riassunto in 3 frasi senza gergo, 2) cosa ha funzionato e perché (con il pezzo), 3) cosa no e cosa stiamo sistemando, 4) piano del mese prossimo, 5) cosa mi serve dal cliente. Il cliente non è un tecnico: «copertura» sì; «CPM» spiegato o fuori.

**5 · Dagli appunti alla proposta**
> Appunti della riunione con un potenziale cliente: [incolla]. Prepara la proposta: 1) diagnosi con le sue parole, 2) piano di lavoro per mese, 3) consegne concrete (numero di pezzi, reel, relazioni), 4) cosa mi serve da lui (accessi, approvazioni entro 48 ore, materiale), 5) investimento [dalla scheda]. Una pagina, che venda senza riempitivi.

**6 · Ricerca sui concorrenti**
> Ecco materiale pubblico dei concorrenti di [marchio]: testi dei loro siti, annunci attivi (dalla Libreria inserzioni di Meta) e ultimi post [incolla]. Analizza: 1) la promessa centrale che usa ciascuno, 2) quali angoli e obiezioni lavorano, 3) quale spazio lasciano libero che [marchio, con quello che lo rende diverso] può occupare, 4) 5 idee di campagna per quello spazio.

**7 · Copioni di reel che tengono l'attenzione**
> Scrivi 5 copioni di reel di [durata] secondi per [marchio], pubblico [descrizione]. Ognuno: un gancio nei primi 2 secondi (immagine + frase + testo a schermo), sviluppo in 3 punti girabili, chiusura. Ganci che creano curiosità o riconoscimento, non clickbait vuoto. Niente prezzo.

## Messaggi tipici

- **Pezzi da approvare:** «Ecco i pezzi della settimana prossima: [link]. Se mi dai l'OK entro [giorno], escono come da programma. Le modifiche tutte insieme in un messaggio, per favore.»
- **Cliente che non approva in tempo:** «Perché i pezzi escano [giorno] mi serve il tuo OK oggi. Se non arriva, li sposto alla settimana dopo e questa settimana pubblichiamo [piano B].»
- **Canone:** «Ecco la fattura di [mese] per [importo], con scadenza il [data]. In allegato la relazione del mese.»
- **Richiesta fuori pacchetto:** «Questo non fa parte del pacchetto da [N] pezzi; posso farlo come extra per [importo] o aggiungerlo al mese prossimo. Cosa preferisci?»

## Cosa non si fa mai

- **Mai contenuti senza la voce del marchio o senza dati di cosa ha funzionato:** senza, l'assistente dà opinioni; con i dati, ottimizza.
- **Pubblicare senza un passaggio umano:** l'assistente fa il 90 %; tu metti il 10 % finale (il tocco, il dettaglio locale).
- **Regole delle piattaforme e della pubblicità**: niente affermare caratteristiche personali di chi guarda, niente promesse di salute o di soldi, niente testimonianze inventate, niente cifre senza fonte. `evaluar-landing` ha l'elenco per gli annunci.
- Accesso agli account dei clienti: con il tuo utente e i permessi minimi; mai password in questa cartella né nella chat.
- Risultati: si riportano come sono; le metriche non si truccano.

## Questa settimana

Scegli un marchio e fai con l'assistente tutti i suoi contenuti della settimana (calendario, copioni, testi). Misura le ore rispetto alla tua settimana normale.
