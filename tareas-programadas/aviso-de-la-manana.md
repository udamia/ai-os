# Attività · L'avviso del mattino

- **Quando:** dal lunedì al venerdì alle 7:30 (o mezz'ora prima di iniziare).
- **Dove funziona meglio:** l'app di Claude sul tuo computer, come attività programmata su questa cartella (ha bisogno della cartella, quindi non è un'attività nel cloud). Se vuoi che giri a computer spento, vedi l'opzione 3.
- **Cosa non fa mai:** inviare, cancellare o pagare. Lascia il resoconto in `trabajos/` e, se l'hai configurato, un avviso breve su Telegram.

## Opzione 1 · Provalo a mano (fallo prima)

Nel tuo assistente, dentro la cartella:

```
Come siamo messi?
```

Usa la Skill `manana`. Se il risultato ti serve tre giorni di fila, programmalo.

## Opzione 2 · Che vada da solo sul tuo computer (consigliata)

Nell'app di Claude: scheda **Code**, apri questa cartella e nel menu **Scheduled** tocca **New task** > **Set up manually**. Nelle opzioni avanzate scegli di eseguirla **solo su questo computer** (così vede la tua cartella). Incolla questa istruzione:

```
Dal lunedì al venerdì alle 7:30, fai questo: usa la Skill manana. Esegui python herramientas/aviso_manana.py (su Mac, python3), aggiungi le e-mail senza risposta e il calendario di oggi se ho i connettori, salva il resoconto in trabajos/ e lascia le 3 bozze più urgenti in trabajos/borradores/. Non inviare niente, non cancellare niente e non cambiare il calendario. Se il bot degli avvisi è configurato, alla fine esegui python herramientas/aviso_manana.py --telegram.
```

A quell'ora il computer deve essere acceso (o non in sospensione). La prima volta tocca **Run now** e leggi il risultato.

## Opzione 3 · A computer spento (se il tuo piano lo permette)

Le attività programmate nel cloud di Claude Code (`/schedule` nel terminale o claude.ai/code/routines) girano senza il tuo computer, ma lavorano su una copia del tuo repository su GitHub e non vedono `clientes-privado/` (che non si carica). Servono per la parte di e-mail e calendario con i connettori, non per i tuoi pagamenti e follow-up. Se vuoi tutte e due le cose a computer spento, l'alternativa è lasciare acceso un piccolo computer o usare l'opzione 2 su uno sempre acceso.

## Opzione 4 · Solo l'avviso, senza Claude

Se vuoi solo i numeri di pagamenti, follow-up e attività, non ti serve l'IA: l'utilità di pianificazione del tuo sistema operativo può eseguire `python herramientas/aviso_manana.py --telegram` ogni mattina. Chiedi al tuo assistente di guidarti a creare quell'attività sul tuo computer (Windows: Utilità di pianificazione; Mac: un'attività «launchd» o un promemoria con Comandi Rapidi). Legge e basta e non costa niente.

## Prima di lasciarlo andare da solo

1. Eseguilo una volta a mano e controlla il risultato.
2. Se manca qualcosa, aggiungilo in `clientes-privado/` (pagamenti, follow-up, attività): l'avviso mostra solo quello che c'è scritto lì.
3. Nella prima settimana, leggi ogni risultato.
