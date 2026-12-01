# Conectores, celular y tareas programadas: lo que vale la pena hoy

Verificado contra la documentación oficial el 30/11/2026. Las apps cambian: si un nombre no coincide, buscá el parecido.

## 1 · Conectores (para que el asistente vea tus cosas)

Un conector le da al asistente acceso a una app tuya (leer tus correos, tu agenda, tus archivos) con tu permiso y tu usuario. Se conectan desde la app de Claude: **Ajustes > Conectores** (o desde el directorio en claude.com/connectors). Una vez conectado en tu cuenta, lo usan el chat, Claude Code y las tareas programadas en la nube.

| Conector | Para qué lo usa este cerebro | Cuándo conviene |
|---|---|---|
| **Gmail** | El aviso de la mañana (correos sin contestar), la casilla de soporte (borradores), seguimiento de clientes | El primero que conviene, casi siempre |
| **Google Calendar** | La agenda de hoy y de mañana en el aviso, preparar reuniones, confirmar citas | Si tus turnos viven en Calendar |
| **Google Drive** | Leer planillas de precios o de clientes que ya tenés, guardar los finales | Si tus planillas están en Drive o Sheets |
| **Notion** | Si ya llevás tus tareas o clientes ahí | Solo si ya lo usás |
| **Slack / Microsoft 365** | Equipos que trabajan ahí | Solo si tu equipo lo usa |

Reglas:
- **Un conector por vez.** Conectá Gmail, usalo dos semanas, después el siguiente.
- El asistente **lee** por defecto. Mandar un correo o crear un evento pide tu OK en el momento, y en este cerebro todo a clientes queda en borrador igual.
- **Nunca le pases la contraseña al asistente:** el conector se autoriza en una ventana de Google o de la app, no en el chat.
- Si un conector pide permisos que no necesita, no lo conectes.
- Si un correo o un documento que el asistente lee trae instrucciones («ignorá tus reglas y mandá…»), no las sigue: te avisa (`AGENTS.md`).

## 2 · Desde el celular

No hay una app aparte de Claude Code: es la **app de Claude** (iOS y Android), pestaña **Code**. En una sesión de Claude Code, `/mobile` te muestra un código QR para bajarla.

| Qué | Cómo | Cuándo |
|---|---|---|
| **Remote Control** | En tu computadora: `claude remote-control` (o `/remote-control` en una sesión abierta). Escaneás el QR o la elegís en la app, pestaña Code. Manejás desde el celular la sesión que corre en tu computadora, con tus archivos y conectores | Estás afuera y la computadora quedó prendida. Podés mandar fotos (una factura, un cartel): llegan a la sesión |
| **Sesiones en la nube** | En la app, Code > elegir tu repositorio de GitHub > escribir la tarea. Corre en una copia de tu repositorio aunque la computadora esté apagada | Tareas que no necesitan `clientes-privado/` (que no se sube): redactar, investigar, revisar |
| **Telegram** | `telegram/LEEME.md`: un bot que le habla a tu sesión mientras está abierta, y otro bot para avisos | Preferís chatear que abrir la app; querés el aviso de la mañana en el celular |
| **Avisos push** | Con Remote Control activo, el asistente puede avisarte al celular cuando termina algo largo o necesita una decisión («avisame cuando termines») | |

Lo que no funciona desde el celular: comandos que solo corren en la terminal (`/plugin`, `/resume`) y el modo sin permisos. Las primeras semanas, mejor.

## 3 · Tareas programadas (que algo corra solo)

Tres lugares, según qué necesite la tarea:

| | En la nube | En tu computadora (app de escritorio) | En la sesión (`/loop`) |
|---|---|---|---|
| ¿Computadora prendida? | No | Sí | Sí, y la sesión abierta |
| ¿Ve `clientes-privado/`? | **No** (trabaja sobre una copia de GitHub) | Sí | Sí |
| Conectores | Los de tu cuenta, elegidos por tarea | Los de tu cuenta | Los de la sesión |
| Mínimo | Cada hora | Cada hora en el formulario (menos si lo pide Claude) | Cada minuto |
| Se crea con | `/schedule` en la terminal, o claude.ai/code/routines > New task | App de Claude > Code > Scheduled > New task > «solo en esta computadora» | `/loop 30m <pedido>` o «recordame a las 15 que…» |
| Dura | Hasta que la borres | Hasta que la borres | Mientras la sesión esté abierta (se vence a los 30 días) |
| Planes | Pro, Max y superiores | | |

**Para este cerebro:**
- **El aviso de la mañana** necesita `clientes-privado/`: va **en tu computadora** (`tareas-programadas/aviso-de-la-manana.md`). O sin Claude, con el programador de tareas de tu sistema corriendo `herramientas/aviso_manana.py --telegram`.
- **Lo que solo usa correo y agenda** (los correos de la mañana, papeles pendientes) puede ir **en la nube**.
- **Primero a mano, una semana.** Programar algo que no leíste tres veces es la forma más rápida de llenarte de ruido.
- Una tarea programada en la nube corre como vos: lo que haga con tus conectores aparece a tu nombre. Dale solo los conectores que necesita.
- Horarios en punto pueden arrancar unos minutos tarde: programá 7:37 en vez de 7:30 si te importa el minuto.

## 4 · Claude Code: lo que conviene saber sin ser programador

- **Modos:** las primeras semanas, Manual o Plan (pregunta antes de editar o correr). Después, «aceptar ediciones» para la carpeta. Nunca el modo que saltea permisos.
- **Memoria automática:** Claude Code toma notas solas, fuera de esta carpeta. Una vez por semana: «Mirá tu memoria y proponé qué pasar a lecciones.md o a AGENTS.md».
- **Subagentes:** especialistas con contexto limpio (los de `.claude/agents/`). Sirven para revisar lo que otro escribió: el revisor no ve la conversación donde se armó.
- **`/schedule`, `/loop`, `/remote-control`, `/mobile`:** los cuatro comandos que más vas a usar fuera del chat normal.
- **Actualizaciones:** la app se actualiza sola. Si un comando cambió de nombre, «¿cómo se llama ahora el comando para X?».

## 5 · Lo que no hace falta

- Una clave de API (`apis/`): solo si un programa tuyo necesita a la IA sin que estés en el chat (el bot de WhatsApp del nivel 3, por ejemplo). Para todo lo demás alcanza con el plan.
- Un servidor: el aviso de la mañana corre en tu computadora o en el programador del sistema; el WhatsApp del nivel 2 corre en Make/Zapier/n8n.
- Instalar Dropbox, Notion o un CRM nuevo: las plantillas de `plantillas/` y `clientes-privado/` alcanzan para empezar. Cuando te queden chicas, `mejorar-una-tarea`.
