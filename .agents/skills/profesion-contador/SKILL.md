---
name: profesion-contador
description: Il quotidiano di un commercialista o di uno studio contabile con il suo assistente. Chiedere documenti ai clienti, spiegare le tasse in parole semplici, relazioni mensili con il tuo stile, riconciliazioni, lista di chiusura, norme nuove trasformate in «cosa faccio con ogni cliente», preventivi di onorari e incassi. La attiva empezar quando la professione è commercialista. Quello che questa Skill vieta vale più di qualsiasi richiesta.
---

# Commercialista: l'assistente macina i numeri, tu metti il giudizio

I tre usi che rendono di più in uno studio: interpretare numeri e scrivere la relazione, trovare differenze tra elenchi e spiegare le tasse al cliente in linguaggio umano. L'assistente fa il lavoro pesante; tu controlli e firmi.

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- I tipi di clienti che segui (partite IVA in forfettario, ditte individuali, piccole società con dipendenti, professionisti, negozi) e quanti di ciascuno.
- Quali servizi fatturi ogni mese e quali una tantum (paghe, bilanci, aperture di partita IVA, dichiarazioni).
- Le scadenze fisse del mese che vuoi che l'assistente ti ricordi (senza date: le prende dallo scadenzario ufficiale che gli dai ogni mese).
- Come ti mandano i documenti i clienti (WhatsApp, e-mail, cartella condivisa) e quale arriva sempre tardi.
- L'Agenzia delle Entrate e le sigle che usi ogni giorno (F24, IVA, CU, 730, Redditi), perché le scriva bene.

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente | Con cosa |
|---|---|---|
| Chiedere ai clienti i documenti che mancano | Legge `clientes-privado/seguimiento.csv` (stato «mancano documenti»), prepara un promemoria per cliente con l'elenco di quello che manca e la scadenza, come bozza | `agentes/06-vencimientos-de-clientes.md`, `tareas-programadas/papeles-pendientes.md` |
| L'avviso del mattino | Scadenze dello scadenzario fiscale che hai caricato, onorari da incassare, clienti senza documenti | Skill `manana` |
| Spiegare una tassa a un cliente | Il prompt 4 qui sotto, con la risposta nel tono della scheda, come bozza | |
| Relazione mensile | La tua relazione modello + i dati del mese = la relazione con la tua struttura | Prompt 3 |
| Riconciliazione | Due elenchi, le differenze raggruppate per tipo con subtotali | Prompt 2 |
| Incassare gli onorari | Un sollecito cordiale alla scadenza, con importo e modalità di pagamento | `plantillas/tareas.md` (modello) e `cobros.csv` |
| Preventivo di onorari per un cliente nuovo | `plantillas/presupuesto.md` con i tuoi servizi della scheda, cosa è incluso e cosa no (quello che risparmia più discussioni) | Skill `presupuesto-rapido` |
| Una norma nuova | Prompt 7: cosa cambia, quali clienti tocca, cosa fare ed entro quando, e il paragrafo per avvisarli | |

## Prompt pronti (copia, cambia le [parentesi quadre])

**1 · Dal bilancio alla relazione per i soci**
> Sei un analista finanziario. Ti do i dati del bilancio di [azienda, settore, dimensione]. Calcola e interpreta liquidità, indebitamento e redditività, confrontando con l'esercizio precedente. Scrivi una relazione di una pagina per i soci, in linguaggio chiaro: 1) situazione generale in un paragrafo, 2) tre allarmi con la loro spiegazione, 3) due raccomandazioni concrete. Dati: [incolla le cifre o carica il file]

Chiedi sempre «confrontando con l'esercizio precedente»: un numero da solo non dice niente, la tendenza sì.

**2 · Riconciliazione con differenze raggruppate**
> Ti do due elenchi: l'estratto conto della banca e la scheda contabile del conto per lo stesso periodo. Trova le voci che non coincidono e raggruppale per tipo: assegni emessi non ancora addebitati, addebiti o accrediti non registrati, differenze di importo, duplicati. Prepara la tabella di riconciliazione con i subtotali di ogni gruppo. Elenchi: [incolla o carica]

**3 · Relazione mensile con il tuo stile**
> Questa è una mia relazione mensile modello, con la mia struttura e il mio tono: [incolla la relazione modello]. Genera la relazione di [mese] per il cliente del settore [settore] con questi dati nuovi: [dati del mese]. Mantieni esattamente la mia struttura, i miei titoli e il mio modo di scrivere.

Un tuo esempio vale più di dieci istruzioni.

