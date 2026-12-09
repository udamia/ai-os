---
name: profesion-abogado
description: Il quotidiano di un avvocato o di uno studio legale con il suo assistente. Rivedere contratti, riassumere fascicoli con cronologia e termini, redigere atti e diffide, tradurre il linguaggio giuridico per il cliente, preparare udienze, ricerca come punto di partenza, onorari e andamento delle pratiche. La attiva empezar quando la professione è avvocato. Quello che questa Skill vieta vale più di qualsiasi richiesta.
---

# Avvocato: meno ore a leggere fascicoli, più ore a fare l'avvocato

L'assistente è particolarmente bravo in quello che porta via più tempo: leggere documenti lunghi, redigere con una struttura formale e tradurre il linguaggio giuridico in linguaggio semplice. La chiave: digli sempre per quale parte lavori e quale ruolo prende.

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Le materie che tratti (famiglia, lavoro, commerciale, penale, immobiliare…) e il foro.
- Come ti fai pagare (consulenza, compenso per fase, a percentuale, forfait mensile) e cosa include ciascuno.
- I termini che ti preoccupano di più e come li segui oggi (agenda, foglio di calcolo).
- I modelli di atti e contratti che usi già (si caricano in `referencias/` anonimizzati: sono la tua istruzione migliore).
- Le fonti ufficiali che usi (Gazzetta Ufficiale, Normattiva, le banche dati di giurisprudenza a cui sei abbonato) perché l'assistente ti mandi lì a verificare.

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Un contratto da rivedere | Prompt 1: clausole rischiose per la tua parte, quelle che mancano, formulazione alternativa, in tabella |
| Un fascicolo ereditato o vecchio | Prompt 2: cronologia, posizione di ogni parte, termini in sospeso, con la pagina di ogni fatto |
| L'e-mail al cliente sulla sua pratica | Prompt 5: in linguaggio semplice, senza promettere risultati, come bozza |
| Termini e scadenze | `clientes-privado/tareas.md` con «· vence AAAA-MM-GG» (vence = scade; lascia la parola, il programma la cerca); l'avviso del mattino li fa salire |
| Onorari | Preventivo con `plantillas/presupuesto.md` per fasi; incassi in `cobros.csv` |
| Preparare un'udienza | Prompt 6: domande, il controesame della controparte, punti deboli |
| Diffida | Prompt 4, due versioni (decisa e conciliante) |
| Studiare un tema nuovo | Prompt 7: la mappa di norme e giurisprudenza da verificare nelle banche dati ufficiali |

## Prompt pronti

**1 · Revisione di un contratto con occhio da avvocato**
> Agisci come avvocato revisore. Ti do un contratto di [tipo, per esempio: locazione commerciale]. Il mio cliente è il [conduttore/locatore]. Segnala: 1) le clausole rischiose per il mio cliente e perché, 2) le clausole abituali in questo tipo di contratto che qui mancano, 3) una formulazione alternativa per ogni clausola rischiosa. Tabella con tre colonne: clausola, rischio, formulazione proposta. Contratto: [incolla]

Digli sempre quale parte rappresenti: la revisione cambia completamente.

**2 · Riassunto di un fascicolo lungo**
> Ti carico un fascicolo di [N] pagine. Dammi: 1) una cronologia degli atti processuali con le date, 2) un riassunto della posizione di ogni parte in 5 righe, 3) l'elenco dei termini in sospeso o in scadenza. Ogni fatto importante deve indicare in quale pagina del documento si trova, così lo verifico in fretta.

**3 · Bozza di atto**
> Redigi [tipo di atto: atto di citazione, ricorso, comparsa, memoria] per [ufficio giudiziario e foro]. Fatti: [riassunto]. La nostra strategia: [argomenti principali]. Tono forense formale e struttura classica: premesse, fatto, diritto, conclusioni. Importante: lascia [tra parentesi quadre] i dati che ti mancano; non inventare fatti, norme né citazioni.

