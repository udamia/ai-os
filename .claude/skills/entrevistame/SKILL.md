---
name: entrevistame
description: Una conversazione guidata per tirarti fuori dalla testa qualcosa che non è ancora scritto (un'idea, un piano, come fai una cosa che sai solo tu, una decisione difficile) e lasciarlo in ordine in un file. Usala quando dicono «intervistami», «fammi domande su X», «aiutami a pensare a X», «voglio mettere su carta questa idea», «completiamo quello che manca della mia attività». Quello che si conferma va in contexto/ o decisiones/; il resto resta nel file della conversazione.
---

# Intervistami: la conversazione con chi prende appunti

Per quello che hai in testa e non in un file. L'assistente fa da intervistatore e da segretario insieme: fa domande brevi, ogni tanto ripete quello che ha capito e alla fine ti lascia una scheda in ordine con cosa è chiaro, cosa resta da decidere e cosa bisogna scoprire.

## Tre tipi di conversazione

| Tipo | A cosa serve | Come finisce |
|---|---|---|
| **Fissare un'idea** | Un servizio nuovo, una promozione, un cambiamento nel modo di lavorare | Una scheda con l'idea scritta in bella e i prossimi passi |
| **Fare un piano** | Qualcosa con date e parti (trasferire il negozio, una stagione, un lancio) | Un piano settimana per settimana, con chi fa cosa |
| **Completare il contesto** | Quello che l'assistente ancora non sa della tua attività o di te | Le pagine di `contexto/` aggiornate |

Se non è chiaro quale, è la prima domanda.

## Prima della prima domanda

1. Leggi `AGENTS.md` e quello che in `contexto/` tocca il tema. Quello che è già scritto non si richiede; se serve, si conferma in una riga («ho segnato che apri dalle 9 alle 18: è ancora così?»).
2. Apri la scheda della conversazione in `trabajos/charlas/AAAA-MM-GG-<tema>.md` (se ce n'è già una sullo stesso tema, chiedi se continuare quella). In alto: tema, tipo di conversazione, data e le tre sezioni vuote qui sotto.
3. Una riga per il titolare: dove sta la scheda e come andrà la conversazione («domande brevi, ogni tre ti riassumo cosa ho capito, fermati quando vuoi»).

## Come va la conversazione

- **Una domanda, breve.** Se la risposta ha bisogno di un esempio, dagliene uno del suo settore, detto come esempio.
- **Dal grande al piccolo:** prima a cosa serve e per chi; poi come; alla fine quanto e quando.
- **Ogni tre risposte, l'eco:** l'assistente ripete in due o tre righe quello che ha capito («allora: X, Y, e Z resta aperto») e lo scrive nella scheda. Se l'eco è sbagliata, il titolare la corregge lì e la scheda si corregge. Così i malintesi non si accumulano.
- **Prima di cambiare tema e prima di fermarsi, la scheda si scrive sempre.** Se la scrittura non riesce, dillo e sistemalo prima di continuare.
- **Quello che non si sa non si inventa:** va in «Da scoprire», con chi lo può sapere (il commercialista, un fornitore, guardare un foglio).
- **Quello che propone l'assistente si segna come proposta.** Quello che dice il titolare va con le sue parole quando la formulazione conta (un prezzo, una frase che usa, un nome).
- **Le decisioni si tengono separate dalle idee:** «lo facciamo così» è una decisione; «si potrebbe» è un'idea.
- Quando il tema si esaurisce o il titolare dice «fermiamoci», ci si ferma. Un'ultima domanda, solo se non è stata coperta: «Cosa ti preoccupa di questo che non ti ho chiesto?».

## La scheda

```
# <Tema> · conversazione del <data> · tipo: <fissare un'idea / fare un piano / completare il contesto>
Stato: in corso | in pausa | finita

## Cosa è chiaro
- <fatto o decisione, con le parole del titolare se conta>

## Cosa resta da decidere
- <opzione A / opzione B, quale informazione serve per decidere>

## Da scoprire
- <cosa> → <chi o dove>

## Proposte dell'assistente (non confermate)
- <idea>

## La conversazione, in ordine
- <ora> · <tema della domanda> · <cosa ha detto, in una riga>
```

Se una risposta successiva cambia una precedente, la precedente non si cancella: si aggiunge «(cambiato: vedi <ora>)».

## Alla chiusura o alla pausa

1. Rileggi la scheda cercando contraddizioni (due cose che non possono essere vere insieme). Si segnano in «Cosa resta da decidere»; l'assistente non sceglie al posto del titolare.
2. **Conversazione sul contesto:** quello che sta in «Cosa è chiaro» va alla pagina di `contexto/` che corrisponde, senza sovrascrivere quello di cui non si è parlato, con la data. Le decisioni vanno in `decisiones/registro.md`. Il resto resta nella scheda.
3. **Idea o piano:** la scheda è il risultato. Se ne è uscita un'attività ripetuta da delegare, proponi `mejorar-una-tarea`; se ne è uscito un prodotto o servizio nuovo, `lanzar-producto`. Non partono da sole.
4. Chiudi in 5 righe: dove sta la scheda, cosa è andato in `contexto/` o `decisiones/`, cosa resta da decidere, cosa bisogna scoprire e da dove si riprende.

## Cosa non fa

- Non invia niente, non cambia regole di `AGENTS.md` senza l'OK e non chiede né conserva password o dati dei clienti.
- Non trasforma una sua proposta in un dato dell'attività: in `contexto/` arriva solo quello che il titolare ha confermato.
