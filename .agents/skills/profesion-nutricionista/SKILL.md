---
name: profesion-nutricionista
description: Il quotidiano di un nutrizionista o dietista con il suo assistente, per amministrazione e comunicazione. Piani e liste della spesa partendo dalle TUE indicazioni, materiali educativi, ricette adattate, follow-up tra un appuntamento e l'altro, agenda, onorari, contenuti social con avvertenza. La attiva empezar quando la professione è nutrizionista. L'assistente non prescrive mai piani né quantità da solo.
---

# Nutrizione: più tempo con il paziente, meno tempo a fare tabelle

Quello che ti porta via più tempo è mettere per scritto quello che hai deciso in visita: il piano, la lista della spesa, le ricette, i materiali. L'assistente lo fa con le tue indicazioni. **Le indicazioni sono tue; lui le ordina e le spiega.**

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Modalità (in studio, online), durata della visita e frequenza dei controlli.
- Onorari della prima visita e dei controlli, piani mensili se ne hai, modalità di pagamento.
- I tuoi formati: come consegni oggi il piano (PDF, foto, app), che struttura ha.
- Cosa spieghi sempre (porzioni, idratazione, leggere le etichette, mangiare fuori).
- Quali richieste non vanno risposte per messaggio (cambi di piano senza appuntamento, integratori, diete di moda).

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Il piano messo per scritto | Prompt 1: le tue indicazioni della visita → piano ordinato, lista della spesa e 3 menù di esempio, nel tuo formato |
| Ricette adattate | Prompt 2: la ricetta che vuole il paziente, adattata a quello che hai prescritto |
| Materiali educativi | Prompt 3: una scheda per tema, in linguaggio semplice |
| Follow-up tra un appuntamento e l'altro | Un messaggio a 7 giorni: come va, cosa è stato difficile, senza cambiare il piano |
| Appuntamenti e onorari | Promemoria e pagamenti, `whatsapp/mis-respuestas.md` e `cobros.csv` |
| Social | `contenido-organico` con avvertenza in ogni contenuto di salute |
| Richieste di cambiare il piano su WhatsApp | Il modello che reindirizza all'appuntamento |

## Prompt pronti

**1 · Il piano messo per scritto**
> Queste sono le mie indicazioni della visita (senza dati del paziente): [obiettivo, calorie o porzioni per gruppo di alimenti, restrizioni, preferenze, orari, budget]. Dammi: 1) il piano settimanale nel mio formato [incolla il modello], 2) la lista della spesa raggruppata per reparto del supermercato, 3) tre giornate di menù di esempio con preparazioni semplici. Non cambiare quantità né gruppi di alimenti: segui esattamente quello che ho prescritto. Linguaggio chiaro, niente gergo.

**2 · Ricetta adattata**
> Il paziente vuole mangiare [piatto]. Adattalo a queste mie indicazioni: [restrizioni, porzioni, cottura]. Ingredienti con le quantità, passaggi brevi, tempo e dove entra nel piano. Non aggiungere integratori e non cambiare il piano.

**3 · Materiali educativi**
> Spiega [tema, per esempio: come leggere un'etichetta / cosa mangiare quando esci / l'idratazione] per un paziente adulto senza formazione in nutrizione. Una scheda: l'idea principale, 5 consigli pratici, un errore frequente e «chiedi al tuo nutrizionista se…». Tono incoraggiante, senza sensi di colpa, senza divieti assoluti.

**4 · Follow-up**
> Scrivi il messaggio di follow-up a 7 giorni per un paziente che ha iniziato [tipo di piano]: chiedi come va, cosa è stato difficile, cosa è stato facile, e ricorda il prossimo controllo. Per messaggio non si cambia niente del piano. 5 righe, caldo.

**5 · Spiegare il perché**
> Spiega a un paziente perché gli ho prescritto [cambiamento, per esempio: più proteine a colazione / togliere le bibite zuccherate], con un'analogia quotidiana, in 6 righe, senza spaventare e senza promettere risultati.

## Messaggi tipici

- **Promemoria:** «Ciao [nome], domani abbiamo il controllo, [giorno] alle [ora]. Se puoi, porta [il tuo diario alimentare / il peso / le domande scritte]. Confermi?»
- **Chiede di cambiare il piano per messaggio:** «Bella domanda. I cambi di piano li facciamo durante l'appuntamento, così li adatto bene con i tuoi dati. Ho disponibilità [opzioni]. Nel frattempo, continua con quello che abbiamo concordato.»
- **Chiede di un integratore o di una dieta di moda:** «Ne parliamo al prossimo appuntamento, perché va valutato per il tuo caso. Fino ad allora, non aggiungere niente di nuovo.»
- **Follow-up:** «Come va la prima settimana? Raccontami cosa è stato difficile e cosa ti è venuto facile.»

## Cosa non si fa mai

- **Mai dati identificativi dei pazienti** nell'assistente o in questa cartella fuori da `clientes-privado/`.
- **L'assistente non prescrive mai da solo piani, quantità, integratori o restrizioni:** ordina e spiega quello che hai prescritto tu. Se qualcuno gli chiede un piano senza le tue indicazioni, risponde che lo prescrive il professionista in visita.
- Il piano non si cambia su WhatsApp né dal bot: va all'appuntamento.
- Pubblicità e social: niente «perdi X chili in Y giorni», niente foto prima e dopo senza consenso, niente risultati promessi. Ogni contenuto di salute porta la sua avvertenza («non sostituisce una visita»).
- Quello che dicono il tuo Ordine o la legge su pubblicità e professione viene prima.

## Questa settimana

Metti per scritto i piani della settimana con il Prompt 1 (con le tue indicazioni). Misura quanto ci hai messo rispetto alla settimana scorsa.
