# Agente 07 · Fatture da incassare

Per mestieri, consulenti e piccole aziende · **Tipo:** Sveglia · **App e piano minimo:** Claude a pagamento, con Drive e Gmail

## Il profilo

| | |
|---|---|
| Cosa guarda | Il foglio delle fatture emesse. |
| Mai | invia o tocca la banca o la fatturazione elettronica. |
| Dove lascia il risultato | Quelle scadute, il totale e i solleciti. |
| Quando ti chiede l'OK | Prima di inviare, pubblicare, creare o cambiare qualsiasi cosa |

## L'istruzione (cambia le [parentesi quadre])

```
Ogni giovedì alle 9, apri il foglio [Fatture emesse] in Google Drive (colonne: cliente, e-mail, numero, importo, scadenza, stato). Trova le fatture segnate come «da incassare» scadute da almeno [7] giorni. Per ognuna prepara un sollecito di pagamento come bozza: un saluto con il suo nome, numero, importo e scadenza, una frase gentile e il mio contatto per domande. Massimo 5 righe, mai con tono duro. Non scrivere coordinate bancarie (IBAN): le aggiungo io. Non cambiare il foglio e non inviare niente. Alla fine, dimmi il totale.
```

## Dove lo programmi

Con un orario. In Claude: un'attività programmata dalla chat (Scheduled > New task) o in Claude Code (Scheduled > New task). In ChatGPT: una chat nuova con l'orario scritto nell'istruzione. In Gemini: azioni programmate o Task. Vedi `tareas-programadas/LEEME.md`.

**Prima, una prova a mano:** incolla l'istruzione in una chat e cambia l'orario con «adesso» (oppure «prendi l'ultima e-mail»). Se il risultato ti serve per una settimana, solo allora programmalo.

Riceverai: le fatture scadute, il totale da incassare e un sollecito cordiale per ognuna. Un cliente con più fatture? Aggiungi: «Prepara un solo sollecito con l'elenco di tutte.»
