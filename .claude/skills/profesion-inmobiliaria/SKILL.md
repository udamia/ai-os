---
name: profesion-inmobiliaria
description: Il quotidiano di un'agenzia immobiliare o di un agente con il suo assistente. Annunci che vendono, risposte alle richieste dai portali e da WhatsApp, fissare e confermare le visite, seguire i potenziali clienti, resoconti al proprietario, documenti di una compravendita come bozza, gestione degli affitti (scadenze, aggiornamenti del canone, segnalazioni degli inquilini). La attiva empezar quando la professione è immobiliare.
---

# Immobiliare: nessuna richiesta senza risposta, nessuna visita senza conferma

Le trattative immobiliari si perdono per il tempo di risposta: chi scrive a tre agenzie va con quella che ha risposto prima e meglio. L'assistente risponde alle domande ripetute, fissa le visite, segue ogni potenziale cliente e fa il resoconto al proprietario.

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Cosa fai: vendite, affitti, gestione, valutazioni, nuove costruzioni.
- Zone e tipo di immobili.
- Provvigioni secondo la legge e gli usi locali, e cosa paga ciascuna parte.
- Quali documenti chiedi per affittare (garanzie, redditi) e per vendere (atto di provenienza, visura e planimetria catastale, APE, spese condominiali).
- I portali dove pubblichi e da dove arrivano le richieste.
- Quante richieste a settimana e quante visite finiscono in una trattativa.

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Un annuncio | Prompt 1: titolo, descrizione che vende, dati certi, quali foto fare |
| Richieste dai portali e da WhatsApp | `whatsapp/mis-respuestas.md`: disponibilità, prezzo, spese, requisiti, fissare una visita |
| Visite | Conferma il giorno prima; dopo la visita, il messaggio di follow-up |
| Seguire i potenziali clienti | `clientes-privado/seguimiento.csv` con `proximo_paso`; l'avviso del mattino ti dice a chi scrivere |
| Resoconto al proprietario | Prompt 3: richieste, visite, cosa ha detto la gente, cosa sistemare |
| Documenti | Prompt 4: l'elenco di quello che manca e il messaggio al cliente |
| Affitti | Scadenze e aggiornamenti del canone in `cobros.csv`; segnalazioni degli inquilini con la risposta tipo e l'avviso al proprietario |
| Valutazione | Prompt 5: la struttura della relazione con i comparabili che compili tu |

## Prompt pronti

**1 · L'annuncio**
> Prepara l'annuncio di [tipo di immobile] in [zona]: dati certi [m², locali, anno di costruzione, esposizione, spese condominiali, stato, classe energetica], e quello che non c'è nella scheda [luce, vista, quartiere, cosa c'è vicino]. Scrivi: 1) un titolo di massimo 60 caratteri che metta prima la cosa migliore, 2) la descrizione per i portali (da 120 a 180 parole, per chi è, com'è viverci, niente aggettivi vuoti), 3) la versione breve per WhatsApp, 4) l'elenco delle 10 foto da fare e in che ordine mostrarle. Non inventare niente.

**2 · Rispondere a un potenziale cliente**
> Un interessato chiede «[incolla, senza il suo nome]» su [immobile]. Rispondi in 4 righe: la risposta concreta (disponibilità, prezzo, spese, requisiti della scheda), una domanda che qualifica (per quando, quante persone, che garanzia) e l'offerta di una visita con due opzioni di orario.

**3 · Resoconto al proprietario**
> Con questi dati delle ultime 2 settimane [richieste, visite, commenti dei visitatori, prezzi di immobili simili], prepara il resoconto per il proprietario di [immobile]: cosa è successo in numeri, cosa ha detto la gente (raggruppato, senza nomi), come sta il prezzo rispetto al mercato e una raccomandazione concreta (mantenere, ritoccare il prezzo, migliorare le foto, piccole riparazioni). Tono onesto e rispettoso, una pagina.

**4 · Documenti di una trattativa**
> Per [l'affitto / la vendita] di [tipo di immobile] in Italia, elenca i documenti che di solito si chiedono a ciascuna parte e il messaggio per chiederli a [inquilino / acquirente / proprietario], con le scadenze. Lascia [tra parentesi quadre] quello che dipende da norme locali, che verifico io.

**5 · Struttura di una valutazione**
> Prepara la struttura di una relazione di stima per [immobile]: descrizione, metodo (comparabili, con la tabella perché io inserisca [N] immobili simili con i loro dati), correzioni, valore suggerito con una forbice e ipotesi. Linguaggio chiaro per il proprietario. I numeri li metto io.

**6 · Segnalazione di un inquilino**
> Un inquilino segnala «[problema, per esempio: una perdita d'acqua]». Scrivi: 1) la risposta all'inquilino (cosa si farà e quando), 2) l'avviso al proprietario con la proposta (chi paga secondo il contratto, preventivo da chiedere), 3) il messaggio all'artigiano se serve. Tono di chi risolve.

## Messaggi tipici

- **Richiesta dal portale:** «Ciao! Sì, [immobile] è disponibile. [Prezzo / canone], spese condominiali [importo], [requisito principale]. Per quando ti serve e quante persone sareste? Te lo posso far vedere [giorno e ora] o [giorno e ora].»
- **Conferma della visita:** «Ti confermo la visita in [indirizzo] domani, [giorno] alle [ora]. Ci vediamo davanti al portone. Se non riesci, avvisami qui.»
- **Dopo la visita:** «Cosa ne pensi di [immobile]? Se ti interessa, ti mando i requisiti per la proposta; se no, dimmi cosa cerchi e ti avviso quando arriva qualcosa di simile.»
- **Scadenza dell'affitto:** «Ciao [nome], ti ricordo che il canone di [mese] scade il [giorno]. Importo: [importo]. Modalità di pagamento: [scheda].»
- **Aggiornamento del canone:** «Secondo il contratto, da [mese] il canone si aggiorna a [importo] ([indice ISTAT o clausola]). In allegato il dettaglio.»

## Cosa non si fa mai

- **Mai inventare dati dell'immobile** (m², spese, anno, stato, classe energetica): quello che manca si chiede o si lascia vuoto.
- **Provvigioni, garanzie e contratti** seguono la legge e gli usi del luogo; quello che scrive l'assistente è una bozza e la rivede l'agente abilitato o il notaio.
- Un immobile non si promette a due interessati; la proposta d'acquisto o di locazione è un tuo processo.
- I dati di inquilini, proprietari e garanti solo in `clientes-privado/`.
- Pubblicità: niente foto di altri immobili, niente «occasione unica» se non lo è, niente discriminazioni nei requisiti (quello che la legge vieta, è vietato).

## Questa settimana

Carica in `seguimiento.csv` ogni potenziale cliente vivo con il suo prossimo passo. L'avviso del mattino ti dice a chi scrivere ogni giorno.
