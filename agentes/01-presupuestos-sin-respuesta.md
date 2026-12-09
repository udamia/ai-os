# Agente 01 · Preventivi senza risposta

Per mestieri, agenzie e consulenti · **Tipo:** Sveglia · **App e piano minimo:** Claude o ChatGPT a pagamento, con Gmail

## Il profilo

| | |
|---|---|
| Cosa guarda | Le tue e-mail inviate e le risposte. |
| Mai | invia o cambia i prezzi. |
| Dove lascia il risultato | L'elenco e le bozze. |
| Quando ti chiede l'OK | Prima di inviare, pubblicare, creare o cambiare qualsiasi cosa |

## L'istruzione (cambia le [parentesi quadre])

```
Ogni lunedì alle 9, cerca tra le mie e-mail inviate i messaggi con la parola [preventivo] nell'oggetto, inviati tra 7 e 14 giorni fa. Tieni solo quelli a cui il cliente non ha risposto. Per ognuno, prepara una bozza di follow-up: un saluto con il suo nome, un riferimento al preventivo e una domanda semplice per capire se ha bisogno di qualche chiarimento. Massimo 5 righe, cordiale, senza mettere pressione. Non cambiare prezzi o condizioni e non inviare niente. Alla fine, l'elenco di clienti e date.
```

## Dove lo programmi

Con un orario. In Claude: un'attività programmata dalla chat (Scheduled > New task) o in Claude Code (Scheduled > New task). In ChatGPT: una chat nuova con l'orario scritto nell'istruzione. In Gemini: azioni programmate o Task. Vedi `tareas-programadas/LEEME.md`.

**Prima, una prova a mano:** incolla l'istruzione in una chat e cambia l'orario con «adesso» (oppure «prendi l'ultima e-mail»). Se il risultato ti serve per una settimana, solo allora programmalo.

Riceverai: il lunedì, i preventivi in sospeso con una bozza per ognuno.
