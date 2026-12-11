# WhatsApp que contesta con tus precios, tus horarios y tu forma de hablar

Para hacerlo con tu asistente al lado, de a un paso, escribí `/configurar-whatsapp`: trae el flujo listo para importar.

Tres niveles. Empezá por el 1: lleva media hora y resuelve el 80 % de los mensajes repetidos. El 2 y el 3 son para cuando el volumen lo pide.

| Nivel | Qué hace | Qué necesita | Cuánto lleva |
|---|---|---|---|
| **1 · Respuestas listas** | WhatsApp Business saluda solo, avisa cuando no estás y vos contestás con atajos (`/precios`, `/turno`) que tu asistente redactó con tu ficha | La app **WhatsApp Business** (gratis) y tu ficha completa | 30 minutos |
| **2 · Automatización real** | Un flujo que recibe cada mensaje y responde solo las preguntas frecuentes, deriva lo demás a vos y anota al cliente en tu planilla | La **API oficial de WhatsApp** (Meta) y una herramienta sin código (Make, Zapier o n8n) | Una tarde, más la aprobación de Meta |
| **3 · El que piensa** | El flujo del nivel 2, pero las respuestas las escribe Claude con tu ficha, dentro de límites que vos fijás | Lo del nivel 2 más una clave de API de Claude (`apis/`) | Otra tarde |

**Tu regla fija, en los tres niveles:** el bot contesta solo lo que está en `contexto/ficha-del-negocio.md`. Precios, reclamos, urgencias y cualquier cosa que no esté, van a una persona. Nunca inventa, nunca promete, nunca pide datos de tarjeta.

---

## Nivel 1 · Respuestas listas (hoy mismo)

### Qué te prepara el asistente

Pedile: **«Armá mis respuestas de WhatsApp»** (Skill `whatsapp`). Deja `whatsapp/mis-respuestas.md` con, en tu tono y con tus datos:

- el **mensaje de bienvenida** (lo manda solo la primera vez que alguien escribe),
- el **mensaje de ausencia** (fuera de tu horario),
- entre **10 y 20 respuestas rápidas** con su atajo: `/precios`, `/horarios`, `/ubicacion`, `/turno`, `/pago`, `/presupuesto`, `/gracias`, `/seguimiento`, y las de tus preguntas frecuentes,
- la **respuesta para lo que no sabe** («Te lo confirmo en un rato»), y
- el **texto del perfil** (descripción, horarios, dirección, web).

### Cómo se pegan en WhatsApp Business

Los menús cambian un poco entre Android y iPhone; si un nombre no coincide, buscá el parecido.

1. **Instalá WhatsApp Business** (es otra app, se puede usar con tu número actual o con uno nuevo). Al abrirla, completá el perfil con el texto de `mis-respuestas.md`.
2. Tocá los **tres puntos** (Android) o **Ajustes** (iPhone) > **Herramientas para la empresa**.
3. **Mensaje de bienvenida:** activá «Enviar mensaje de bienvenida», pegá el texto, elegí «Todos» o «Contactos nuevos».
4. **Mensaje de ausencia:** activá «Enviar mensaje de ausencia», pegá el texto y elegí **Horario personalizado** con tus horarios de la ficha.
5. **Respuestas rápidas:** tocá **+**, pegá el texto, poné el atajo (sin la barra: `precios`) y guardá. Repetí para cada una. En el chat, escribís `/` y aparecen.
6. **Etiquetas** (opcional, muy útil): creá «Nuevo», «Presupuesto enviado», «Cobrar», «Cliente». Son el espejo de `clientes-privado/seguimiento.csv`.
7. **Catálogo** (si vendés productos o servicios con precio fijo): **Herramientas para la empresa > Catálogo**. Cargá solo lo que la ficha dice «fijo».

📹 **Video 1 · «Tus respuestas de WhatsApp en 10 minutos»** (60 s): se graba la pantalla del celular pegando bienvenida, ausencia y tres respuestas rápidas. *[placeholder]*

### Qué hacés con lo que entra

Cada mañana (Skill `manana`) revisás WhatsApp: lo que contestaste con un atajo ya está; lo que pide presupuesto se carga en `seguimiento.csv` («cargá a [nombre], pidió presupuesto por X»); lo que es reclamo se responde a mano, con calma, el mismo día (`plantillas/resenas.md` tiene el tono).

---

## Nivel 2 · Automatización real, sin programar

### Antes de arrancar: qué es la API oficial y qué cuesta

- La app WhatsApp Business **no se conecta con nada de afuera.** Para que un flujo lea y responda mensajes hace falta la **WhatsApp Business Platform** (la API de Meta, también llamada Cloud API). Se activa gratis en **developers.facebook.com** con tu cuenta de Meta y un número de teléfono que **no** esté en uso en WhatsApp (o se migra el actual, y se pierde la app en el celular para ese número).
- **Costos (verificado en la página oficial de precios de Meta el 30/11/2026):** los mensajes que te manda el cliente son gratis. Dentro de las 24 horas desde su último mensaje, tus respuestas son «de servicio»: cada número tiene **1.000 mensajes de servicio gratis por mes**; desde el **1 de octubre de 2026**, los que pasen ese tope se cobran. Los mensajes que iniciás vos (recordatorios, promociones) se cobran siempre, por mensaje, según el país; necesitan una **plantilla aprobada** por Meta y una tarjeta cargada. Para un negocio chico que solo responde, casi siempre entra en lo gratis. Mirá la tarifa de tu país en la sección «Rate cards» de esa página antes de decidir.
- **No uses** conexiones «no oficiales» por código QR que prometen evitar la API: Meta bloquea números por eso.

