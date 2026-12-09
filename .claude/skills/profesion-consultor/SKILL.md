---
name: profesion-consultor
description: Il quotidiano di un consulente, advisor o mentore indipendente con il suo assistente. Diagnosi iniziale, una proposta che chiude (il suo problema con le sue parole), preventivi a progetto o a canone, verbali e follow-up di ogni cliente, relazioni che si capiscono, preparazione delle riunioni, elenco dei potenziali clienti, pagamenti per traguardo e contenuti che mostrano criterio. La attiva empezar quando la professione è consulente o advisor.
---

# Consulenza: vendere criterio, non ore

Un consulente vive di tre documenti: la proposta che chiude, la relazione che si capisce e il verbale che tiene l'ordine. E di un'abitudine: il follow-up. L'assistente fa i tre documenti e non si dimentica il follow-up.

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Su cosa fai consulenza, che tipo di cliente (dimensione, settore) e il risultato tipico che ottieni.
- Come ti fai pagare (progetto, mensile, a ore, a risultato) e cosa include ogni formula.
- Il tuo metodo in 3-5 passi (quello che ripeti con ogni cliente): è il tuo «meccanismo con un nome».
- I tuoi modelli: proposta, relazione, verbale.
- Quante proposte mandi al mese e quante si chiudono.

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Prima riunione | Prompt 1: la guida di domande per la diagnosi |
| Proposta | Prompt 2: lo stesso giorno della riunione, con il suo problema con le sue parole |
| Verbale di ogni riunione | `resumen-de-reunion` → `plantillas/acta-de-reunion.md`, con chi fa cosa |
| Relazione mensile o finale | Prompt 3: il riassunto in 3 frasi, cosa si è fatto, cosa si è ottenuto, cosa viene dopo |
| Elenco dei potenziali clienti | `clientes-privado/seguimiento.csv`: potenziale cliente, proposta inviata, follow-up a 3 e 7 giorni |
| Preparare una riunione | Prompt 4: ultime e-mail e verbali precedenti → cosa portare, cosa chiedere |
| Pagamenti per traguardo | `cobros.csv` |
| Contenuti | Prompt 5: un'idea a settimana che mostri criterio, senza regalare tutto il metodo |

## Prompt pronti

**1 · La diagnosi iniziale**
> Prepara la guida di domande per la prima riunione con un potenziale cliente del settore [settore] che arriva per [problema apparente]: 12 domande in ordine (situazione attuale con numeri, cosa ha provato, cosa gli costa fatica, cosa succederebbe se non cambiasse niente, chi decide, tempi e budget), con cosa ascoltare in ogni risposta. E i 3 segnali che non è un cliente per me.

**2 · La proposta che chiude**
> Con questi appunti della riunione [incolla], prepara la proposta: 1) diagnosi della sua situazione con le sue parole, 2) cosa otterremo (un risultato concreto e misurabile), 3) come: il mio metodo in [N] passi con cosa succede in ciascuno, 4) consegne e tempi, 5) cosa mi serve da lui, 6) investimento [dalla scheda o tra parentesi quadre] e condizioni di pagamento, 7) prossimo passo con una data. Una o due pagine, professionale, senza riempitivi.

La «diagnosi con le sue parole» è quella che chiude: il cliente sente che lo hai ascoltato.

**3 · Una relazione che si capisce**
> Dati del periodo [incolla: cosa si è fatto, metriche, confronto]. Prepara la relazione per il cliente: 1) riassunto in 3 frasi senza gergo, 2) cosa si è fatto, 3) che risultati ci sono stati e perché, 4) cosa abbiamo sistemato, 5) piano del periodo successivo, 6) cosa mi serve da lui. Una pagina. Il cliente non è un tecnico: ogni metrica spiegata o fuori.

**4 · Preparare la riunione**
> Domani ho una riunione con [cliente]. Con il verbale precedente [incolla] e queste e-mail [incolla], dimmi in 10 righe: cosa resta in sospeso da ciascuna parte, cosa devo portare, cosa devo chiedergli, quale tema può essere difficile e come lo affronto, e le 3 domande che aprono la riunione.

**5 · Contenuti che mostrano criterio**
> Per [il mio tema], dammi 4 post per questa settimana: un errore che vedo spesso in [tipo di cliente] e come lo evito, un mini caso (anonimizzato) con il prima e dopo, una domanda che faccio sempre in una diagnosi e perché, e un'opinione fondata su [tendenza]. Da 5 a 8 righe ciascuno, prima il gancio, senza vendere in 3 su 4.

**6 · L'avvocato del diavolo**
> Questa è la mia raccomandazione per [cliente]: [incolla]. Fai l'avvocato del diavolo: 5 motivi per cui potrebbe fallire, quale informazione mi manca per esserne sicuro e cosa gli direbbe un mio concorrente. Senza ammorbidire.

## Messaggi tipici

- **Dopo la prima riunione:** «Grazie per il tempo di oggi. Come concordato, ti mando la proposta il [data]. Se nel frattempo ti viene in mente qualcosa, scrivimi.»
- **Follow-up della proposta (giorno 3):** «Ciao [nome], sei riuscito a guardare la proposta? Se c'è qualcosa da sistemare o un dubbio, lo vediamo in 15 minuti quando vuoi.»
- **Follow-up (giorno 7, l'ultimo):** «Ti scrivo un'ultima volta su questo per non disturbarti: se non è il momento, lo capisco e sono qui quando ti serve. Se lo è, partiamo quando dici tu.»
- **Pagamento per traguardo:** «Abbiamo chiuso [traguardo]. Ecco la fattura del [X %] per [importo], con scadenza il [data].»

## Cosa non si fa mai

- **Dati dei clienti e i loro numeri solo in `clientes-privado/`.** Nei contenuti, i casi si anonimizzano, e con permesso se sono riconoscibili.
- **Mai promettere in una proposta un risultato che non dipende da te**; si promette il lavoro e il risultato si stima con le sue ipotesi.
- Le raccomandazioni che toccano soldi, tasse o questioni legali di un cliente si verificano con il professionista competente.
- Riservatezza: quello che ti racconta un cliente non alimenta i contenuti o la proposta di un altro.
- L'assistente prepara; la raccomandazione finale e la firma sono tue.

## Questa settimana

Manda la proposta lo stesso giorno della riunione, con il Prompt 2. La velocità di risposta chiude più del prezzo.
