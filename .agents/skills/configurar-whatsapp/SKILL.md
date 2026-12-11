---
name: configurar-whatsapp
description: Deja el WhatsApp del negocio contestando con los precios, horarios y palabras de la ficha. Primero las respuestas listas, después el agente de WhatsApp dentro de la app, y el camino completo con la API oficial de Meta y n8n, con su flujo listo para importar. Se usa solamente cuando escriben el comando /configurar-whatsapp (en Codex, $configurar-whatsapp). Mencionar WhatsApp en una charla no la activa; para redactar o cambiar respuestas está la Skill whatsapp.
disable-model-invocation: true
---

# Tu WhatsApp contesta

Vas al lado de la persona: un paso por mensaje, en palabras simples, y esperás que te diga «listo» antes del siguiente. Los nombres de los botones pueden variar un poco: decile cómo se llama y dónde está.

**De dónde sale todo:** `contexto/ficha-del-negocio.md`. Si faltan precios, horarios o preguntas frecuentes, pedilos primero, de a uno, y guardalos en la ficha.

**Qué contesta:** lo que está en la ficha. Reclamos, urgencias y todo lo demás le llega a la persona.

## Paso 1 · Las respuestas listas

Si `whatsapp/mis-respuestas.md` todavía tiene [corchetes], seguí la Skill `whatsapp`, nivel 1, hasta que queden pegadas en la app **WhatsApp Business**: bienvenida, mensaje de ausencia y respuestas rápidas. Con esto la persona ya contesta en segundos.

Después contale, en una línea cada una, las dos formas de que conteste solo, y seguí con la que diga:

- **El agente de WhatsApp:** vive adentro de la app, con su mismo número. Un rato.
- **El camino completo:** un número del negocio conectado a la API oficial, con un flujo que contesta, le avisa por Telegram y anota a cada cliente. Una tarde.

## Paso 2 · El agente de WhatsApp

Es el agente oficial de Meta («Meta Business Agent»). Atiende dentro de la app y la persona entra a la charla cuando quiere.

1. En el celular: **WhatsApp Business > Herramientas > Meta Business Agent** (puede figurar como agente de IA o IA para empresas). Meta lo habilita cuenta por cuenta: si el botón todavía no está, que actualice la app y mire de nuevo; si sigue sin aparecer, va por el camino completo.
2. Que lo toque, inicie sesión y vincule su cuenta si se lo pide. En esa pantalla Meta muestra qué incluye su plan: lo leen juntos antes de **Confirmar**. Planes y valores vigentes: https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/
3. Mientras tanto, escribí `whatsapp/para-el-agente-de-meta.md` con cuatro bloques para copiar y pegar: **Conocimiento** (servicios, precios marcados «fijo», horarios, zona, formas de pago y las preguntas frecuentes), **Personalidad** (trato y tono de `contexto/voz.md`), **Instrucciones** («si no está en esta información, decí que lo confirma [nombre]»; «los turnos los confirma [nombre]»; «máximo 4 renglones») y **Cuándo pasarme la charla** (reclamos, devoluciones, urgencias, pedidos de hablar con una persona).
4. Que pegue cada bloque en su lugar y haga cinco preguntas en la prueba de la app: un precio, un horario, algo que no está en la ficha, un reclamo y «quiero hablar con una persona». Ajustá los textos hasta que las cinco salgan bien.
5. Que lo active para clientes nuevos y apague el mensaje de ausencia, así a toda hora contesta el agente. Los primeros días, que lea las charlas: lo que quiera cambiar, lo corregís en el texto.

Información oficial: https://faq.whatsapp.com/291930066973116

## Paso 3 · El camino completo

El WhatsApp del negocio se conecta con la API oficial de Meta. Contesta de día y de noche, también con la computadora apagada, porque el flujo vive en **n8n**, una herramienta en internet. Lo demás lo contesta la persona desde Telegram: desliza el mensaje, escribe, y a su cliente le llega por WhatsApp.

**Qué va a usar:**
- Un número para el negocio que no esté en una app de WhatsApp: un chip aparte es lo más cómodo. Su número actual sigue igual en su celular.
- Su aplicación de Meta. Si no la tiene, primero `/configurar-meta`.
- Una cuenta en n8n: tiene prueba gratis y después un plan mensual. Valor vigente: https://n8n.io/pricing/
- Una tarjeta cargada en Meta. Cada número tiene respuestas gratis todos los meses; las que siguen se cobran según el país. Valores vigentes: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### 3a · Su bot de avisos
Uno propio para esto, distinto del de `/configurar-telegram`. En Telegram, **@BotFather** > `/newbot` > nombre «WhatsApp de [negocio]» > usuario terminado en `bot`. Que abra el chat del bot y toque **Iniciar**. La llave que le da BotFather se pega en n8n (paso 3d).