### Las tres herramientas sin código

| Herramienta | A favor | En contra | Para quién |
|---|---|---|---|
| **Make** | Tiene el módulo de WhatsApp Business Cloud listo; visual; plan gratis para probar | Se paga por operación cuando crece | La mayoría: empieza acá |
| **Zapier** | El más rápido de armar; miles de apps | El más caro al crecer; WhatsApp va por «Webhooks» en planes pagos | Si ya lo usás |
| **n8n** | El más barato con volumen; se puede alojar en tu propio servidor | Pide algo más de maña; el nodo de WhatsApp es oficial | Si tenés quien lo instale o ya pagás la nube de n8n |

Otra opción, más simple todavía: una **plataforma de bandeja compartida** (hay varias; buscá «bandeja WhatsApp para pymes» en tu país). Te dan el número conectado, respuestas automáticas y etiquetas por una cuota mensual, sin tocar Make. Perdés flexibilidad y pagás todos los meses, pero no armás nada.

### El flujo que armás (el mismo en las tres)

Está paso a paso en `flujos/flujo-faq.md`. En resumen:

1. **Disparador:** llega un mensaje al número (webhook de WhatsApp Cloud API).
2. **Filtro:** si es un cliente conocido con conversación abierta, pasa; si escribe por primera vez, manda la bienvenida.
3. **Clasificar:** ¿la pregunta coincide con una de las frecuentes? (por palabras clave: «precio», «horario», «dónde», «turno», «pago»). Si coincide, responde con el texto de `mis-respuestas.md`.
4. **Si no coincide:** responde «Te lo confirmo en un rato» y **te avisa** a vos (Telegram, correo o una fila en tu planilla) con el mensaje del cliente.
5. **Anotar:** cada conversación nueva suma una fila a tu planilla de seguimiento (Google Sheets o el CSV).
6. **Nunca:** cobrar, prometer plazos, dar precios que no están en la ficha, responder reclamos.

📹 **Video 2 · «El flujo en Make, de punta a punta»** (60 s, acelerado): crear el escenario, el webhook de WhatsApp, el filtro por palabras, la respuesta y el aviso. *[placeholder]*

### Qué le pedís al asistente

- «Preparame la ficha para el flujo de WhatsApp» → `flujos/ficha-del-flujo.md` con las palabras clave de cada pregunta frecuente, el texto de cada respuesta y la regla de derivación, sacado de tu ficha.
- «Guiame para activar la API de WhatsApp» → te lleva paso a paso por developers.facebook.com **sin que le pegues ningún token en el chat**: los tokens van en Make/n8n, nunca en esta carpeta.

---

## Nivel 3 · El que piensa (respuestas escritas por Claude)

Lo mismo del nivel 2, pero en el paso 3, en lugar de palabras clave, el mensaje del cliente va a Claude por API con el **prompt del bot** (`flujos/prompt-del-bot.md`), que tiene tu ficha adentro y las reglas duras. Claude devuelve la respuesta o la palabra `DERIVAR`, y el flujo actúa.

- Clave de API: creala con tope de gasto y guardala **en Make/n8n**, no en esta carpeta (`apis/LEEME.md` explica cómo crearla y ponerle tope).
- Costo: una respuesta corta cuesta centavos. Con 300 mensajes por mes, poco más que un café.
- **Primero en sombra:** una semana en la que Claude escribe la respuesta pero el flujo **te la manda a vos** en lugar de al cliente. Leés 20 o 30, corregís el prompt, y recién ahí lo dejás contestar.
- Lo que nunca hace el bot, aunque el cliente insista: dar precios fuera de la ficha, confirmar turnos (eso lo hacés vos o tu agenda), hablar de salud, plata o temas legales más allá de «eso lo vemos en la consulta».

📹 **Video 3 · «Una semana en sombra y después solo»** (45 s): cómo se lee lo que el bot hubiera contestado y cómo se corrige el prompt. *[placeholder]*

---

## Preguntas que siempre aparecen

- **¿Pierdo mi WhatsApp personal?** No. WhatsApp Business puede ir en el mismo celular con otro número, o con tu número actual (y tu personal pasa a otro). Para la API (nivel 2) conviene un número solo para el negocio.
- **¿Y si el cliente escribe algo raro?** El bot dice «Te lo confirmo en un rato» y te avisa. Mejor una respuesta corta y verdadera que una inventada.
- **¿Puedo mandar promociones?** Sí, con plantillas aprobadas por Meta y pagando por mensaje, solo a quien aceptó recibirlas. Hacelo con cuidado: los bloqueos bajan la calidad del número.
- **¿Qué pasa con los datos de los clientes?** Quedan en WhatsApp y en tu planilla. No los copies a esta carpeta fuera de `clientes-privado/`.
