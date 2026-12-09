---
name: profesion-gastronomia
description: Il quotidiano di un ristorante, bar, panificio o pasticceria, catering o cucina di piatti pronti con il suo assistente. Prenotazioni e ordini su WhatsApp, il menù e le sue descrizioni, costo delle ricette e prezzo di vendita, ordini ai fornitori, menù della settimana, preventivi per eventi e catering, recensioni, contenuti con le foto di quello che esce dalla cucina. La attiva empezar quando la professione è ristorazione.
---

# Ristorazione: i conti tornano quando il menù ha il suo costo e WhatsApp risponde da solo

Nella ristorazione i margini sono piccoli e le domande tante. L'assistente calcola il costo delle ricette, scrive il menù, risponde a prenotazioni e ordini, prepara preventivi per eventi e ti dà contenuti da quello che cucini già.

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Tipo di attività (sala, consegne a domicilio, piatti pronti, pasticceria su ordinazione, catering) e orari di cucina e di apertura.
- Il menù o i prodotti con i prezzi, e i 5 piatti che si vendono di più.
- Costi degli ingredienti principali (o l'ultimo acquisto) per calcolare il costo delle ricette.
- Consegne: zone, costo, piattaforme che usi, tempo di consegna.
- Prenotazioni: come le prendi, quante persone non si presentano, se chiedi una caparra per i gruppi.
- Eventi o ordinazioni: con quanto anticipo, cosa include, caparra.

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Prenotazioni e ordini | `whatsapp/mis-respuestas.md`: orari, menù, consegne, prenotazione con conferma |
| Costo di una ricetta | Prompt 1: costo per porzione, prezzo consigliato con il tuo margine, quale ingrediente pesa di più |
| Il menù | Prompt 2: descrizioni brevi che fanno venire fame, allergeni, niente aggettivi vuoti |
| Ordine ai fornitori | Dall'elenco della settimana a un ordine diviso per fornitore |
| Menù della settimana (piatti pronti) | Prompt 3: equilibrato, con il suo costo, ripetibile |
| Preventivo per un evento | `plantillas/presupuesto.md` + Prompt 4 |
| Recensioni | `plantillas/resenas.md`: tutte con risposta entro 48 ore, quelle cattive con calma |
| Contenuti | Prompt 5: quello che esce dalla cucina, ripreso con il telefono |
| Caparre e pagamenti degli eventi | `cobros.csv` |

## Prompt pronti

**1 · Costo della ricetta e prezzo di vendita**
> Calcola il costo di questa ricetta: [ingredienti con quantità e prezzo d'acquisto di ciascuno, rende N porzioni]. Dammi: costo per porzione, l'incidenza del costo degli ingredienti in % se la vendo a [prezzo attuale], il prezzo consigliato per un'incidenza del [30 %] e quale ingrediente pesa di più sul costo. Tabella semplice. Se manca un prezzo, lascialo [tra parentesi quadre].

**2 · Un menù che fa venire fame**
> Scrivi la descrizione per il menù di [piatto]: 2 righe, cosa c'è e come si fa, niente aggettivi vuoti («delizioso»), con il dettaglio che lo rende diverso. Segna gli allergeni e se è [vegetariano/senza glutine]. Una versione breve per l'app delle consegne.

**3 · Menù della settimana per i piatti pronti**
> Prepara il menù dei piatti pronti di questa settimana: [N] opzioni al giorno, [restrizioni: senza glutine, vegetariano], usando i piatti che faccio già [elenco] e 2 nuovi a settimana. Per ogni piatto: costo indicativo per porzione con i miei prezzi, prezzo di vendita con il mio margine e la lista della spesa raggruppata per fornitore. Deve potersi cucinare in [ore] con [persone].

**4 · Preventivo per un catering o un evento**
> Prepara il preventivo per [evento: tipo, numero di persone, data, luogo, orario]: menù proposto per momento (aperitivo, principale, dolce, bevande), cosa è incluso (stoviglie, personale, trasporto, allestimento) e cosa no, prezzo a persona e totale con il mio margine, caparra e condizioni della scheda, cosa succede se cambia il numero di invitati. Una pagina, linguaggio chiaro.

**5 · Contenuti dalla cucina**
> Con i piatti della settimana [elenco], dammi 4 post: il procedimento di uno (video breve di 15 s, cosa riprendere), il piatto finito con la storia di perché lo facciamo così, una domanda ai clienti (quale preferiscono) e un consiglio utile (come conservarlo, con cosa abbinarlo). Da 3 a 5 righe di testo ciascuno, prima il gancio, niente prezzo.

**6 · Rispondere a una recensione cattiva**
> Questa recensione [incolla, senza il nome]: scrivi la risposta pubblica in 4 righe: grazie per avercelo detto, riconosci il punto concreto senza scuse, cosa abbiamo fatto o faremo, invito a continuare in privato. Calma, senza polemiche.

## Messaggi tipici

- **Prenotazione:** «Ciao! Sì, abbiamo un tavolo [giorno] alle [ora] per [N]. Lo prenoto a nome di [nome]. Per gruppi di più di [N] chiediamo una caparra di [importo]. Teniamo il tavolo [15 minuti] dopo l'orario della prenotazione.»
- **Ordine a domicilio:** «Ciao! Ecco il menù: [link o elenco breve]. Consegniamo a [zone] per [costo], ci vogliono [tempo]. Cosa ti mando?»
- **Conferma dell'ordine:** «Fatto: [ordine] per [totale], pagamento con [metodo]. Parte tra [tempo] per [indirizzo].»
- **Su ordinazione:** «Sì, possiamo farla per il [data]. [Prodotto] per [N] persone costa [prezzo]. La confermiamo con una caparra di [importo] entro il [data]. Te la preparo?»
- **Chiuso:** «In questo momento siamo chiusi ([orari]). Lasciaci il tuo ordine o la tua prenotazione e te la confermiamo appena apriamo.»

## Cosa non si fa mai

- **Allergeni e ingredienti:** mai affermare «non contiene X» se non è verificato nella ricetta vera. Un errore qui è un problema di salute, e l'informazione sugli allergeni è un obbligo di legge.
- Prezzi solo dal menù e dalla scheda; promozioni con il costo sotto gli occhi.
- Prenotazioni: il bot prende la richiesta; la conferma finale la dà una persona se la sala è quasi piena.
- Recensioni: mai polemiche in pubblico, mai recensioni inventate, mai offrire soldi per averne una.
- Autorizzazioni, HACCP, controlli sanitari e fatturazione sono tuoi; l'assistente ti ricorda le scadenze se le carichi.
- Foto di clienti in sala senza permesso: no.

## Questa settimana

Calcola il costo dei tuoi 5 piatti più venduti con il Prompt 1. Ce n'è quasi sempre uno che non lascia margine.