Los avisos van a su número de chat. Si hizo `/configurar-telegram`, ya está guardado. Si no, que le escriba a **@userinfobot** y te pase el número que le contesta (es un número de usuario, no una clave): va en la ficha del flujo como `telegram_chat`.

### 3b · La ficha del flujo
Escribí `whatsapp/flujos/mi-ficha.json` con la misma forma que `whatsapp/flujos/ficha-de-ejemplo.json`:
- Un tema por cada cosa que preguntan (precios, horarios, zona, turnos, pagos y cada pregunta frecuente), con el texto de `mis-respuestas.md`.
- En `palabras`, cómo lo escribe la gente: varias por tema, con frases cortas («cuanto sale», «que dias») antes que palabras sueltas que sirven para todo.
- Solo precios marcados «fijo»; los demás, con «desde».
- `modo`: `"mirando"`.

Corré `python whatsapp/armar_flujo.py --revisar` y completá lo que pida. Mostrale tres respuestas: «¿Suena a vos?».

### 3c · Armar
`python whatsapp/armar_flujo.py` deja `whatsapp/flujos/mi-flujo-n8n.json`.

### 3d · n8n
1. Que cree su cuenta en **n8n.io** y entre a su espacio.
2. **Create workflow** > menú **⋯** de arriba a la derecha > **Import from File** > `mi-flujo-n8n.json` (está en su carpeta, en `whatsapp/flujos`).
3. Ejecutar **Probar con ejemplos** y mirar juntos, en el bloque **Lo que sale**, qué contesta a cada mensaje. Para cambiar algo: corregís `mi-ficha.json`, repetís el paso 3c y pegás `mi-ficha-para-pegar.txt` adentro del bloque **Mi ficha**.
4. Las llaves se pegan en n8n, en cada bloque, en **Credential > Create new credential**:
   - **Llega un WhatsApp** (WhatsApp OAuth): *Client ID* = App ID y *Client Secret* = App Secret. Están en su aplicación de Meta, **App settings > Basic**.
   - **Contestar por WhatsApp** y **Mandar mi respuesta** (WhatsApp API): *Access Token* = la llave permanente, y *Business Account ID*. Las dos salen de `/configurar-meta`.
   - **Los bloques de Telegram**: *Access Token* = la llave del bot del paso 3a.
5. Tocar **Publish** (o **Activate**).

Las llaves van derecho de Meta o de BotFather a n8n. Si alguna aparece en el chat, acompañala a generar otra: así la que vale la tiene solamente ella.

### 3e · La primera charla
1. Que escriba desde otro celular al número del negocio: «Hola, ¿cuánto sale…?». En **modo mirando** al cliente no le sale nada: a ella le llega a Telegram el mensaje y lo que el asistente habría contestado.
2. Que deslice ese aviso y escriba una respuesta: tiene que llegar al otro celular.
3. Si el mensaje no llega a n8n, corré `python whatsapp/revisar_conexion.py --abrir`: en una ventana aparte revisa la conexión con Meta y la completa. Mirá también que la aplicación esté publicada (`/configurar-meta`, paso 4).

### 3f · Que conteste solo
Después de unos días de leer los avisos, cuando te diga que le gustan las respuestas: cambiá `modo` a `"solo"`, repetí el paso 3c y pegá `mi-ficha-para-pegar.txt` en el bloque **Mi ficha** > guardar y **Publish**.

Cuando ella le contesta a alguien desde Telegram, el asistente le deja esa charla por unas horas. Con «seguí vos» como respuesta al aviso, vuelve a atender él.

WhatsApp permite contestar durante las 24 horas que siguen al último mensaje de cada cliente. Para escribirle después, la persona lo hace desde su teléfono: el aviso trae el enlace.

### 3g · Sus clientes, en su carpeta
En n8n, **Data tables > Clientes de WhatsApp > ⋯ > Download CSV**, y después `python whatsapp/traer_clientes.py <archivo>`: suma a cada persona en `clientes-privado/seguimiento.csv`, y a la mañana siguiente `/manana` ya dice a quién escribirle.

### Que además lo piense Claude
Para las preguntas que la ficha contesta pero llegan con otras palabras. En `mi-ficha.json`, `"usar_claude": true`; repetí el paso 3c, importá el flujo y cargá en el bloque **Preguntarle a Claude** una clave de API con tope de gasto (`apis/LEEME.md`). Lo que Claude escribe se revisa antes de salir: si nombra un número que no está en la ficha, el mensaje le llega a la persona.

## Cuando cambian los precios
Primero la ficha del negocio, después `mis-respuestas.md`, `para-el-agente-de-meta.md` y `mi-ficha.json` (los que use), y pegar lo que corresponda. Decile qué respuestas cambiaron.

## Siempre
- El número se conecta por los caminos oficiales de Meta, los de esta guía: así queda siempre a salvo.
- Anotá en `decisiones/registro.md`: «[fecha] · WhatsApp: [camino] en marcha».
