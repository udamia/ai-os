---
name: configurar-celular
description: Deixa o aplicativo do Claude do celular conectado a esta pasta, para acompanhar e mandar trabalhos pelo telefone. Usa-se somente quando escrevem o comando /configurar-celular (no Codex, $configurar-celular).
disable-model-invocation: true
---

# O seu assistente, no aplicativo do celular

1. Que ela instale o aplicativo **Claude** (iPhone ou Android) e entre com a mesma conta que usa no computador.
2. No computador, com esta pasta aberta, que escreva `/remote-control`. Aparece um código QR ou um link: ela abre com o celular.
3. No aplicativo, aba **Code**, vê esta mesma conversa. Que peça dali: «Como estamos?».
4. Que mande a foto de uma nota fiscal: se registra com o subagente `ordenador-de-facturas`.

Deixe o computador ligado: é dali que o seu assistente trabalha. Guia oficial: https://code.claude.com/docs/en/remote-control

Se ela preferir conversar como com uma pessoa, existe `/configurar-telegram`.

Some `- [x] /configurar-celular` em `contexto/mis-opciones.md`.
