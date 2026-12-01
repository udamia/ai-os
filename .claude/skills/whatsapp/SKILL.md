---
name: whatsapp
description: Deja WhatsApp contestando con los precios, horarios y la forma de hablar de la ficha del negocio. Usala cuando digan «armá mis respuestas de WhatsApp», «el WhatsApp que contesta solo», «mensaje de bienvenida», «respuestas rápidas», «quiero un bot de WhatsApp», «preparame la ficha para el flujo», «armá el prompt del bot». Nivel 1 escribe whatsapp/mis-respuestas.md; nivel 2 la ficha del flujo para Make, Zapier o n8n; nivel 3 el prompt del bot con Claude. No conecta cuentas ni maneja tokens.
---

# WhatsApp que contesta

Leé primero `whatsapp/LEEME.md` (los tres niveles) y `contexto/ficha-del-negocio.md`. Si la ficha tiene [corchetes] en precios, horarios o preguntas frecuentes, frená y pedí esos datos antes: un bot con huecos inventa.

## Nivel 1 · «Armá mis respuestas de WhatsApp»

1. Leé `contexto/voz.md` (trato, tono, saludo, palabras que no se usan) y el mensaje real pegado ahí.
2. Completá `whatsapp/mis-respuestas.md` entero: perfil, bienvenida, ausencia y la tabla de respuestas rápidas. Reglas:
   - Cada respuesta, de 2 a 5 renglones. Se lee en un celular. Un emoji como mucho, y solo si la voz lo usa.
   - **Precios:** solo los de la ficha. Los «orientativos» van como «desde». Si no hay precios, `/precios` dice cómo se cotiza y en cuánto tiempo.
   - **Atajos:** una palabra, sin tildes ni espacios. Las preguntas frecuentes de la ficha reemplazan `/faq1`… con un atajo que las nombre (`/estacionamiento`, `/obra-social`).
   - Lo que la ficha deriva a una persona no tiene respuesta automática más que `/reclamo` o `/nose`.
   - Nada de «estimado cliente», nada de promesas, nada de diagnósticos.
3. Mostrá la bienvenida, la ausencia y 3 respuestas, y preguntá: «¿Suena a vos? Decime qué cambiarías.» Ajustá y guardá.
4. Decile cómo se pegan (`whatsapp/LEEME.md`, nivel 1, pasos 1 a 7) en 5 líneas, y que el video 1 lo muestra.
5. Anotá en `decisiones/registro.md`: «[fecha] · Respuestas de WhatsApp v1 armadas desde la ficha».

## Nivel 2 · «Preparame la ficha para el flujo»

Escribí `whatsapp/flujos/ficha-del-flujo.md` con:

1. **La tabla de ramas:** para cada respuesta rápida, las palabras clave en minúsculas y sin tildes (al menos 5 por rama, con las variantes que usa la gente: «cuanto sale», «q precio», «cuánto cobran»).
2. **El texto exacto** de cada respuesta (copiado de `mis-respuestas.md`).
3. **La lista roja:** palabras que no se responden solas (reclamo, queja, devolución, estafa, urgente, dolor, denuncia…) y qué hace el flujo (aviso urgente).
4. **Los datos de la planilla:** nombre de las columnas de `plantillas/seguimiento-clientes.csv`, para que el flujo escriba igual que el aviso de la mañana.
5. **Qué aviso recibe el dueño** y por dónde (Telegram, correo o planilla), según lo que ya use (`contexto/sobre-mi.md`).

Después, si lo piden, guialo por `whatsapp/flujos/flujo-faq.md` bloque por bloque. **Tokens, IDs y claves se pegan en Make, Zapier o n8n; si te pega uno en el chat, decile que lo borre de ahí y lo cambie en Meta** (un token en un chat se considera filtrado).

## Nivel 3 · «Armá el prompt del bot»

1. Completá `whatsapp/flujos/prompt-del-bot.md` con la ficha. El bloque «LO ÚNICO QUE SABÉS» lleva solo lo que está en la ficha, textual.
2. Probalo vos mismo: tomá 15 mensajes de clientes (inventados pero realistas, sin nombres), respondé como lo haría el prompt y mostrá la tabla mensaje → respuesta o DERIVAR. Los que no están en la ficha y las trampas tienen que dar DERIVAR.
3. Explicale la semana en sombra y el tope de gasto de la clave (`apis/LEEME.md`). La clave no la pide este asistente ni se guarda acá.

## Mantenimiento

- «Cambié los precios» → actualizar la ficha primero, después regenerar `mis-respuestas.md` y, si existen, `ficha-del-flujo.md` y `prompt-del-bot.md`. Avisar qué respuestas cambiaron.
- Una vez por mes: «¿qué preguntas nuevas aparecieron?» → se suman a la ficha y a las respuestas.

## Lo que esta Skill no hace

- No lee WhatsApp ni manda mensajes: no hay conector. Lo que entra lo ves vos (o el flujo del nivel 2 te lo avisa).
- No crea cuentas en Meta ni en Make. Guía, no opera.
- No inventa precios ni políticas.
