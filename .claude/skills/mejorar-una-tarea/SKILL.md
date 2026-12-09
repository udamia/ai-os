---
name: mejorar-una-tarea
description: Sceglie l'attività della settimana che conviene toglierti di dosso e la trasforma in qualcosa che fa l'assistente (un modello, una Skill, un promemoria automatico), una alla volta, con una settimana di prova a mano prima di lasciarla andare da sola. Usala quando dicono «cosa automatizzo adesso?», «questo lo faccio a mano ogni settimana», «migliora questa attività», «cosa insegno all'assistente questa settimana», il venerdì, o quando aprender ha segnalato una lezione per la terza volta.
---

# Migliorare un'attività: l'attività della settimana

Una a settimana, finita. Non un piano di dieci cose: un'attività che venerdì non fai più tu. Dopo un mese così l'assistente diventa davvero utile e inizi a vedere da solo quali vengono dopo.

## Quando

- Venerdì pomeriggio, 20 minuti: si sceglie quella della settimana dopo.
- Quando un'attività ti «pesa» a metà settimana.
- Quando `aprender` ha segnalato la stessa lezione per la terza volta: non è più una lezione, è qualcosa da costruire.

## Cosa legge prima di chiedere

`contexto/prioridades.md`, `contexto/sobre-mi.md` (cosa gli pesa di più), `decisiones/registro.md` (cosa si è già costruito o scartato), `memoria/lecciones.md`, le Skill che esistono e `trabajos/` degli ultimi 14 giorni (lì si vede cosa è stato chiesto a mano più volte).

## 1 · Trovare il candidato: tre cassetti

Invece di parlare di «cosa automatizzare», si ripassa la settimana con tre domande, in quest'ordine:

1. **Il cassetto delle ripetizioni:** «Cosa hai scritto o spiegato questa settimana a più di una persona quasi con le stesse parole?» (messaggi, preventivi, indicazioni, il solito «ecco i dati»).
2. **Il cassetto dei rinvii:** «Cosa non si è fatto, o si è fatto tardi, perché non ci sei arrivato?» (incassare, rispondere, chiedere una recensione, aggiornare il foglio).
3. **Il cassetto degli spaventi:** «Cosa ti è sfuggito o è andato storto questa settimana?» (un appuntamento non confermato, una scadenza, un prezzo vecchio).

Quello che compare in due cassetti è il candidato. Se compare in tutti e tre, non c'è altro da discutere.

Uscita: fino a 3 candidati, una riga ciascuno, con il cassetto in cui sono caduti. «Quale questa settimana?»

## 2 · La scheda delle istruzioni

Prima di costruire qualsiasi cosa, il titolare spiega l'attività all'assistente **come la spiegherebbe a chi inizia a lavorare domani**, in una scheda breve che l'assistente compila con le sue risposte:

- **Parte quando:** cosa la fa partire (arriva un messaggio, è lunedì, scade qualcosa, finisce un lavoro).
- **Ha bisogno di:** da dove vengono i dati (la scheda, un foglio, un'e-mail, quello che manda il cliente).
- **Fa:** i passi, come li fai tu, anche quelli che sembrano ovvi.
- **Consegna:** cosa esce e dove va (una bozza, una riga nel foglio, un avviso).
- **Cosa decidi solo tu:** il punto in cui non vuoi che decida nessun altro (approvare, firmare, dare un prezzo fuori listino).
- **Come capisci che è andata bene:** il dettaglio che guardi per saperlo.

Se il titolare non riesce a compilare «Fa» in meno di 8 passi chiari, l'attività non è ancora pronta da delegare: si annota come «da guardare con calma» e si sceglie un altro candidato. Non è un fallimento, è un'informazione.

## 3 · Cosa si fa con l'attività?

Con la scheda compilata, una di tre, in quest'ordine:

| Verdetto | Quando | Cosa succede |
|---|---|---|
| **Toglierla** | Nessuno se ne accorge se smette di farsi, o si fa «perché si è sempre fatta» | Smette di farsi. Si annota in `decisiones/registro.md`. È il risultato migliore possibile |
| **Accorciarla** | Serve, ma metà dei passi è copiare, cercare o mettere in bella | L'assistente prende quei passi; il titolare tiene la decisione. È il caso più comune |
| **Tenerla** | È puro giudizio tuo o è quello che il cliente apprezza di te di persona | Non si tocca. Si annota perché non si riproponga |

## 4 · Quanto fa da solo: tre marce

Per quello che si «accorcia», l'assistente parte dalla marcia più bassa e sale solo quando una settimana è andata liscia.

| Marcia | Come funziona | Passa alla successiva quando |
|---|---|---|
| **Con te accanto** | Glielo chiedi ogni volta e guardi ogni risultato | Cinque volte di fila senza correggere niente |
| **Ti lascia la bozza** | Lo fa senza che glielo chiedano (o con un'attività programmata) e ti lascia il risultato da approvare | Due settimane in cui hai approvato quasi tutto senza cambiare niente |
| **Ti segnala solo l'insolito** | Lo fa e lo salva; ti mostra solo quello che esce dal normale | Mai per quello che invia, incassa, pubblica o cancella: quello resta sempre con il tuo OK |

Tutto quello che tocca soldi, clienti o qualcosa di pubblico non supera la seconda marcia. Punto.

## 5 · La cosa più piccola che funziona

Costruisci il minimo che risolve la scheda, in quest'ordine, e fermati alla prima che basta:

1. **Un modello** in `plantillas/` che l'assistente compila quando glielo chiedi.
2. **Una Skill** con i passi della scheda (`memoria-y-skills`, sezione 4), perché qualsiasi sessione la faccia allo stesso modo.
3. **Un promemoria o un'attività programmata** (`tareas-programadas/`), solo quando la Skill ha funzionato a mano per una settimana.
4. **Un piccolo script** in `herramientas/` se la parte di copiare e mettere in ordine è sempre uguale.

In cima al file che si crea va una riga: «Settimana di prova: dal [data]. Eseguire a mano e leggere ogni risultato fino al [data + 7]». Fino a quella data non si programma e non sale di marcia.

## 6 · Il venerdì dopo

Prima di scegliere la successiva, si misura quella della settimana con l'ultima riga della scheda («come capisci che è andata bene») e un numero semplice: quante volte è girata, quante volte è servito correggerla, quanto tempo ti ha restituito. Tre risultati possibili: sale di marcia, resta uguale un'altra settimana, o torna alla scheda perché mancava qualcosa.

## Cosa lascia ogni volta

- Una voce in `decisiones/registro.md`: l'attività, il verdetto, la marcia e le date della settimana di prova.
- Quello che si è costruito (modello, Skill, attività o script), con la sua riga di settimana di prova.
- Una chiusura di 6 righe: quale attività, quale cassetto, cosa si è costruito, come si misura, quando si rivede.

## Regole

- Un'attività a settimana. La seconda aspetta il venerdì dopo.
- Togliere prima di accorciare; accorciare prima di costruire qualcosa di nuovo.
- Niente che invia, incassa, pubblica o cancella supera «ti lascia la bozza».
- Se la scheda delle istruzioni non si riesce a scrivere, l'attività non si delega ancora.
- Si toccano solo `decisiones/registro.md` e quello che si costruisce.
