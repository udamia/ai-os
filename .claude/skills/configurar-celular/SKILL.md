---
name: configurar-celular
description: Deja la app de Claude del celular conectada con esta carpeta, para seguir y mandar trabajos desde el teléfono. Se usa solamente cuando escriben el comando /configurar-celular (en Codex, $configurar-celular).
disable-model-invocation: true
---

# Tu asistente, en la app del celular

1. Que instale la app **Claude** (iPhone o Android) y entre con la misma cuenta que usa en la computadora.
2. En la computadora, con esta carpeta abierta, que escriba `/remote-control`. Aparece un código QR o un enlace: lo abre con el celular.
3. En la app, pestaña **Code**, ve esta misma charla. Que pida desde ahí: «¿Cómo estamos?».
4. Que mande la foto de una factura: se carga con el subagente `ordenador-de-facturas`.

Dejá tu computadora encendida: desde ahí trabaja tu asistente. Guía oficial: https://code.claude.com/docs/en/remote-control

Si prefiere chatear como con una persona, existe `/configurar-telegram`.

Sumá `- [x] /configurar-celular` en `contexto/mis-opciones.md`.
