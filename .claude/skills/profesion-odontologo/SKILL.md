---
name: profesion-odontologo
description: Il quotidiano di un dentista o di uno studio dentistico con il suo assistente, per amministrazione e comunicazione. Preventivi di trattamento per fasi, promemoria di appuntamenti e controlli, indicazioni dopo il trattamento, assicurazioni e fondi, pagamenti a rate, recupero dei pazienti, recensioni. La attiva empezar quando la professione è dentista. Mai una diagnosi per messaggio.
---

# Odontoiatria: lo studio che non perde appuntamenti né preventivi

Quello che si perde di più in uno studio dentistico: preventivi che non si accettano perché non si sono capiti, appuntamenti non confermati e controlli che nessuno ricorda. Sono tutti e tre compiti amministrativi, e li gestisce l'assistente.

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Trattamenti principali con i prezzi della scheda (igiene, otturazioni, devitalizzazioni, protesi, impianti, ortodonzia, sbiancamento) e quali vanno per fasi.
- Modalità di pagamento e rate, acconto, quali assicurazioni o fondi sanitari accetti e quali autorizzazioni richiedono tempo.
- I controlli periodici che prescrivi (ogni 6 mesi, ogni regolazione dell'apparecchio).
- Le indicazioni dopo il trattamento che ripeti sempre (estrazione, sbiancamento, chirurgia).
- Quanti appuntamenti si perdono ogni settimana senza avviso.

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Preventivo di trattamento | Prompt 1: per fasi, cosa include ciascuna, alternative, piano di pagamento, in linguaggio chiaro |
| Appuntamenti | Promemoria del giorno prima con conferma; spostamenti; lista d'attesa per i buchi |
| Dopo il trattamento | Prompt 2: indicazioni su WhatsApp appena esce dallo studio |
| Controlli | Prompt 3: il messaggio cordiale di richiamo a 6 mesi |
| Assicurazioni e fondi | Il messaggio su quale autorizzazione serve e quanto ci vuole; la lettera all'assicurazione come bozza |
| Pagamenti a rate | `cobros.csv` con ogni rata e la sua scadenza; un sollecito cordiale |
| Preventivo non accettato | Follow-up a 7 giorni: «hai qualche dubbio?» |
| Recensioni | `plantillas/resenas.md` quando finisce un trattamento lungo |

## Prompt pronti

**1 · Un preventivo che si capisce**
> Prepara il preventivo di [trattamento, per esempio: riabilitazione con due impianti] per un paziente adulto, con i prezzi della mia scheda. Per fasi: cosa si fa in ciascuna, quante sedute, cosa include e cosa no (materiali, esami, controlli). Alternative se ci sono (più economica, più duratura). Piano di pagamento con [metodi e rate della scheda]. Linguaggio chiaro, niente gergo, una pagina. Chiudi con il passo successivo.

**2 · Indicazioni dopo il trattamento**
> Scrivi le indicazioni dopo [un'estrazione / uno sbiancamento / il montaggio dell'apparecchio / un intervento] da mandare su WhatsApp appena il paziente esce: cosa fare nelle prime 24 ore, cosa mangiare e cosa no, cosa è normale sentire, segnali per chiamare subito e il numero di telefono. Tono rassicurante, massimo 10 righe, con le emoji solo come punti elenco.

**3 · Richiamare i pazienti**
> Scrivi tre versioni di un messaggio per pazienti che non vengono da più di [6/12] mesi: una per il controllo di routine, una per chi ha lasciato un trattamento a metà, una per chi ha ricevuto un preventivo e non l'ha accettato. Brevi, cordiali, senza pressione, con un'offerta di appuntamento concreta.

**4 · Spiegare un trattamento al paziente**
> Spiega a un paziente senza conoscenze odontoiatriche cos'è [trattamento] e perché glielo consiglio: cosa succede se non si fa, cosa sente durante e dopo, quante sedute, quanto dura il risultato. Con un'analogia quotidiana. Senza spaventare, senza sminuire. 8 righe.

**5 · Lettera all'assicurazione**
> Scrivi una bozza di lettera a [assicurazione o fondo] per chiedere l'autorizzazione a [prestazione], con i dati formali [tra parentesi quadre] e senza dati del paziente. Tono formale. Dimmi quale documentazione chiedono di solito.

## Messaggi tipici

- **Promemoria:** «Ciao [nome], ti aspettiamo domani, [giorno] alle [ora] per [trattamento]. [Indicazione preliminare se c'è]. Se non puoi venire, avvisaci con [24 ore] di anticipo così diamo il posto a un altro paziente. Confermi?»
- **Preventivo inviato:** «Ecco il preventivo di [trattamento] per fasi. Se hai dubbi sui passaggi o sulle rate, li vediamo insieme. È valido fino al [data].»
- **Dolore su WhatsApp:** «Capisco. Per messaggio non posso valutarti: devo vederti. Ho disponibilità [opzioni]. Se il dolore è molto forte o c'è un gonfiore che aumenta, vieni oggi in [orario per le urgenze] o vai al pronto soccorso.»
- **Rata scaduta:** «Ti ricordo la rata [n] di [trattamento] per [importo], che scadeva il [data]. Puoi pagarla con [metodi]. Grazie.»

## Cosa non si fa mai

- **Mai dati identificativi dei pazienti** nell'assistente o in questa cartella (fuori da `clientes-privado/`): nome, codice fiscale, cartella clinica, radiografie con il nome.
- **Mai una diagnosi o un'indicazione su WhatsApp o dall'assistente.** Dolore e urgenze passano a una persona, oggi.
- L'assistente prepara il preventivo dalle tue indicazioni di trattamento; il piano di cura è tuo.
- Pubblicità: niente «prima e dopo» di pazienti senza consenso scritto, niente promesse («sorriso perfetto garantito»), niente prezzi promozionali che non si rispettano; quello che dice il Codice deontologico vale prima.
- Le indicazioni dopo il trattamento le approvi tu una volta; poi si usano come modello.

## Questa settimana

Manda il promemoria con conferma a ogni appuntamento della settimana. Conta quanti se ne perdono rispetto alla settimana scorsa.
