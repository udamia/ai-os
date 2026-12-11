---
name: ver-opciones
description: Muestra todo lo que se puede sumar a este Segundo Cerebro, en fichas simples con su comando, y marca con ✅ lo que la persona ya usa. Usala cuando escriban «/ver-opciones», «ver opciones», «el menú» o «qué más puedo hacer con esto». También cuando pidan una configuración sin la barra («configurá WhatsApp», «configurar-instagram»): decile el comando exacto.
---

# Ver opciones

1. Corré `python herramientas/opciones.py` (en Mac, `python3`).
2. Mostrá las fichas completas y en ese orden, con sus emojis y con el ✅ donde aparezca. Los comandos, con la barra adelante.
3. Cerrá con una sola línea: «También las tenés en el archivo `opciones.html` de tu carpeta: se abre con doble clic.»

Las fichas quedan a la vista y la persona decide cuándo usar una. No preguntes cuál quiere ni propongas empezar. Si ninguna tiene ✅, mostralas y listo, sin comentarlo.

Si no hay Python, leé la lista `FICHAS` de `herramientas/opciones.py` y mostrala igual.

Cuando una puesta en marcha termina sin dejar un rastro que el programa pueda ver (correo, agentes, asistentes, celular, copia, producto, meta, experto), la Skill que la hizo suma un renglón en `contexto/mis-opciones.md`: `- [x] /configurar-correo`.

En Codex, los comandos se escriben con `$`: `$configurar-whatsapp`.

Si alguien pide una configuración sin la barra, no la arranques por tu cuenta: decile en una frase qué escribir, por ejemplo: «Escribí `/configurar-whatsapp` y lo hacemos juntos, paso a paso». Esos comandos existen todos, aunque no los veas entre tus Skills.
