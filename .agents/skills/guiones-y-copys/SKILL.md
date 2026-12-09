---
name: guiones-y-copys
description: Scrive copioni di video brevi (annunci, reel) in segmenti di massimo 10 secondi e i testi degli annunci (testo principale, titolo, descrizione), partendo da un angolo validato e con la voce del cliente. Usala quando dicono «scrivi il copione», «fai il testo», «il testo dell'annuncio», «5 testi per X», «ganci nuovi», «passa questo copione a [registro o lingua]», «rivedi questo copione». Lascia tutto in trabajos/ e non mette mai il prezzo nel video.
---

# Copioni e testi

Un video che vende è breve, parla come la gente e racconta la trasformazione. Questa Skill scrive il copione a segmenti, il testo a schermo e il testo dell'annuncio. L'angolo non si inventa qui: viene da `brief-angulo-oferta` (o dall'annuncio che ti vende già).

## Cosa entra

| Codice | Richiesta | Uscita |
|---|---|---|
| G1 | I copioni di una serie (da 3 a 5 video) | `trabajos/<producto>/guiones.md`, una tabella per video |
| G2 | Il testo dell'annuncio per i pezzi nuovi | testo, titolo e descrizione, pronti da incollare |
| G3 | Passare un copione o un testo a un altro registro o lingua | la versione nuova, rivista dal `traductor-nativo` |
| G4 | Rivedere un copione scritto da un altro | la lista di controllo con quello che non va |

## Non si discute

1. **Ogni prodotto copia il suo vincente.** Se hai già un video che ha venduto, la sua struttura è il modello; non uno generico. «Non ascoltare me: ascolta quello che vende.»
2. **Angolo e formato validati**, non ripetuti tra i video di una serie. Cambiare solo il gancio non è un video nuovo.
3. **Niente prezzo** nella voce, nel testo a schermo o nel testo dell'annuncio. Il prezzo sta nella pagina.
4. **Chiamata all'azione esatta alla fine e niente dopo:** «Tocca il pulsante qui sotto per [quello che succede]». Se avanza tempo, l'IA del video lo riempie con frasi sue: il copione finisce lì.
5. **Un solo registro per pezzo** (in italiano, tu o Lei). Mai mescolati.
6. **Niente di inventato:** né cifre di guadagno, né conti alla rovescia, né «migliaia di persone» se non è vero. Quello che il copione nomina (una funzione, una pagina, un risultato) deve esistere nel prodotto.
7. **Non affermare la situazione di chi guarda** («tu che sei pieno di debiti»): le piattaforme lo rifiutano. Il dolore si racconta in generale, in terza persona o in prima persona del personaggio.
8. **Tono positivo:** «far rendere ogni euro», mai insulti né umiliazioni.

## G1 · Il copione a segmenti

### Passo 1 · Leggere il modello

- Il video vincente del prodotto (trascrizione con `transcribir-video`, fotogrammi chiave) o, se non c'è, i 3 vincenti dei concorrenti che fanno pubblicità da più tempo.
- Il brief e la voce del cliente (`brief-angulo-oferta`): il gancio e l'obiezione escono da una frase [V] quasi testuale.
- Il prodotto: tutto quello che si nomina si verifica.

### Passo 2 · Le misure

- **Segmenti di massimo 10 secondi** (quello che le IA di video generano per ripresa): in italiano parlato naturale, **da 26 a 29 parole per segmento**; in spagnolo, da 28 a 31; in inglese, da 25 a 28; in portoghese, fino a 23. Con meno, l'IA riempie; con di più, parla a scatti.
- Totale: da 85 a 115 parole in 25-35 secondi. Anche un video di 10 secondi può vendere.
- **I numeri in lettere in quello che si dice** («sessantadue anni») e in cifre nel testo a schermo.
- **Frasi intere per segmento:** si taglia dove una persona farebbe una pausa, non ogni 5 parole.

### Passo 3 · La struttura (se non c'è un modello tuo)

Le cinque che si ripetono di più nei video che vendono, per dare un nome alla riga della serie:

| Modello | Struttura |
|---|---|
| **Testimonianza con professione** | «Sono X, [professione]» → raccomandazione → 2 o 3 compiti concreti che ha risolto → obiezione («quelli come me, che non sono pratici di computer») → facilità → chiamata all'azione |
| **Contrasto ingiusto** | Due persone, stesso problema, una ci mette un pomeriggio e l'altra 10 minuti → cosa usa la seconda → chiamata all'azione |
| **Convinzione che frena** | «Pensavo che non fosse per me» → il giorno in cui ha provato → risultato → chiamata all'azione |
| **Errore che costa caro** | Cosa succede quando lo si fa male (in generale) → non era colpa tua → come evitarlo → chiamata all'azione |
| **Prima il valore** | Un consiglio utile completo in 15 s → «questo è uno dei 40 che trovi in…» → chiamata all'azione |

Tre cose compaiono spesso nei video che vendono: l'obiezione di capacità tolta di mezzo («senza sapere niente, seguendo i passi»), la trasformazione e il metodo (non l'elenco delle funzioni) e una voce in prima persona o in seconda persona diretta, mai aziendale («nella nostra azienda offriamo…» non funziona).

