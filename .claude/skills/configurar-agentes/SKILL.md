---
name: configurar-agentes
description: Pone a trabajar un agente de la carpeta agentes/ (presupuestos sin respuesta, citas de mañana, reseñas, facturas por cobrar, vencimientos), con su día y su hora. Se usa solamente cuando escriben el comando /configurar-agentes (en Codex, $configurar-agentes). Mencionar agentes en una charla no la activa.
disable-model-invocation: true
---

# Tus agentes

Un agente hace una tarea solo, el día que la persona elige, y le deja el trabajo preparado para que lo apruebe.

1. Leé `agentes/LEEME.md`, su profesión y `contexto/sobre-mi.md` (qué le cuesta del día). Mostrale los tres que más le sirven, una línea cada uno: qué hace y qué le deja listo. Más abajo, en un renglón, los demás por nombre.
2. Con el que diga, abrí su archivo y completá los [corchetes] con su ficha.
3. Si usa su correo o su calendario, primero eso conectado (`/configurar-correo`).
4. Hacé la tarea una vez ahora, con sus datos, y mostrale el resultado. Ajustá lo que quiera.
5. Programalo como dice el archivo, con el día y la hora que elija (`tareas-programadas/LEEME.md` explica dónde). En la app de Claude: **Code > Scheduled > New task**.
6. Decile cuándo va a tener el primero y dónde le queda.

Sumá `- [x] /configurar-agentes` en `contexto/mis-opciones.md`.
