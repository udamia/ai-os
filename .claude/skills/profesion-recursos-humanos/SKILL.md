---
name: profesion-recursos-humanos
description: Il quotidiano di chi fa selezione o risorse umane (società di consulenza, ufficio del personale, selezionatore indipendente) con il suo assistente. Descrizione del ruolo e annuncio, prima classifica di CV anonimizzati, guide di colloquio per competenze, la comunicazione difficile, inserimento 30-60-90, questionari sul clima trasformati in temi, proposte alle aziende, onorari. La attiva empezar quando la professione è risorse umane. Le decisioni sulle persone le prende una persona.
---

# Risorse umane e selezione: più tempo con le persone, meno con le carte

L'assistente si occupa della parte meccanica: annunci, primo filtro, guide di colloquio, comunicazioni. **Regola che non si discute: i dati personali di candidati e dipendenti si anonimizzano, e le decisioni sulle persone le prendi tu.**

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Per chi lavori (aziende clienti, la tua azienda), quali profili cerchi più spesso.
- Come ti fai pagare (a ricerca, % della retribuzione annua, canone, a ore) e cosa include una ricerca.
- Il tuo processo (pubblicazione, filtro, colloqui, rosa finale, referenze) e quanto dura.
- Quali strumenti usi (siti di annunci, ATS, fogli di calcolo).
- Cosa ti chiedono la legge italiana sul lavoro e il GDPR nella selezione (cosa non si può chiedere, informativa e consenso per i dati).

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Aprire una ricerca | Prompt 1: descrizione del ruolo e un annuncio che attira il profilo giusto |
| Arrivano 80 CV | Prompt 2: prima classifica su CV anonimizzati, con criteri pesati e avviso sui pregiudizi |
| Fare colloqui | Prompt 3: guida per competenze, cosa ascoltare, segnali d'allarme, cosa non chiedere |
| Comunicare qualcosa di difficile | Prompt 4 |
| Entra qualcuno di nuovo | Prompt 5: inserimento 30-60-90 |
| Questionario sul clima | Prompt 6: 200 risposte aperte trasformate in temi e azioni |
| Follow-up dei candidati | `clientes-privado/seguimiento.csv` per ricerca: fase, prossimo passo, data |
| Onorari | `cobros.csv` per traguardo della ricerca |

## Prompt pronti

**1 · Descrizione del ruolo + annuncio**
> Scrivi due pezzi per la ricerca di [ruolo] in [azienda: settore, dimensione, cultura in 2 righe]: 1) la descrizione del ruolo: missione, responsabilità, requisiti indispensabili e preferibili (separati davvero), 2) l'annuncio per [sito di annunci / LinkedIn]: deve vendere la sfida e la cultura, non un elenco di pretese. Tono [formale / cordiale]. Nessun requisito che la legge vieta (età, sesso, stato civile…).

Separare con onestà gli indispensabili dai preferibili raddoppia la qualità delle candidature.

**2 · Prima classifica dei CV**
> Ti carico [N] CV anonimizzati (senza nome, età, foto né dati personali) e il profilo che cerchiamo: [criteri pesati]. Dammi: 1) una tabella con candidato (per codice), punteggio per criterio, punteggio totale e cosa verificare nel colloquio, 2) un mini resoconto dei primi 5. Importante: valuta solo esperienza e competenze dimostrate. Segnalami se qualcuno dei miei criteri può introdurre pregiudizi.

Anonimizzare non è solo una questione legale: migliora la valutazione. L'ultima parola sulle persone è sempre umana.

**3 · Guida di colloquio per competenze**
> Dammi una guida di colloquio per [ruolo], che valuti: [competenze]. Per ciascuna: 2 domande sul comportamento passato (situazione, compito, azione, risultato), cosa ascoltare in una buona risposta e cosa è un segnale d'allarme. Aggiungi 3 domande tecniche del ruolo e l'elenco delle domande che per legge NON posso fare in Italia.

**4 · La comunicazione difficile**
> Scrivi una comunicazione interna su [situazione, per esempio: un cambiamento nella struttura del team]. Contesto reale: [cosa succede e perché]. Di cosa ha probabilmente paura la gente: [preoccupazioni]. Tono onesto, empatico, senza discorsi aziendali vuoti. Struttura: cosa cambia, perché, cosa NON cambia, prossimi passi e un canale per le domande. Niente eufemismi: se è una brutta notizia, si dice con rispetto.

La parte «cosa NON cambia» è quella che abbassa di più l'ansia.

**5 · Inserimento 30-60-90**
> Dammi il piano di inserimento a 30-60-90 giorni per [ruolo] che riporta a [posizione]. Obiettivi del ruolo nel primo anno: [obiettivi]. Per ogni tappa: cosa deve imparare, chi deve conoscere, quale piccola consegna lo dimostra e come capisce il suo responsabile che sta andando bene.

**6 · Questionario sul clima: dalle risposte aperte ai temi**
> Ecco [N] risposte aperte del questionario sul clima (anonimizzate): [incolla]. 1) Raggruppale per temi con la frequenza, 2) cita 2 commenti rappresentativi per tema (testuali), 3) separa l'urgente dall'importante, 4) proponi un'azione concreta per tema.

**7 · Proposta a un'azienda**
> Con questi appunti della riunione con [azienda] [incolla], prepara la proposta per la ricerca di [ruolo]: comprensione del profilo e del contesto, processo passo dopo passo con i tempi, cosa garantisco (sostituzione entro [N] mesi), cosa mi serve da loro, onorari [dalla scheda] e condizioni di pagamento.

## Messaggi tipici

- **Al candidato che va avanti:** «Ciao [nome], grazie per il tuo tempo. Vorremmo passare alla fase successiva: [cos'è]. Ti va bene [opzioni]?»
- **Al candidato che non va avanti (si risponde sempre):** «Ciao [nome], grazie per aver partecipato. Per questa ricerca andiamo avanti con profili più vicini a [criterio]. Se sei d'accordo, teniamo il tuo CV per ricerche future.»
- **All'azienda, aggiornamento settimanale:** «Stato della ricerca di [ruolo]: [N] candidature, [N] colloqui, [N] nella rosa finale. Questa settimana: [cosa viene dopo]. Cosa mi serve da voi: [disponibilità per i colloqui].»
- **Onorari:** «Confermato l'inserimento di [ruolo], ecco la fattura per [importo], con scadenza il [data].»

## Cosa non si fa mai

- **Mai CV o dati di dipendenti con nome, età, foto o codice fiscale** nell'assistente. Prima si anonimizza, sempre. Lo chiede il GDPR e, in più, migliora la valutazione.
- **L'assistente ordina e propone; sulle persone decide una persona.** Assunzione, valutazione e licenziamento hanno bisogno di giudizio umano e di supporto legale (consulente del lavoro, contratto collettivo applicato).
- Niente domande né requisiti discriminatori negli annunci e nei colloqui.
- Comunicazioni delicate: come bozza, riviste dal responsabile (legale, direzione) prima di uscire.
- Ogni candidato riceve una risposta, anche chi non va avanti.

## Questa settimana

Scegli un processo completo (una ricerca o una comunicazione) e fai con l'assistente tutta la parte scritta. Il tuo tempo va alle conversazioni, non ai documenti.
