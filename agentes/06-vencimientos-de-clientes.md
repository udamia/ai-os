# Agente 06 · Scadenze dei clienti

Per commercialisti, consulenti e agenzie con clienti fissi · **Tipo:** Sveglia · **App e piano minimo:** Claude a pagamento, con Drive e Gmail

## Il profilo

| | |
|---|---|
| Cosa guarda | Il foglio delle scadenze. |
| Mai | cambia il foglio o invia. |
| Dove lascia il risultato | L'elenco della settimana e i promemoria. |
| Quando ti chiede l'OK | Prima di inviare, pubblicare, creare o cambiare qualsiasi cosa |

## L'istruzione (cambia le [parentesi quadre])

```
Ogni venerdì alle 10, apri il foglio [Scadenze clienti] in Google Drive (colonne: cliente, e-mail, cosa scade, data). Fammi l'elenco, per data, delle scadenze della settimana prossima. Per ogni cliente prepara un promemoria come bozza: un saluto con il suo nome, cosa scade e quando, cosa mi serve ed [entro quando], e un ringraziamento. Massimo 5 righe. Se una data non è chiara, dimmelo e salta quel promemoria. Non cambiare il foglio e non inviare niente.
```

## Dove lo programmi

Con un orario. In Claude: un'attività programmata dalla chat (Scheduled > New task) o in Claude Code (Scheduled > New task). In ChatGPT: una chat nuova con l'orario scritto nell'istruzione. In Gemini: azioni programmate o Task. Vedi `tareas-programadas/LEEME.md`.

**Prima, una prova a mano:** incolla l'istruzione in una chat e cambia l'orario con «adesso» (oppure «prendi l'ultima e-mail»). Se il risultato ti serve per una settimana, solo allora programmalo.

Riceverai: il venerdì, la settimana prossima a colpo d'occhio e i promemoria pronti. Non sostituisce il tuo scadenzario (F24, dichiarazioni, versamenti): lo accompagna.
