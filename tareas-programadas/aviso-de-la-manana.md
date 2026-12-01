# Tarea · El aviso de la mañana

- **Cuándo:** De lunes a viernes a las 7:30 (o media hora antes de que empieces).
- **Dónde conviene:** la app de Claude en tu computadora, como tarea programada sobre esta carpeta (necesita la carpeta, así que no es una tarea en la nube). Si querés que corra con la computadora apagada, mirá la opción 3.
- **Qué no hace nunca:** enviar, borrar ni pagar. Deja el informe en `trabajos/` y, si lo configuraste, un aviso corto en Telegram.

## Opción 1 · Probarlo a mano (hacelo primero)

En tu asistente, dentro de la carpeta:

```
¿Cómo estamos?
```

Usa la Skill `manana`. Si el resultado te sirve tres días seguidos, programalo.

## Opción 2 · Que corra solo en tu computadora (recomendada)

En la app de Claude: pestaña **Code**, abrí esta carpeta, y en el menú **Scheduled** (Programadas) tocá **New task** > **Set up manually**. En las opciones avanzadas elegí que corra **solo en esta computadora** (así ve tu carpeta). Pegá esta orden:

```
De lunes a viernes a las 7:30, hacé esto: usá la Skill manana. Corré python herramientas/aviso_manana.py (en Mac, python3), sumá los correos sin contestar y la agenda de hoy si tengo conectores, guardá el informe en trabajos/ y dejá en trabajos/borradores/ los 3 borradores más urgentes. No envíes nada, no borres nada y no cambies la agenda. Si está configurado el bot de avisos, corré python herramientas/aviso_manana.py --telegram al final.
```

La computadora tiene que estar prendida (o despierta) a esa hora. Tocá **Run now** la primera vez y leé el resultado.

## Opción 3 · Con la computadora apagada (si tu plan lo permite)

Las tareas programadas en la nube de Claude Code (`/schedule` en la terminal o claude.ai/code/routines) corren sin tu computadora, pero trabajan sobre una copia de tu repositorio en GitHub y no ven `clientes-privado/` (no se sube). Sirven para la parte de correos y agenda con conectores, no para tus cobros y seguimientos. Si querés las dos cosas con la computadora apagada, la alternativa es dejar una computadora chica prendida o usar la opción 2 en una que siempre esté encendida.

## Opción 4 · El aviso solo, sin Claude

Si solo querés los conteos de cobros, seguimientos y tareas, no hace falta la IA: el programador de tareas de tu sistema operativo puede correr `python herramientas/aviso_manana.py --telegram` cada mañana. Pedile a tu asistente que te guíe para crear esa tarea en tu computadora (Windows: Programador de tareas; Mac: un «launchd» o un recordatorio con Atajos). Es solo lectura y no gasta nada.

## Antes de dejarla sola

1. Corrila una vez a mano y revisá el resultado.
2. Si falta algo, cargalo en `clientes-privado/` (cobros, seguimiento, tareas): el aviso solo muestra lo que está escrito.
3. La primera semana, leé cada resultado.
