---
name: profesion-arquitecto
description: Il quotidiano di un architetto, di uno studio o di un'impresa edile con il suo assistente. Relazioni tecniche, computi metrici e preventivi per categoria di lavoro, norme edilizie con l'articolo citato, l'e-mail difficile di cantiere (varianti, ritardi), dalla prima riunione alla proposta di onorario, andamento dei lavori, ogni progetto trasformato in contenuto. La attiva empezar quando la professione è architetto o edilizia. La responsabilità tecnica è tua.
---

# Architettura ed edilizia: meno tempo su relazioni ed e-mail di cantiere, più tempo a progettare

L'assistente brilla nella parte che nessuno ti ha insegnato a goderti: relazioni tecniche, preventivi, norme edilizie e la comunicazione difficile in cantiere. Tu gli dai i dati tecnici e lui ti restituisce il documento pronto da rifinire.

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Cosa fai (progettazione, direzione lavori, costruzione, ristrutturazioni, interior design) e a che scala.
- Come ti fai pagare (percentuale sull'opera, al m², per fase, a ore) e cosa include ogni fase.
- Il regolamento edilizio e le norme tecniche del piano urbanistico del tuo Comune (si caricano in `referencias/` perché l'assistente citi gli articoli).
- I tuoi modelli: la tua relazione tecnica migliore, la struttura del tuo computo metrico, la tua proposta di onorario (anonimizzati, in `referencias/`).
- Le situazioni di cantiere più difficili da comunicare (varianti e lavori extra, ritardi, cambi del cliente).

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Relazione tecnica | Prompt 1, con il tuo modello come riferimento |
| Computo e preventivo | Prompt 2: la struttura completa per categoria con le unità; quantità e prezzi li metti tu |
| Norme edilizie | Prompt 3: con numero di articolo e pagina, per verificare in pochi secondi |
| L'e-mail difficile | Prompt 4: professionale, empatica e ferma, con una versione breve per WhatsApp |
| Cliente nuovo | Prompt 5: dagli appunti della riunione alla proposta con «cosa non è incluso» |
| Andamento dei lavori | Il resoconto settimanale al cliente: avanzamento, prossimi passi, decisioni che ti servono da lui, come bozza |
| Pagamenti per fase | `cobros.csv` con ogni stato di avanzamento lavori (SAL) o fase |
| Contenuti | Prompt 6: ogni progetto finito, un mese di post (`contenido-organico`) |

## Prompt pronti

**1 · Relazione tecnica professionale**
> Scrivi la relazione tecnica di [progetto, per esempio: una casa unifamiliare di 180 m² su due piani]. Dati tecnici: [localizzazione, programma funzionale, sistema costruttivo, finiture, impianti, criteri progettuali]. Tono tecnico e professionale ma chiaro, adatto a [il Comune / il cliente / un concorso]. Struttura: inquadramento, concept, materiali, impianti. Non inventare dati tecnici: lascia [tra parentesi quadre] quello che manca. Usa questa mia relazione come modello di stile: [incolla]

**2 · Computo e preventivo per categoria**
> Dammi la struttura del computo metrico e del preventivo per categoria di lavoro per [tipo di opera, per esempio: un ampliamento di 60 m² con bagno e cucina]. Includi tutte le categorie e le voci tipiche con la loro unità (m², m³, m lineare, cad., a corpo). Lascia le quantità [tra parentesi quadre]. Una tabella per categoria, con subtotali e una voce di imprevisti. Alla fine: quali voci si dimenticano di solito in questo tipo di opera?

Quell'ultimo elenco da solo ripaga la giornata.

**3 · Norme edilizie con l'articolo citato**
> Ti carico il regolamento edilizio e le norme tecniche del piano urbanistico di [Comune]. Per un lotto di [dimensioni] in zona [zona urbanistica], dimmi: indici di copertura e di edificabilità, altezza massima, distanze obbligatorie, destinazioni d'uso ammesse e dotazione di parcheggi. Ogni risposta con il numero di articolo e la pagina in cui si trova.

Citare l'articolo non si discute: ti permette di verificare in pochi secondi e ti copre con il Comune.

**4 · L'e-mail difficile di cantiere**
> Scrivi un'e-mail a [cliente / impresa] su [situazione, per esempio: un lavoro extra non previsto per un rinforzo strutturale]. Contesto: [cosa è successo, importi, tempi]. Obiettivo: [cosa mi serve che succeda]. Tono professionale ed empatico ma fermo: senza scusarsi troppo e senza lasciare dubbi sui prossimi passi. Dammi anche una versione breve per WhatsApp.

**5 · Dalla riunione alla proposta**
> Questi sono i miei appunti della riunione con un potenziale cliente: [incolla]. Prepara una proposta di servizi professionali: 1) cosa ha bisogno il cliente, con le sue parole, 2) portata per fasi, 3) cosa è incluso e cosa no, 4) onorari e condizioni di pagamento [dalla scheda o tra parentesi quadre]. Tono professionale e cordiale, una pagina.

Il punto «cosa non è incluso» ti risparmia l'80 % delle discussioni future.

**6 · Il tuo progetto trasformato in contenuto**
> Ho finito questo progetto: [descrizione breve, sfide, soluzioni, materiali]. Dammi 3 post per Instagram: 1) la storia del progetto (problema → soluzione), 2) un dettaglio tecnico spiegato in modo semplice, 3) il prima e dopo centrato sul cliente. Ognuno con un gancio d'apertura, da 5 a 8 righe di testo e hashtag del settore. Niente prezzi.

**7 · Resoconto settimanale del cantiere**
> Con questi appunti della settimana [incolla], prepara il resoconto per il cliente: avanzamento per categoria (in %), cosa si è fatto, cosa viene dopo, decisioni che mi servono da lui con una scadenza e foto consigliate. Tono chiaro, senza gergo inutile, una pagina.

## Messaggi tipici

- **Richiesta nuova:** «Grazie per averci scritto. Per orientarti mi serve: [cosa vuoi fare, dove, superficie indicativa, se hai disegni, tempi e budget stimato]. Con questo possiamo fissare un sopralluogo o una riunione.»
- **Sopralluogo:** «Ti confermo il sopralluogo di [giorno] alle [ora] in [indirizzo]. Se hai disegni o foto, mandameli prima.»
- **Lavoro extra (WhatsApp):** «[nome], è emerso [situazione] che non era nel preventivo. Comporta [importo e giorni]. Ti mando il dettaglio per e-mail; mi serve il tuo OK entro il [data] perché il cantiere non si fermi.»
- **Stato di avanzamento:** «Ecco il SAL della fase [n] per [importo], con il dettaglio dell'avanzamento. Scade il [data].»

## Cosa non si fa mai

- **Non lasciare che inventi dati tecnici:** dagli misure, materiali e sistema costruttivo, o chiedigli di lasciare le parentesi quadre.
- **Mai usare la norma che «ricorda»:** sempre il regolamento in vigore del tuo Comune caricato come file, e la citazione verificata.
- I calcoli strutturali e degli impianti spettano ai professionisti competenti: l'assistente non sostituisce un calcolo né firma un disegno. Pratiche edilizie (CILA, SCIA, permesso di costruire) e asseverazioni sono tue.
- Le e-mail difficili si leggono due volte prima di inviarle: l'assistente scrive la bozza, il tono finale con il tuo cliente lo decidi tu.
- Niente foto di progetti dei clienti sui social senza il loro permesso.

## Questa settimana

Ogni documento di testo dello studio (relazione, e-mail di cantiere, proposta) parte dall'assistente. Tu disegni e decidi; lui scrive la prima bozza.
