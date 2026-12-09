---
name: profesion-medico
description: Il quotidiano di un medico, fisioterapista o altro professionista sanitario con il suo assistente, solo per amministrazione e comunicazione. Appunti trasformati in referto strutturato, materiali per i pazienti, articoli riassunti, documenti dello studio, modelli di messaggi (appuntamenti, follow-up, domande su WhatsApp da reindirizzare), discussione di casi. La attiva empezar quando la professione è medico o sanitaria. Mai diagnosi né decisioni di cura.
---

# Salute: meno tempo a scrivere, più tempo con il paziente

Due regole assolute: **mai dati che identificano un paziente, e mai come strumento di diagnosi.** Con questo chiaro, il risparmio su referti, materiali per i pazienti, articoli e gestione dello studio è enorme.

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Specialità, dove ricevi (studio tuo, poliambulatorio, a domicilio, online) e se lavori in convenzione con il Servizio Sanitario Nazionale, con assicurazioni o fondi sanitari, o solo privatamente.
- Cosa spieghi dieci volte al giorno (preparazioni, cure, indicazioni): sono i tuoi primi fogli informativi.
- Il formato dei tuoi referti e appunti (SOAP o un altro) e un modello anonimizzato.
- Come si chiedono e si confermano oggi gli appuntamenti, e quanti se ne perdono perché non confermati.
- Cosa ti chiedono su WhatsApp che non va risposto lì (diagnosi, ricette, risultati).

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Gli appunti del giorno | Prompt 1: da appunti sparsi (senza identificativi) a referto nel tuo formato, senza aggiungere niente che non ci sia |
| Quello che spieghi sempre | Prompt 2: un foglio da stampare e una versione breve per WhatsApp |
| Appuntamenti | Messaggi di promemoria, conferma e spostamento in `whatsapp/mis-respuestas.md`; l'avviso del mattino porta quelli di oggi se il calendario è collegato |
| Richieste di diagnosi su WhatsApp | Il modello 3 del Prompt 5: fermo sul limite, gentile nella forma |
| Letteratura | Prompt 3: un articolo riassunto con metodo, limiti e cosa implica (e cosa no) |
| Documenti dello studio | Prompt 4: lettere ad assicurazioni o fondi, modelli di consenso, certificati, con [parentesi quadre] e cosa verificare con il tuo Ordine |
| Pagamenti privati | `cobros.csv` e il sollecito cordiale |
| Presentare un caso | Prompt 6 |

## Prompt pronti

**1 · Da appunti sparsi a referto strutturato**
> Organizza questi appunti di visita (senza dati identificativi) in un referto strutturato in formato [SOAP o altro]: motivo della visita, anamnesi rilevante, valutazione, piano. Mantieni la terminologia tecnica esatta che uso io; limitati a ordinare e scrivere in modo professionale. Non aggiungere niente che non sia nei miei appunti. Appunti: [incolla anonimizzati]

«Non aggiungere niente che non sia nei miei appunti» gli impedisce di completare il quadro con informazioni che non hai registrato.

**2 · Materiali per i pazienti che si capiscono**
> Spiega [indicazione o tema, per esempio: la preparazione a un esame / le cure dopo un trattamento] in linguaggio semplice ed empatico, per un paziente che è [età/contesto]. Formato foglio informativo: cosa fare (passo dopo passo con gli orari), cosa evitare, segnali per cercare aiuto subito, e 3 domande frequenti con risposta. Livello di lettura: deve capirlo chiunque senza formazione medica. Tono che tranquillizza, non che spaventa. Dammi una versione da stampare e una breve per WhatsApp.

**3 · Un articolo riassunto bene**
> Ti carico un articolo scientifico. Riassumilo così: 1) domanda di ricerca, 2) metodo e dimensione del campione, 3) risultati principali con i loro numeri, 4) limiti riconosciuti dagli autori e quelli che vedi tu, 5) quale implicazione pratica ha (e quale NON ha) per la pratica clinica. Se qualcosa è debole o l'abstract esagera, dimmelo chiaramente.

