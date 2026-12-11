---
name: configurar-correo
description: Conecta el correo y el calendario de la persona, para que el asistente le diga qué contestar y a quién ve hoy. Se usa solamente cuando escriben el comando /configurar-correo (en Codex, $configurar-correo). Mencionar un correo en una charla no la activa.
disable-model-invocation: true
---

# Tu correo y tu calendario

1. Contale qué logra: cada mañana sabe qué correos esperan respuesta y qué tiene en la agenda. El asistente lee y prepara borradores; los envía ella.
2. En la app de Claude: **Ajustes > Conectores > Gmail > Conectar**. Se abre una ventana de Google: elige su cuenta y acepta. Su contraseña la escribe solo ahí.
3. Que cierre y vuelva a abrir esta carpeta. Probá: «¿Qué correos de hoy esperan respuesta?». Mostrale tres, en una línea cada uno.
4. Lo mismo con **Google Calendar**. Probá: «¿Qué tengo mañana?».
5. Si usa Outlook u otro correo, buscalo en esa misma lista de conectores. Más detalle: `referencias/conectores.md`.
6. Corré la Skill `manana`: ahora suma correos y agenda.

Para cerrar, sumá `- [x] /configurar-correo` en `contexto/mis-opciones.md` (creá el archivo si no está).
