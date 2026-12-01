---
name: mejorar-una-tarea
description: Elige la tarea de la semana que conviene sacarse de encima y la convierte en algo que el asistente hace (una plantilla, una Skill, un recordatorio automático), una sola por vez, con una semana de prueba a mano antes de dejarla sola. Usala cuando digan «¿qué automatizo ahora?», «esto lo hago a mano todas las semanas», «mejorá esta tarea», «qué le enseño al asistente esta semana», los viernes, o cuando aprender marcó una lección por tercera vez.
---

# Mejorar una tarea: la tarea de la semana

Una por semana, terminada. No un plan de diez cosas: una tarea que el viernes ya no hacés vos. Con un mes de esto el asistente se vuelve útil de verdad, y vos empezás a ver solo cuáles son las siguientes.

## Cuándo

- El viernes a la tarde, 20 minutos: se elige la tarea de la semana que viene.
- Cuando una tarea te «pica» en el medio de la semana.
- Cuando `aprender` marcó la misma lección por tercera vez: ya no es una lección, es algo que hay que armar.

## Lo que lee antes de preguntar

`contexto/prioridades.md`, `contexto/sobre-mi.md` (lo que más cuesta), `decisiones/registro.md` (qué ya se armó o se descartó), `memoria/lecciones.md`, las Skills que existen y `trabajos/` de los últimos 14 días (ahí se ve qué se pidió a mano varias veces).

## 1 · Encontrar la candidata: tres cajones

En vez de hablar de «qué automatizar», se revisa la semana con tres preguntas, en este orden:

1. **El cajón de lo repetido:** «¿Qué le escribiste o le explicaste a más de una persona esta semana con casi las mismas palabras?» (mensajes, presupuestos, indicaciones, el mismo «te paso los datos»).
2. **El cajón de lo postergado:** «¿Qué quedó sin hacer o se hizo tarde porque no llegaste?» (cobrar, responder, pedir una reseña, cargar la planilla).
3. **El cajón de los sustos:** «¿Qué se te pasó o salió mal esta semana?» (un turno sin confirmar, un vencimiento, un precio viejo).

Lo que aparece en dos cajones es la candidata. Si aparece en los tres, no se discute más.

Salida: hasta 3 candidatas en una línea cada una, con el cajón en el que cayeron. «¿Cuál esta semana?»

## 2 · La hoja de instrucciones

Antes de armar nada, el dueño le explica la tarea al asistente **como se la explicaría a alguien que entra a trabajar mañana**, en una hoja corta que el asistente va escribiendo con sus respuestas:

- **Arranca cuando:** qué lo dispara (llega un mensaje, es lunes, se vence algo, termina un trabajo).
- **Necesita:** de dónde salen los datos (la ficha, una planilla, un correo, lo que el cliente manda).
- **Hace:** los pasos, como los hacés vos, incluidos los que te parecen obvios.
- **Entrega:** qué sale y adónde va (un borrador, una fila en la planilla, un aviso).
- **Lo que solo decidís vos:** el punto donde no querés que decida nadie más (aprobar, firmar, dar un precio fuera de lista).
- **Cómo sabés que salió bien:** el detalle que mirás para darte cuenta.

Si el dueño no puede llenar «Hace» en menos de 8 pasos claros, la tarea todavía no está lista para delegarse: se anota como «para mirar con más calma» y se elige otra candidata. No es un fracaso, es información.

## 3 · ¿Qué se hace con la tarea?

Con la hoja llena, una de tres, y en este orden:

| Veredicto | Cuándo | Qué pasa |
|---|---|---|
| **Se tira** | Nadie nota si deja de hacerse, o se hace «porque siempre se hizo» | Se deja de hacer. Se anota en `decisiones/registro.md`. Es el mejor resultado posible |
| **Se acorta** | Hace falta, pero la mitad de los pasos son copiar, buscar o pasar en limpio | El asistente se queda con esos pasos; el dueño con la decisión. Es el caso más común |
| **Se queda** | Es puro criterio tuyo o es lo que el cliente valora de vos en persona | No se toca. Se anota para no volver a proponerla |

## 4 · Cuánto hace solo: tres marchas

Para lo que «se acorta», el asistente arranca en la marcha más baja y sube solo cuando una semana salió limpia.

| Marcha | Cómo funciona | Pasa a la siguiente cuando |
|---|---|---|
| **Con vos al lado** | Vos lo pedís cada vez y mirás cada resultado | Cinco corridas seguidas sin corregir nada |
| **Te deja el borrador** | Lo hace sin que lo pidas (o con una tarea programada) y te deja el resultado para aprobar | Dos semanas en las que aprobaste casi todo sin tocar |
| **Te avisa solo lo raro** | Lo hace y guarda; te muestra únicamente lo que se sale de lo normal | Nunca para lo que envía, cobra, publica o borra: eso siempre queda con tu OK |

Lo que toca plata, clientes o algo público no pasa de la segunda marcha. Punto.

## 5 · Lo más chico que sirve

Se arma lo mínimo que resuelve la hoja, en este orden, y se para en el primero que alcanza:

1. **Una plantilla** en `plantillas/` que el asistente llena cuando se lo pedís.
2. **Una Skill** con los pasos de la hoja (`memoria-y-skills`, sección 4), para que cualquier sesión lo haga igual.
3. **Un recordatorio o una tarea programada** (`tareas-programadas/`), solo cuando la Skill anduvo una semana a mano.
4. **Un script chico** en `herramientas/` si la parte de copiar y pasar en limpio es siempre igual.

Arriba del archivo que se crea va una línea: «Semana de prueba: desde [fecha]. Se corre a mano y se lee cada resultado hasta el [fecha + 7]». Hasta esa fecha no se programa ni sube de marcha.

## 6 · El viernes siguiente

Antes de elegir la próxima tarea, la de la semana pasada se mide con la última línea de la hoja («cómo sabés que salió bien») y con un dato simple: cuántas veces corrió, cuántas hubo que corregir, cuánto tiempo te devolvió. Tres resultados posibles: sube de marcha, sigue igual una semana más, o se vuelve a la hoja porque algo faltaba.

## Lo que deja cada vez

- Una entrada en `decisiones/registro.md`: la tarea, el veredicto, la marcha y la fecha de la semana de prueba.
- Lo que se armó (plantilla, Skill, tarea o script), con su línea de semana de prueba.
- Un cierre de 6 líneas: qué tarea, qué cajón, qué se armó, cómo se mide, cuándo se revisa.

## Reglas

- Una tarea por semana. La segunda espera al viernes siguiente.
- Se tira antes que se acorta; se acorta antes que se arma algo nuevo.
- Nada que envía, cobra, publica o borra pasa de «te deja el borrador».
- Si la hoja de instrucciones no se puede escribir, la tarea no se delega todavía.
- Solo se tocan `decisiones/registro.md` y lo que se arma.
