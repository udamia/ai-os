---
name: profesion-oficios
description: Il quotidiano di un elettricista, idraulico, caldaista, imbianchino, tecnico di elettrodomestici, giardiniere o qualsiasi mestiere che va a domicilio, con il suo assistente. Rispondere su WhatsApp mentre sei al lavoro, un preventivo rapido con materiali e manodopera, fissare e confermare i sopralluoghi, il messaggio «sto arrivando», farsi pagare a lavoro finito, la garanzia del lavoro, promemoria di manutenzione, recensioni e foto del prima e dopo. La attiva empezar quando la professione è un mestiere.
---

# Mestieri: il telefono risponde mentre lavori

Chi lavora con le mani non può rispondere a WhatsApp ogni cinque minuti, e ogni domanda senza risposta è un lavoro che si prende un altro. L'assistente risponde alle domande ripetute, prepara il preventivo al momento, fissa i sopralluoghi e ti ricorda di incassare.

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Cosa fai esattamente e cosa no (per esempio: impianti sì, opere murarie no).
- Zona che copri e costo dell'uscita o del sopralluogo (e se si sconta dal lavoro).
- Prezzi di riferimento dei lavori più frequenti (a ora, a punto, a metro, a lavoro fisso) e come preventivi i materiali.
- Orari, urgenze (se le prendi e quanto costano) e i giorni in cui non lavori.
- La garanzia che dai e per quanto tempo.
- Abilitazione o certificazione se il tuo mestiere la richiede (gas, impianti elettrici).

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| «Quanto chiedi per…?» | `whatsapp/mis-respuestas.md`: prezzo di riferimento o le 3 domande per fare il preventivo |
| Preventivo | Prompt 1: materiali, manodopera, tempi, cosa non è incluso, in 5 minuti dal telefono |
| Sopralluoghi | Conferma il giorno prima; «sto arrivando» con un orario stimato; spostamenti |
| Urgenze | La risposta che dice se riesci ad arrivare oggi e quanto costa |
| Incassare | A lavoro finito: il messaggio con il totale e le modalità di pagamento; `cobros.csv` se resta un saldo |
| Garanzia | Il testo che mandi alla fine, con cosa copre |
| Manutenzione | Promemoria a [6/12] mesi (manutenzione della caldaia, pulizia del serbatoio, potatura) |
| Recensioni e foto | `plantillas/resenas.md`; prima e dopo per i social, con permesso |

## Prompt pronti

**1 · Un preventivo dal telefono**
> Preventivo per [lavoro, per esempio: sostituire il quadro elettrico di un appartamento con 2 camere], a [zona]. Con i miei prezzi di riferimento: manodopera [a ora / a lavoro], materiali [elenco con prezzo indicativo o «da preventivare»], tempo stimato, cosa è incluso e cosa no (opere murarie, tinteggiatura, smaltimento dei calcinacci), garanzia, modalità di pagamento. Deve leggersi bene sul telefono: 10 righe.

**2 · Le 3 domande per fare il preventivo**
> Per [tipo di lavoro], quali 3 domande dovrei fare al cliente su WhatsApp per dargli un prezzo senza andare a vedere? (misure, stato attuale, foto che deve mandarmi). Scrivile come le manderei io.

**3 · Spiegare il problema al cliente**
> Ho trovato [problema tecnico]. Spiegalo al cliente senza gergo: cosa succede, perché, qual è il rischio se non si sistema, le opzioni (riparazione veloce / soluzione definitiva) con un prezzo indicativo per ciascuna. 6 righe, senza spaventare.

**4 · Un reclamo o qualcosa che non va**
> Il cliente dice [problema] dopo il lavoro del [data]. La mia garanzia copre [dalla scheda]. Scrivi la risposta: riconosci, di' se rientra nella garanzia e cosa farò (passo [giorno], senza costi), oppure se non rientra, perché e quanto costa. Calma e chiarezza.

**5 · Post dei lavori per i social**
> Con queste foto del prima e dopo di [lavoro], scrivi il post: che problema c'era, cosa abbiamo fatto, quanto ci è voluto, un consiglio perché non succeda di nuovo. 4 righe, niente prezzo, con il permesso del cliente.

## Messaggi tipici

- **Richiesta:** «Ciao! Sì, faccio [lavoro]. Per darti un prezzo mi serve: [le 3 domande]. Se preferisci, passo a vedere: il sopralluogo costa [importo] e si sconta se facciamo il lavoro.»
- **Fuori zona:** «Grazie per avermi scritto. [Zona] è fuori dalla zona che copro; ti consiglio di cercare qualcuno vicino. Buona fortuna!»
- **Conferma del sopralluogo:** «Ti confermo domani, [giorno], tra le [ora] e le [ora] in [indirizzo]. Ti avviso quando parto.»
- **Sto arrivando:** «Sto venendo da te, arrivo tra circa [minuti].»
- **Urgenza:** «Posso passare oggi alle [ora]. Un'urgenza fuori orario ha un supplemento di [importo]. Ti va bene?»
- **A lavoro finito:** «Lavoro finito: [cosa si è fatto]. Totale: [importo]. Puoi pagare con [metodi]. La garanzia è di [tempo] e copre [cosa]. Grazie!»
- **Manutenzione:** «Ciao [nome], sono passati [6] mesi dal [lavoro]. Conviene fare [manutenzione] perché continui a funzionare bene. Fissiamo una data?»

## Cosa non si fa mai

- **Prezzi:** quelli di riferimento della scheda; un prezzo fisso solo dopo aver visto il lavoro o con le foto. Il bot non fissa mai un prezzo da solo.
- **Sicurezza:** nessuna istruzione perché il cliente «lo sistemi da solo» con gas o elettricità. Se lo chiede, la risposta è il sopralluogo.
- **Abilitazioni:** i lavori sugli impianti che la richiedono (gas, elettrici) li certifica l'installatore abilitato con la sua dichiarazione di conformità; l'assistente non rilascia certificati.
- Non promettere un orario che non rispetterai: meglio una fascia oraria vera.
- Foto delle case dei clienti sui social solo con permesso e senza mostrare dove vivono.

## Questa settimana

Prepara le risposte rapide di WhatsApp con i tuoi 5 lavori più richiesti e le 3 domande per fare il preventivo. Conta a quante domande hai risposto mentre lavoravi senza fermarti.
