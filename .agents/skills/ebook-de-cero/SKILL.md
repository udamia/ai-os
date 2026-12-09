---
name: ebook-de-cero
description: Crea una guida, un ebook o una risorsa scaricabile dall'inizio alla fine, con fermate per approvare. Brief, ricerca, offerta, indice, testo completo scritto dall'assistente, stile e copertina, PDF, bonus, pagina di vendita e consegna. Usala quando dicono «fai una guida su X», «voglio vendere un ebook», «fai il PDF di X», «continuiamo con [guida]». Serve per vendere (un prodotto digitale) o per regalare (il lead magnet della tua pagina).
---

# Un ebook da zero, con fermate

L'assistente scrive tutto il testo; uno strumento di immagini disegna la copertina e le illustrazioni; uno script prepara il PDF. Tu approvi a ogni fermata. **Prima una alla volta:** un campione, l'OK, e solo dopo il resto.

## Non si discute

- **Nessuna fermata si salta**, neanche con «vai avanti senza fermarti». Se vuoi saltarne una, lo dici con il suo codice («salta P4»).
- **Una sola fermata aperta per libro.** Ogni messaggio ripete il libro, il codice e cosa si approva.
- **Tutto l'avanzamento si tiene in `trabajos/<libro>/estado.md`**: tabella delle fasi con semaforo, decisioni in vigore (massimo 15 righe) e registro. È quello che permette di riprendere.
- **Niente di inventato:** dati con fonte, niente numeri di acquirenti, niente testimonianze false. Quello che promette la copertina (numero di pagine, prompt, ricette) si conta nel PDF finale.
- **Un solo genere grammaticale e un solo registro** per libro.
- Quello che si scarta non si cancella: va in `trabajos/<libro>/descartados/`.

## Il percorso

| Passo | 🛑 | Cosa si manda | Con cosa |
|---|---|---|---|
| Brief | P0 | Da 8 a 10 righe: tema, per chi è, promessa, lunghezza, lingua, marchio, da vendere o da regalare; fino a 3 domande | `brief-angulo-oferta` Passo 1 |
| Ricerca | P1 | Cosa esiste sul tema (3 concorrenti, 3 libri veri, cosa lodano e criticano i lettori), 2 o 3 nomi, l'angolo consigliato | `investigacion-y-contenido` Passo 1 e `brief-angulo-oferta` |
| Offerta e indice | P2 | Indice in 10-15 righe, ogni bonus in una riga, la modalità (versione breve di prova o libro completo), il prezzo se si vende | `brief-angulo-oferta` Passi 4 e 5 |
| Contenuto | P2B | Il «megaprompt»: cosa vende il libro e cosa no, cosa è vietato, cosa è obbligatorio, struttura, come si scrive | `investigacion-y-contenido` Passo 3 |
| Testo | PILOTA | Un capitolo campione completo in un PDF semplice. Con l'OK, il resto senza fermarsi | Scrive l'assistente; subagenti per capitolo se è lungo |
| Revisione | senza fermata | «Ho rivisto 12 capitoli: 0 parole vietate, 0 cambi di registro, 3 dati verificati con fonte» | Grep sui `.md` + il `traductor-nativo` se è in un'altra lingua |
| Palette e copertina | P3 | Una sola immagine con 3 opzioni A, B, C e una riga per opzione; poi la copertina scelta con la sua miniatura piccola (come si vede sul telefono) | Strumento di immagini; `tapas-y-mockups` |
| PDF | PDF | Il PDF (se pesa meno di 50 MB) e un foglio con tutte le pagine in miniatura | `herramientas/armar_pdf.md` (Markdown → HTML → PDF con il browser) |
| Bonus | BONUS | Il bonus 1 come campione; con l'OK, il resto | Stesso metodo, più breve |
| Pagina di vendita | L | Se si vende: `landing-de-venta` | |
| Consegna | FINALE | Dove sta il file finale, come lo riceve il cliente, il link provato senza accesso | `herramientas/entrega.md` |

## Come si scrive il testo

- **Un `.md` per capitolo** in `trabajos/<libro>/texto/`, con il megaprompt accanto. Ogni pagina o sezione sta in piedi da sola; un'idea per sezione.
- **Registro:** quello della scheda o quello del mercato (in italiano, tu o Lei). Mai mescolati.
- **Quello che si verifica, con fonte e data.** Strumenti, app, piani e prezzi di terzi cambiano: verificali sul sito ufficiale il giorno in cui scrivi e annota la data. Quello che scade in pochi mesi non si insegna.
- **Niente prezzi né importi con valuta** dentro il libro (invecchiano), salvo che il libro parli di quello.
- **Vietato:** quello che vieta il megaprompt (in temi di salute, soldi o corpo: cure, cifre di dimagrimento, tempi garantiti). **Obbligatorio:** l'avvertenza dove la chiede il megaprompt.
- **Ogni capitolo si controlla contro il megaprompt** prima del PDF: Grep delle parole vietate, dell'altro registro, dei numeri promessi.

## Il PDF (senza grafico)

1. Markdown → HTML con un CSS da libro (carattere leggibile, da 11 a 12 punti, margini ampi, titoli nella palette, riquadri per prompt o consigli).
2. HTML → PDF con il browser senza finestra (`chrome --headless --print-to-pdf`), con la copertina come prima pagina a tutta pagina.
3. Indice con numeri di pagina e segnalibri. Numeri di pagina messi in fase di montaggio, mai «stampati» in un'immagine.
4. Controllo: che il PDF si apra, che ci siano tutti i capitoli, che il totale di pagine e prompt torni con quello che dice la copertina.

`herramientas/armar_pdf.md` ha il passo dopo passo e il CSS di base perché l'assistente scriva lo script nella tua cartella (circa 60 righe di Python con quello che il tuo computer ha già, più il browser).

## Se è un regalo (lead magnet)

Lo stesso percorso, più corto: da 10 a 20 pagine, un solo tema, un solo risultato («l'elenco delle 7 cose da controllare prima di…»). P0, P2, PILOTA, P3, PDF, FINALE. Consegna: il link del PDF dietro un modulo che chiede l'e-mail (lo fa il tuo strumento di e-mail, con l'informativa privacy) o direttamente su WhatsApp.

## Tempi da dire all'inizio

- Una guida di circa 60 pagine di testo, con copertina e PDF: un giorno di lavoro dell'assistente se le risposte arrivano in fretta.
- Con un'illustrazione per pagina: 2 o 3 giorni e centinaia di immagini (ognuna guardata a grandezza piena).
- Il collo di bottiglia è l'attesa alle fermate, non la produzione: schede brevi, una decisione per messaggio.

## Riprendere

«continuiamo con [libro]» → leggi `estado.md`, aggiorna la tabella e manda la scheda: cosa è fatto, quale fermata è aperta, cosa serve.