**4 · Documenti amministrativi dello studio**
> Scrivi una bozza di [documento, per esempio: una lettera all'assicurazione per chiedere un'autorizzazione / un modello di consenso informato per X]. Contesto: [senza dati del paziente]. Tono amministrativo formale. Lascia i dati da compilare [tra parentesi quadre] e dimmi quali punti dovrei verificare con un consulente legale o con il mio Ordine.

**5 · Messaggi dello studio**
> Dammi modelli di messaggi per il mio studio di [specialità]: 1) promemoria dell'appuntamento con le indicazioni preliminari, 2) follow-up a 7 giorni, 3) una risposta gentile per i pazienti che chiedono una diagnosi o i risultati su WhatsApp, reindirizzandoli a un appuntamento, 4) spostamento di un appuntamento. Tono professionale, caldo e breve. Devo poterli personalizzare in 30 secondi.

**6 · Discussione di un caso o presentazione**
> Aiutami a strutturare la presentazione di un caso clinico (anonimizzato) per una riunione di [specialità]. Dati del caso: [riassunto senza identificativi]. Dammi: 1) la sequenza delle slide con il contenuto di ciascuna, 2) quali domande faranno probabilmente i colleghi, 3) quale letteratura dovrei avere a portata di mano.

## Messaggi tipici (in `whatsapp/mis-respuestas.md`)

- **Promemoria:** «Buongiorno, le ricordo l'appuntamento di domani, [giorno] alle [ora] con [professionista]. [Indicazione preliminare se c'è]. Se non può venire, ci avvisi con [24 ore] di anticipo così diamo il posto a un altro paziente. Conferma?»
- **Chiede una diagnosi su WhatsApp:** «Capisco la preoccupazione. Da questo canale non posso valutare né consigliare niente in modo responsabile: ho bisogno di vederla. Ho disponibilità [opzioni]. Se è un'emergenza, chiami il 112.»
- **Risultati:** «I risultati li guardiamo insieme durante la visita, così glieli spiego bene. Le va bene [giorno e ora]?»
- **Follow-up:** «Come sta dopo [la visita/il trattamento]? Se qualcosa di nuovo la preoccupa, mi scriva.»

## Cosa non si fa mai

- **Mai caricare niente che identifichi un paziente:** nome, codice fiscale, data di nascita, numero di cartella, foto. Sempre anonimizzato, senza eccezioni. È segreto professionale e lo chiedono il GDPR e il Garante privacy, che trattano i dati sanitari come dati particolari.
- **Mai per diagnosticare o decidere cure.** È un assistente di amministrazione e comunicazione. Se qualcuno gli chiede «cos'ho?», la risposta è il modello 3.
- **L'informazione medica generata si controlla con fonti affidabili** prima di usarla con i pazienti. Un foglio con un errore è un problema serio.
- Su WhatsApp non si danno diagnosi, ricette né risultati.
- Consensi e lettere ad assicurazioni o fondi sono bozze: prima di usarli, revisione legale e del tuo Ordine.
- Pubblicità sanitaria: quello che ti permettono il Codice deontologico e la legge. Niente «guariamo», niente testimonianze di pazienti identificabili, niente risultati promessi.
- Se usi l'IA nel lavoro con i pazienti, informali: in Italia la legge sull'intelligenza artificiale lo chiede alle professioni intellettuali, e la decisione clinica resta sempre tua.

## I 3 errori più comuni

1. Caricare qualsiasi dato identificativo.
2. Usarlo come strumento clinico.
3. Non verificare l'informazione medica generata prima di usarla.

## Questa settimana

Scegli una sola categoria (referti, fogli informativi o messaggi) e falla tutta con l'assistente questa settimana. Una categoria padroneggiata vale più di cinque provate.
