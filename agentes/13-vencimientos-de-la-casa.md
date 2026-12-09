# Agente 13 · Le scadenze di casa

**Tipo:** Sveglia · **App e piano minimo:** Claude a pagamento, con Drive e Calendar

## Il profilo

| | |
|---|---|
| Cosa guarda | Il foglio delle scadenze e il tuo calendario. |
| Mai | paga o entra nei siti, nemmeno in quello della banca. |
| Dove lascia il risultato | L'elenco e, dopo il tuo sì, i promemoria. |
| Quando ti chiede l'OK | Prima di inviare, pubblicare, creare o cambiare qualsiasi cosa |

## L'istruzione (cambia le [parentesi quadre])

```
Ogni lunedì alle 9, apri il foglio [Scadenze di casa] in Google Drive (colonne: cosa, scadenza, note). Fammi l'elenco, per data, delle scadenze dei prossimi 30 giorni e cosa devo fare per ognuna. Per quelle che non hanno un promemoria nel mio calendario, proponine uno [7] giorni prima e aspetta il mio sì prima di crearlo. Non pagare niente e non entrare in nessun sito.
```

## Dove lo programmi

Con un orario. In Claude: un'attività programmata dalla chat (Scheduled > New task) o in Claude Code (Scheduled > New task). In ChatGPT: una chat nuova con l'orario scritto nell'istruzione. In Gemini: azioni programmate o Task. Vedi `tareas-programadas/LEEME.md`.

**Prima, una prova a mano:** incolla l'istruzione in una chat e cambia l'orario con «adesso» (oppure «prendi l'ultima e-mail»). Se il risultato ti serve per una settimana, solo allora programmalo.

Nel foglio, niente codice fiscale, codici o password.
