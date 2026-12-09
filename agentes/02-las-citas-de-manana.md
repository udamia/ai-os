# Agente 02 · Gli appuntamenti di domani

Per studi, agenzie immobiliari e mestieri con sopralluoghi · **Tipo:** Sveglia · **App e piano minimo:** Claude o ChatGPT a pagamento, con Gmail e Calendar

## Il profilo

| | |
|---|---|
| Cosa guarda | Il calendario di domani e le e-mail con quelle persone. |
| Mai | invia o cambia il calendario. |
| Dove lascia il risultato | Il calendario e le conferme. |
| Quando ti chiede l'OK | Prima di inviare, pubblicare, creare o cambiare qualsiasi cosa |

## L'istruzione (cambia le [parentesi quadre])

```
Dal lunedì al venerdì alle 17, guarda i miei appuntamenti del giorno lavorativo successivo (il venerdì, quelli del lunedì). Per ogni appuntamento con un cliente: 1) prepara una conferma come bozza, breve e cordiale, con giorno, ora e [indirizzo o link della videochiamata]; 2) cerca le ultime e-mail con quella persona e dimmi in 2 righe cosa devo preparare. Se mancano il nome o l'e-mail, dimmelo. Non inviare niente e non cambiare il calendario.
```

## Dove lo programmi

Con un orario. In Claude: un'attività programmata dalla chat (Scheduled > New task) o in Claude Code (Scheduled > New task). In ChatGPT: una chat nuova con l'orario scritto nell'istruzione. In Gemini: azioni programmate o Task. Vedi `tareas-programadas/LEEME.md`.

**Prima, una prova a mano:** incolla l'istruzione in una chat e cambia l'orario con «adesso» (oppure «prendi l'ultima e-mail»). Se il risultato ti serve per una settimana, solo allora programmalo.

Riceverai: alle 17, il calendario di domani con cosa preparare e le conferme pronte.
