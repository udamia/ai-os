---
name: configurar-experto
description: Abre esta misma carpeta en VS Code con Claude Code, para llevar varios trabajos a la vez en pestañas. Se usa solamente cuando escriben el comando /configurar-experto (en Codex, $configurar-experto).
disable-model-invocation: true
---

# Modo experto

La misma carpeta, en una pantalla con los archivos a la izquierda y varias charlas a la vez. Todo lo que ya armó sigue igual.

1. Que instale **Visual Studio Code**, gratis, desde https://code.visualstudio.com
2. **File > Open Folder** > `mi-cerebro`. Que confirme que confía en la carpeta.
3. Extensiones (el ícono de los cuadraditos) > buscar **Claude Code**, la de Anthropic > **Install**. Iniciar sesión con su cuenta de Claude.
4. Abrir el chat: `Ctrl+Shift+P` (en Mac, `Cmd+Shift+P`) > **Claude Code: Open in New Tab**. Escribir «¿Cómo estamos?»: contesta su mismo asistente.
5. **Varias tareas a la vez:** otra pestaña con el mismo comando. Probalo: en una, un presupuesto; en la otra, las publicaciones de la semana. La costumbre que mejor anda es un trabajo por pestaña, en archivos distintos.
6. **Ver qué cambió:** cada edición se muestra antes y después, con aceptar o rechazar.
7. **Tareas con día y hora:** desde la app de Claude, en **Code > Scheduled**, sobre esta misma carpeta (`tareas-programadas/LEEME.md`).
8. **Enseñarle algo propio:** Skill `memoria-y-skills`, para convertir una tarea suya en un comando con barra.

Guía oficial: https://code.claude.com/docs/en/vs-code

Sumá `- [x] /configurar-experto` en `contexto/mis-opciones.md`.