### Passo 4 · Scrivere

La tabella di ogni video:

```
## <PRODOTTO · angolo · formato · registro>
Angolo: <una riga> · Viene da: <vincente proprio / concorrente / voce del cliente> · Voce: <età, sesso, tono, accento>

| Segmento | Durata | Dice (testo esatto) | Parole | Testo a schermo | Cosa si vede |
|---|---|---|---|---|---|
| T1 gancio | 10 s | ... | 27 | ... | persona, selfie |
| T2 | 10 s | ... | 28 | ... | prodotto + persona piccola |
| T3 chiusura | 10 s | ... Tocca il pulsante qui sotto per scaricarla. | 26 | TOCCA IL PULSANTE QUI SOTTO 👇 | persona |

Nominato del prodotto: <cosa> → <dove sta>
```

- **Il gancio (da 0 a 3 s)** ferma il pollice: una frase [V] della voce del cliente, un'affermazione concreta, un contrasto visibile. Niente logo né presentazione nei primi 3 secondi.
- **La colonna «Testo a schermo» ha solo il testo letterale che si vedrà.** Dimensione o enfasi vanno in «Cosa si vede» (se scrivi «ENORME» per indicare la dimensione, l'IA lo disegna).
- **Sei uscito dal tuo mercato** se compaiono parole come «imprenditore», «scalare», «libertà finanziaria» in un prodotto il cui pubblico non parla così.
- La stessa descrizione di voce e di persona in tutti i segmenti dello stesso video.

### Passo 5 · Controllare prima di consegnare

La lista di controllo della sezione finale, una per video. Quello che non si è potuto scrivere si dice con il motivo; non si perde in silenzio.

## G2 · Il testo dell'annuncio

- **Prima guarda quale testo vende oggi** per quel prodotto. Se c'è, si parte da lì (riletto con l'offerta di oggi). Se no, la formula:
  - Prima riga: il nome del prodotto come comando + un beneficio, prima del «altro». Niente di tiepido e niente domande tipo «vuoi…?».
  - Il problema raccontato in generale (il pomeriggio che se ne va, i soldi che si prende un altro), mai affermando qualcosa sulla persona.
  - La soluzione con quello che include davvero: elenco ✅, i regali, il totale.
  - La riga di fiducia: «💳 Pagamento unico · ⚡ Accesso immediato · 🛡️ Garanzia di 7 giorni» (adattata alla tua offerta vera).
  - Chiusura: «👉 Tocca il pulsante qui sotto per…».
- Titolo: fino a 40 caratteri. Testo principale: il gancio nei primi 125.
- **Attenzione:** niente prezzo; niente `**` (le piattaforme non li formattano); urgenza solo se è vera; prova sociale solo con un numero vero; niente tic da IA («Non è X, è Y», «Il risultato?», «al livello successivo»); le varianti di una serie non iniziano allo stesso modo.
- **Il link dell'annuncio** è la pagina di vendita, non il download.

## G3 · A un altro registro o lingua

- In italiano, dal tu al Lei: hai → ha, tocca → tocchi, scrivimi → mi scriva, il tuo → il Suo. Scegli uno e tienilo dall'inizio alla fine, anche nella chiamata all'azione.
- Se esiste già una versione in quel registro, si usa testuale.
- Quello che non è testo si adatta anche: valute, nomi, città, strumenti che la gente usa lì.
- Lo rivede il `traductor-nativo`; il genere grammaticale di parole come «guida» o «corso» resta coerente in tutto il video.

| Lingua | Forma di cortesia | Chiamata all'azione detta |
|---|---|---|
| Italiano | tu | Tocca il pulsante qui sotto per scaricarla. |
| Italiano | Lei | Tocchi il pulsante qui sotto per scaricarla. |
| Inglese | you | Tap the button below to download it. |
| Spagnolo neutro | tú | Toca el botón de abajo para descargarla. |
| Tedesco | du | Tippe unten auf den Button, um sie herunterzuladen. |
| Portoghese (BR) | você | Toque no botão abaixo para baixar. |

## Lista di controllo (si spunta per video)

- [ ] Angolo con la sua fonte; nessuno ripete un altro della serie.
- [ ] Struttura del vincente del prodotto (o uno dei 5 modelli, dicendo quale).
- [ ] Da 26 a 29 parole per segmento di 10 s in italiano; numeri in lettere.
- [ ] Gancio in 3 s, da una frase vera di un cliente; niente logo all'inizio.
- [ ] Obiezione di capacità tolta; trasformazione e metodo; voce mai aziendale.
- [ ] Ogni promessa esiste nel prodotto. Niente di inventato.
- [ ] Testo a schermo con il testo letterale; chiamata all'azione esatta alla fine e niente dopo.
- [ ] Niente prezzo, niente «pagamento unico» o «accesso immediato» nel video (sì nel testo dell'annuncio).
- [ ] Un solo registro. Niente che affermi la situazione di chi guarda.
- [ ] Testo: nome + beneficio nella prima riga, niente prezzo, niente `**`, link alla pagina.
