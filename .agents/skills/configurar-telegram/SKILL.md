---
name: configurar-telegram
description: Conecta Telegram con este Segundo Cerebro para hablarle desde el celular y recibir avisos. Hace la instalación con la persona, de a un paso. Se usa solamente cuando escriben el comando /configurar-telegram (en Codex, $configurar-telegram). Mencionar Telegram en una charla no la activa.
disable-model-invocation: true
---

# Tu asistente, en Telegram

Al terminar, la persona le escribe a su bot desde donde esté («¿quién me debe plata?», «armale un presupuesto a Marta») y le contesta este mismo cerebro, con sus archivos y sus reglas.

**Cómo funciona, para contárselo:** en la computadora queda abierta una ventana que atiende Telegram. Dejá tu computadora encendida: desde ahí trabaja tu asistente. Es una función de Claude Code llamada «canales», incluida en su plan; Anthropic la ofrece como vista previa y la va mejorando. Guía oficial: https://code.claude.com/docs/en/channels

**Cómo trabajás:** un paso por mensaje. Vos hacés lo de la computadora; ella, lo del celular. Antes de instalar algo, decile qué es en una línea y esperá su OK. Empezá siempre por `python telegram/conectar.py --revisar` (en Mac, `python3`): dice qué está listo y cuál es el paso que sigue. Si ya hay pasos hechos, seguí desde ahí.

## Paso 1 · El bot (en el celular)

1. Abrir Telegram y buscar **@BotFather** (el que tiene el tilde azul).
2. Escribirle `/newbot`. Pide un nombre («Asistente de Marta») y un usuario terminado en `bot` (`asistente_marta_bot`; si está ocupado, otro).
3. BotFather contesta con una **llave**: números, dos puntos y letras. Es de ella sola. Que la deje ahí: la usa en el Paso 3.

## Paso 2 · Los programas (lo hacés vos)

Según lo que falte en `--revisar`:

| | Windows (PowerShell) | Mac |
|---|---|---|
| Claude Code en la terminal | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Bun (une Telegram con Claude) | `irm bun.sh/install.ps1 \| iex` | `curl -fsSL https://bun.com/install \| bash` |

Después, el complemento oficial de Telegram (puede tardar unos minutos):

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install telegram@claude-plugins-official
```

Si una ventana recién abierta dice que no encuentra `claude`, usá la ruta completa: `~/.local/bin/claude`.

## Paso 3 · Guardar la llave

Corré `python telegram/conectar.py --abrir-llave`. Se abre una ventana: ahí pega la llave y toca Enter. No se ve mientras la pega. El programa comprueba que sea buena y la guarda en su computadora.

Si la pega en el chat, acompañala a pedir otra (en BotFather, `/revoke`): así la que vale la tiene solamente ella.

## Paso 4 · Emparejar

1. Corré `python telegram/conectar.py --abrir`. Se abre la ventana de su asistente. La primera vez puede pedirle que inicie sesión con su cuenta de Claude y que confirme que confía en la carpeta: que diga que sí.
2. Desde el celular, que le escriba «hola» a su bot. El bot contesta con un código.
3. En **esa ventana**, que escriba `/telegram:access pair` y el código.
4. Y después: `/telegram:access policy allowlist`. Con esto el bot le contesta solamente a ella.

## Paso 5 · Los avisos y el acceso directo

1. `python telegram/conectar.py --vincular`: los avisos (el de la mañana, los de tareas que terminan) salen por el mismo bot.
2. `python telegram/avisar.py "Hola, soy tu cerebro"`: le tiene que llegar.
3. `python telegram/conectar.py --acceso`: deja en el Escritorio «Mi asistente en Telegram». Doble clic y queda atendiendo.
4. Para que atienda todo el día: que la computadora no entre en suspensión mientras está enchufada (Windows: **Configuración > Sistema > Inicio/apagado**; Mac: **Ajustes del Sistema > Batería** o **Energía**).

## Paso 6 · La primera charla

Que pruebe desde el celular, en este orden: «¿Cómo estamos?» · «¿Qué puedo pedirte desde acá?» · un presupuesto de verdad. Cuando el asistente necesita permiso para algo, en Telegram le llegan los botones para decir sí o no.

Preguntale una sola cosa: «¿Querés que por Telegram te nombre a tus clientes, o preferís que te diga solo cantidades?». Guardá la respuesta en `contexto/telegram.md` (`Nombres de clientes: sí` o `no`). Si dice que sí, sumá con su OK esta línea al final de las reglas de `AGENTS.md`: «Por Telegram, en mi chat privado con el bot, podés nombrar a mis clientes; teléfonos, documentos y datos de salud, no».

Cómo contesta desde el celular: Skill `atender-telegram`.

Cerrá con `python telegram/conectar.py --revisar`: todo en ✅. Anotá en `decisiones/registro.md`: «[fecha] · Telegram conectado».

## Si algo no contesta

- El bot no contesta: la ventana tiene que estar abierta. Doble clic en el acceso directo.
- Dice que otro programa lee el bot (409): quedó otra ventana abierta. Cerrar todas y abrir una.
- Cambió de llave: `--abrir-llave` de nuevo.
- Todo en ✅ y sigue callado: cerrar la ventana, abrirla y mirar la primera línea que escribe.
