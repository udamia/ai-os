# Agente 15 · La famiglia in ordine

**Tipo:** Sveglia · **App e piano minimo:** Claude o Gemini a pagamento, con Gmail e Calendar

## Il profilo

| | |
|---|---|
| Cosa guarda | Solo le e-mail dei mittenti che scegli. |
| Mai | risponde o legge altre e-mail. |
| Dove lascia il risultato | Un riepilogo e, dopo il tuo sì, gli eventi nel calendario. |
| Quando ti chiede l'OK | Prima di inviare, pubblicare, creare o cambiare qualsiasi cosa |

## L'istruzione (cambia le [parentesi quadre])

```
Ogni domenica alle 18, leggi le e-mail di questa settimana arrivate solo da questi mittenti: [la scuola], [l'amministratore di condominio], [la società sportiva]. Non aprire altre e-mail. Scrivimi un riepilogo della settimana che arriva: cosa succede, cosa dobbiamo fare o firmare e le scadenze, per data. Se qualcosa c'è solo in un allegato, dimmelo. Poi proponimi gli eventi per il calendario e aspetta il mio sì prima di crearli. Non rispondere a nessuno.
```

## Dove lo programmi

Con un orario. In Claude: un'attività programmata dalla chat (Scheduled > New task) o in Claude Code (Scheduled > New task). In ChatGPT: una chat nuova con l'orario scritto nell'istruzione. In Gemini: azioni programmate o Task. Vedi `tareas-programadas/LEEME.md`.

**Prima, una prova a mano:** incolla l'istruzione in una chat e cambia l'orario con «adesso» (oppure «prendi l'ultima e-mail»). Se il risultato ti serve per una settimana, solo allora programmalo.
