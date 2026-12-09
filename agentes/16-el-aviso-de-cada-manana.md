# Agente 16 · L'avviso di ogni mattina

Per qualsiasi professionista o attività · **Tipo:** Sveglia · **App e piano minimo:** Claude Code (l'app di Claude, scheda Code) sulla tua cartella; Gmail e Calendar facoltativi

## Il profilo

| | |
|---|---|
| Cosa guarda | I tuoi pagamenti e scadenze, i follow-up dei clienti e le tue attività (in `clientes-privado/`); se ci sono connettori, le e-mail senza risposta e il calendario di oggi. |
| Mai | invia, cancella o cambia il calendario. |
| Dove lascia il risultato | `trabajos/manana-<fecha>.md`, le bozze in `trabajos/borradores/` e un avviso breve su Telegram se l'hai configurato. |
| Quando ti chiede l'OK | Prima di inviare qualsiasi bozza. |

## L'istruzione (è pronta: è la Skill `manana`)

```
Dal lunedì al venerdì alle 7:30, fai questo: usa la Skill manana. Esegui python herramientas/aviso_manana.py (su Mac, python3), aggiungi le e-mail senza risposta e il calendario di oggi se ho i connettori, salva il resoconto in trabajos/ e lascia le 3 bozze più urgenti in trabajos/borradores/. Non inviare niente, non cancellare niente e non cambiare il calendario. Se il bot degli avvisi è configurato, alla fine esegui python herramientas/aviso_manana.py --telegram.
```

## Dove lo programmi

Nell'app di Claude, scheda **Code**, con la tua cartella aperta: **Scheduled > New task > Set up manually** e, nelle opzioni avanzate, **solo su questo computer** (serve la tua cartella). La guida passo dopo passo e le alternative (senza Claude, nel cloud) sono in `tareas-programadas/aviso-de-la-manana.md`.

**Prima, una prova a mano:** scrivi «Come siamo messi?». Se il risultato ti serve per tre giorni, solo allora programmalo.

Riceverai: alle 7:30, le prime cose da fare oggi, in 10 righe, con le bozze pronte.
