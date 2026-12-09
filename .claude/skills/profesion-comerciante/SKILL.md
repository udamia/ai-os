---
name: profesion-comerciante
description: Il quotidiano di un negoziante, di un negozio o di un distributore con il suo assistente. Rispondere su WhatsApp a domande di prezzo e disponibilità, descrizioni dei prodotti, promozioni che non regalano margine, ordini ai fornitori, controllo di magazzino e margini in un foglio, recensioni, contenuti di prodotto, incassi e spedizioni. La attiva empezar quando la professione è negoziante o negozio.
---

# Commercio: ogni domanda con risposta e ogni vendita con margine

In un negozio l'assistente vale per tre cose: rispondere in fretta alle domande ripetute (prezzo, disponibilità, spedizione), scrivere quello che vende (descrizioni, promozioni, post) e tenere i numeri a portata di mano (margine, magazzino, quanto ti devono i clienti che comprano a credito).

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Cosa vendi, quanti prodotti e se hai un catalogo (foglio, negozio online, listino stampato).
- Canali: negozio fisico, WhatsApp, negozio online, social, marketplace.
- Spedizioni: zone, costi, tempi, ritiro in negozio.
- Metodi di pagamento, rate, sconti per contanti o per quantità, regola dei cambi.
- Fornitori principali e ogni quanto riassortisci.
- Il margine indicativo per famiglia di prodotti (perché le promozioni non regalino soldi).

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| «Quanto costa? Ce l'hai?» | `whatsapp/mis-respuestas.md` con i prezzi fissi della scheda e del catalogo; la disponibilità la confermi tu, o il flusso legge il tuo foglio |
| Descrizioni dei prodotti | Prompt 1: benefici, misure, per chi è, con il tuo tono |
| Promozioni | Prompt 2: con il margine sotto gli occhi, mai sotto costo |
| Ordini ai fornitori | Prompt 3: dal tuo foglio di magazzino a un ordine in ordine |
| Riassortimento | Un avviso nel giro del mattino quando un prodotto scende sotto il minimo (se tieni il magazzino in un foglio) |
| Recensioni e post | `plantillas/resenas.md`, `contenido-organico` (un contenuto per prodotto, con un uso vero) |
| Conti dei clienti | `cobros.csv` per cliente; un sollecito cordiale |
| Cambi e reclami | La regola della scheda, applicata uguale a tutti; quello che esce dal normale, a te (`reclamos-y-devoluciones`) |

## Prompt pronti

**1 · Una descrizione che vende**
> Scrivi la descrizione di [prodotto] per [negozio online / catalogo WhatsApp / post]: per chi è, quale problema risolve o a quale momento si accompagna, 3 caratteristiche trasformate in benefici, misure o dati tecnici, come si cura, cosa include. Tono della mia scheda. Due versioni: una di 4 righe e una di 10. Senza esagerare e senza caratteristiche inventate.

**2 · Una promozione che non regala margine**
> Voglio fare una promozione su [prodotto o famiglia] per [motivo: una ricorrenza, merce ferma, un lancio]. Il mio costo è [x], il mio prezzo [y]. Proponimi 3 meccaniche (per esempio: 2x1 su quello che ho in eccesso, un abbinamento con un prodotto ad alto margine, sconto per quantità), con il margine che lascia ciascuna e quante unità devo vendere perché convenga. Testo per WhatsApp e per un post. Niente «ultimi pezzi» se non è vero.

**3 · Ordine a un fornitore**
> Con questo foglio di magazzino [incolla: prodotto, giacenza attuale, minimo, vendite del mese] prepara l'ordine a [fornitore]: cosa ordinare, quanto (per coprire [N] settimane secondo le vendite) e l'e-mail o il messaggio al fornitore con l'ordine per codice. Segnala quello che è sotto il minimo.

**4 · Foglio di margini e magazzino**
> Dammi un foglio semplice per tenere magazzino e margini nel mio negozio: colonne esatte, formule pronte da incollare in Excel o in Fogli Google (margine per prodotto, rotazione, avviso di minimo), come aggiornarlo in 10 minuti a settimana e i 3 allarmi che dovrei guardare ogni mese.

**5 · Rispondere a un reclamo su un prodotto**
> Un cliente scrive: «[incolla, senza il suo nome]». La mia regola dei cambi è [dalla scheda]. Scrivi la risposta: riconosci, applica la regola con chiarezza, offri la soluzione concreta (cambio, rimborso, riparazione) e il passo successivo. Tono calmo, 5 righe, per WhatsApp.

**6 · Contenuti di prodotto**
> Per [prodotto], dammi 4 idee di post con un uso vero: come si usa, per chi è, un errore frequente quando lo si sceglie, prima e dopo o un confronto onesto. Ognuno con gancio, da 4 a 6 righe di testo e quale foto o video fare con il telefono. Niente prezzo (va in privato).

## Messaggi tipici

- **Prezzo e disponibilità:** «Ciao! [Prodotto] costa [prezzo]. Lo abbiamo in [colori/taglie/varianti]. Spedizione a [zona] [costo e tempi] oppure lo ritiri in [indirizzo]. Te ne metto da parte uno?»
- **Senza disponibilità:** «È appena finito. Ne arrivano verso il [data indicativa]; se vuoi, ti avviso appena arriva. Intanto ho [alternativa].»
- **Conferma dell'ordine:** «Fatto: [prodotto × quantità] per [totale]. Pagamento con [metodo]. Lo spediamo [giorno] con [corriere] e ti mandiamo il codice di tracciamento.»
- **Conto del cliente:** «Ciao [nome], ti ricordo il saldo di [importo] del [data]. Puoi pagare con [metodi]. Grazie!»
- **Cambio:** «Sì, hai [tempo] per cambiarlo con lo scontrino e senza averlo usato. Portalo quando vuoi oppure organizziamo il ritiro.»

## Cosa non si fa mai

- **Prezzi solo dalla scheda o dal catalogo.** L'assistente non «stima» mai un prezzo né promette uno sconto che non hai dato.
- **Disponibilità:** il bot non conferma la disponibilità se non legge il tuo foglio in tempo reale; dice «te lo confermo a breve».
- Promozioni da «ultimi pezzi» o «solo oggi» solo se sono vere: il Codice del consumo le regola e i clienti se ne accorgono. Per le vendite online vale anche il diritto di recesso.
- La regola dei cambi si applica uguale a tutti; le eccezioni le decidi tu.
- I dati della carta non si chiedono né si conservano su WhatsApp.
- Scontrini, fatture e incassi li fai tu o il tuo sistema; l'assistente prepara, non incassa.

## Questa settimana

Prepara le risposte rapide di WhatsApp per i tuoi 10 prodotti più richiesti. Conta a quante domande hai risposto con una scorciatoia.
