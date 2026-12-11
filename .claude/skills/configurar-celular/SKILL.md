---
name: configurar-celular
description: Propojí aplikaci Claude v telefonu s touto složkou, aby šlo práci sledovat a zadávat z telefonu. Použije se jen tehdy, když někdo napíše příkaz /configurar-celular (v Codexu $configurar-celular).
disable-model-invocation: true
---

# Váš asistent v aplikaci v telefonu

1. Ať si nainstaluje aplikaci **Claude** (iPhone nebo Android) a přihlásí se stejným účtem, jaký používá v počítači.
2. V počítači, s touto otevřenou složkou, ať napíše `/remote-control`. Objeví se QR kód nebo odkaz: otevře ho telefonem.
3. V aplikaci na kartě **Code** vidí tentýž rozhovor. Ať se odtud zeptá: „Jak na tom jsme?“.
4. Ať pošle fotku faktury: zapíše ji subagent `ordenador-de-facturas`.

Nechte počítač zapnutý: odtud váš asistent pracuje. Oficiální průvodce: https://code.claude.com/docs/en/remote-control

Když si raději píše jako s člověkem, je tu `/configurar-telegram`.

Přidej `- [x] /configurar-celular` do `contexto/mis-opciones.md`.