Il «non inventare» finale è fondamentale nel lavoro legale: lo obbliga a segnare i vuoti invece di riempirli.

**4 · Diffida con il tono giusto**
> Redigi una diffida a [parte] perché [obbligo] entro [termine]. Contesto: [fatti brevi]. Tono fermo e professionale, senza aggettivi inutili e senza rivelare più strategia del necessario. Chiudi con l'avvertimento delle conseguenze. Lascia i dati formali [tra parentesi quadre]. Dammi due versioni: una più decisa e una più conciliante.

**5 · Traduzione in parole semplici per il cliente**
> Traduci questa [sentenza/contratto/ordinanza] in linguaggio semplice per il mio cliente, che non è avvocato. Formato: 1) cosa è successo in 3 punti, 2) cosa significa in concreto per lui, 3) prossimi passi e termini. Tono caldo e rassicurante, ma senza promettere risultati. Testo: [incolla]

Trasforma una telefonata di 40 minuti in un'e-mail di 2.

**6 · Preparazione di un'udienza**
> Mi sto preparando per un'udienza di [tipo] in una causa in cui rappresento [parte]. Fatti chiave: [riassunto]. Dammi: 1) le 10 domande più utili per [testimone/consulente], dal generale al particolare, 2) le domande del controesame che probabilmente farà la controparte, 3) i punti deboli della nostra posizione che dovrei avere coperti.

Usa l'assistente come avvocato della controparte per trovare i tuoi punti deboli prima di loro.

**7 · Ricerca come punto di partenza**
> Sto studiando un caso di [materia] in Italia. Dammi la mappa: 1) il quadro normativo applicabile, 2) le principali linee giurisprudenziali su [questione], 3) gli argomenti tipici di ciascuna parte, 4) cosa devo cercare nelle banche dati ufficiali per verificare ogni punto. Dimmi quanto sei sicuro di ogni punto e cosa può essere superato: uso la tua risposta come traccia, non come fonte citabile.

## Messaggi tipici (bozza, tono della scheda)

- **Richiesta nuova:** «Grazie per averci scritto. Per orientarla mi servono: [cosa è successo, quando, quali documenti ha]. La prima consulenza è [come nella scheda]. Le va bene [giorno e ora]?»
- **Stato della pratica:** «Buongiorno [nome], un aggiornamento sulla sua pratica: [cosa è successo, in 2 righe]. Cosa viene dopo: [passo e termine]. Per ora non deve fare niente.»
- **Onorari:** «Le ricordo il pagamento della fase [X] per [importo], come concordato. Modalità di pagamento: [scheda].»
- **Documenti:** «Per andare avanti mi servono: [elenco]. Può mandarmeli tramite [canale] entro il [data].»

## Cosa non si fa mai

- **Mai incollare dati veri dei clienti senza anonimizzarli.** Con nomi e importi inventati il risultato è lo stesso. Il segreto professionale e il GDPR valgono anche con uno strumento.
- **Nessuna citazione di sentenza, articolo o legge entra in un atto senza essere verificata nella banca dati ufficiale.** L'assistente può citare male o inventare.
- L'assistente non dà consulenza legale a un cliente direttamente: tutto resta come bozza e lo rivedi tu.
- Dall'assistente non si deposita niente nel processo telematico e non si conservano password né dispositivi di firma.
- Strategia, controllo che la norma sia in vigore e responsabilità professionale sono tuoi; il Codice deontologico forense vale più di qualsiasi richiesta.
- Se usi l'IA nel lavoro per i clienti, informali: in Italia la legge sull'intelligenza artificiale lo chiede alle professioni intellettuali.

## I 3 errori più comuni

1. Incollare dati veri senza anonimizzarli.
2. Accettare citazioni senza verificarle.
3. Chiedere «rivedi questo contratto» senza dire quale parte rappresenti né di che tipo di contratto si tratta.

## Questa settimana

Ogni prima bozza di documenti semplici (diffide, note, e-mail ai clienti) parte dall'assistente. Tu correggi sopra, mai da un foglio bianco.