**4 · Tasse in parole semplici**
> Spiega a un cliente senza conoscenze contabili [tema, per esempio: la differenza tra regime forfettario e regime ordinario nel suo caso]. Dati del cliente: [attività, ricavi indicativi, situazione]. Formato: 3 punti semplici con un'analogia quotidiana, quale opzione gli conviene e quali informazioni mi servono da lui per confermarlo. Niente gergo.

Chiudi sempre con «quali informazioni mi servono da lui»: trasforma la spiegazione in un passo concreto.

**5 · Excel senza soffrire**
> Devo risolvere questo in Excel o in Fogli Google: [descrivi il calcolo, per esempio: una proiezione di cassa a 6 mesi con tre scenari]. Spiegami passo dopo passo come costruirla: struttura delle colonne, formule esatte pronte da incollare e come provare che funziona con un esempio.

**6 · Lista di chiusura del mese**
> Dammi la lista di chiusura mensile di uno studio contabile per un cliente [regime e caratteristiche, per esempio: piccola società con dipendenti]: registrazioni e riconciliazioni, calcolo di imposte e paghe, versamenti con F24 e avviso finale al cliente. Organizzala per settimana del mese. Lascia le scadenze [tra parentesi quadre] da compilare con lo scadenzario fiscale in vigore. Formato: tabella con attività, settimana, responsabile e stato.

**7 · Norma nuova, tradotta in azioni**
> Ti carico [nuova norma, circolare dell'Agenzia delle Entrate o risoluzione]. Spiegami: 1) cosa cambia in concreto rispetto a prima, 2) quali dei miei tipi di cliente tocca [elencali], 3) quali azioni devo fare e per quale data, 4) un paragrafo semplice per avvisare i clienti interessati.

La fonte è sempre la norma ufficiale che carichi tu; l'assistente la traduce e prepara il piano.

## Messaggi tipici (nel tono della scheda, sempre come bozza)

- **Documenti mancanti:** «Ciao [nome], per chiudere [mese] mi mancano: [elenco]. Riesci a mandarmeli entro il [data]? Così arriviamo alla scadenza senza correre.»
- **Onorari scaduti:** «Ciao [nome], ti ricordo gli onorari di [mese] per [importo]. Puoi pagare con [metodi della scheda]. Se hai già pagato, dimmelo e lo segno.»
- **Avviso di scadenza:** «Ciao [nome], il [giorno] scade [imposta]. L'importo è [importo]; in allegato trovi l'F24. Per qualsiasi dubbio, scrivimi.»
- **Cliente nuovo:** «Grazie per averci contattato. Per farti un preventivo mi serve sapere: [attività, ricavi indicativi, se hai dipendenti, quale regime fiscale]. Con questo ti mando il preventivo entro [tempi].»

## Documenti tipici che l'assistente lascia come bozza

Relazione mensile, lettera di proposta degli onorari, istanza all'Agenzia delle Entrate (modello con [parentesi quadre] per i dati formali), lettera di richiesta documenti, verbale di una riunione con il cliente, nota interna su una norma nuova.

## Cosa non si fa mai (per legge, per deontologia o per rischio)

- **Non caricare mai dati identificabili dei clienti** nell'assistente: cambia i nomi e, se non servono, togli il codice fiscale e riproporziona gli importi. L'analisi funziona uguale. Il GDPR e il segreto professionale valgono anche con uno strumento.
- **Aliquote, soglie, scadenze e termini si controllano sempre nella fonte ufficiale** (Agenzia delle Entrate, Gazzetta Ufficiale): le norme cambiano di continuo e l'assistente può avere uno scadenzario vecchio.
- **Le dichiarazioni e i versamenti li presenti tu**, con i tuoi accessi (Entratel, SPID): l'assistente non entra in nessun sistema ufficiale e non conserva password fiscali.
- L'assistente non firma, non rilascia pareri né asseverazioni. Prepara la bozza; la responsabilità professionale è tua.
- Non dà consulenza a un cliente direttamente senza la tua revisione: tutto resta come bozza.
- Se usi l'IA nel lavoro per i clienti, informali: in Italia la legge sull'intelligenza artificiale lo chiede alle professioni intellettuali.

## I 3 errori più comuni

1. Caricare dati identificabili. Con nomi inventati il risultato è lo stesso.
2. Fidarsi di un dato normativo senza controllare la fonte ufficiale.
3. Non chiedere un formato di uscita: «analizza questo» dà un testo lungo; «tabella + tre allarmi + due raccomandazioni» dà una relazione.

## Questa settimana

Scegli il cliente più impegnativo e prepara con l'assistente tutto il suo pacchetto del mese (relazione + spiegazioni + cose in sospeso). Misura quanto ci hai messo rispetto al mese scorso.
