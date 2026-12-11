---
name: configurar-celular
description: Collega l'app di Claude del telefono con questa cartella, per seguire e mandare lavori dal telefono. Si usa soltanto quando scrivono il comando /configurar-celular (in Codex, $configurar-celular).
disable-model-invocation: true
---

# Il tuo assistente, nell'app del telefono

1. Che installi l'app **Claude** (iPhone o Android) ed entri con lo stesso account che usa sul computer.
2. Sul computer, con questa cartella aperta, che scriva `/remote-control`. Compare un codice QR o un link: lo apre con il telefono.
3. Nell'app, scheda **Code**, vede questa stessa conversazione. Che chieda da lì: «Come andiamo?».
4. Che mandi la foto di una fattura: si registra con il subagente `ordenador-de-facturas`.

Lascia il computer acceso: è da lì che lavora il tuo assistente. Guida ufficiale: https://code.claude.com/docs/en/remote-control

Se preferisce chattare come con una persona, c'è `/configurar-telegram`.

Aggiungi `- [x] /configurar-celular` in `contexto/mis-opciones.md`.
