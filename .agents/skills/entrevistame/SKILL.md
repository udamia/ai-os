---
name: entrevistame
description: Una charla guiada para sacar de tu cabeza algo que todavía no está escrito (una idea, un plan, cómo hacés algo que solo sabés vos, una decisión difícil) y dejarlo ordenado en un archivo. Usala cuando digan «entrevistame», «hacéme preguntas sobre X», «ayudame a pensar X», «quiero bajar esta idea a papel», «completemos lo que falta de mi negocio». Lo confirmado pasa a contexto/ o a decisiones/; lo demás queda en el archivo de la charla.
---

# Entrevistame: la charla con anotador

Para lo que tenés en la cabeza y no en un archivo. El asistente hace de entrevistador y de anotador a la vez: pregunta corto, cada tanto te repite lo que entendió, y al final te deja una hoja ordenada con lo claro, lo que falta decidir y lo que hay que averiguar.

## Tres tipos de charla

| Tipo | Para qué | Cómo termina |
|---|---|---|
| **Bajar una idea** | Un servicio nuevo, una promoción, un cambio en cómo trabajás | Una hoja con la idea en limpio y los pasos siguientes |
| **Armar un plan** | Algo con fechas y partes (una mudanza del local, una temporada, un lanzamiento) | Un plan por semanas, con quién hace qué |
| **Completar el contexto** | Lo que el asistente todavía no sabe de tu negocio o de vos | Las páginas de `contexto/` actualizadas |

Si no está claro cuál, la primera pregunta es esa.

## Antes de la primera pregunta

1. Leé `AGENTS.md` y lo de `contexto/` que toque el tema. Lo que ya está escrito no se vuelve a preguntar; si hace falta, se confirma en una línea («tengo anotado que atendés de 9 a 18: ¿sigue así?»).
2. Abrí la hoja de la charla en `trabajos/charlas/AAAA-MM-DD-<tema>.md` (si ya hay una del mismo tema, preguntá si seguimos esa). Arriba: tema, tipo de charla, fecha, y las tres secciones vacías de abajo.
3. Una línea para el dueño: dónde queda la hoja y cómo va a ser la charla («preguntas cortas, cada tres te resumo lo que entendí, parás cuando quieras»).

## Cómo se charla

- **Una pregunta, corta.** Si la respuesta pide ejemplo, se da uno del rubro, dicho como ejemplo.
- **De lo grande a lo chico:** primero para qué y para quién; después cómo; al final cuánto y cuándo.
- **Cada tres respuestas, el eco:** el asistente repite en dos o tres líneas lo que entendió («entonces: X, Y, y Z está por verse») y lo escribe en la hoja. Si el eco está mal, el dueño lo corrige ahí y se corrige la hoja. Así no se acumulan malentendidos.
- **Antes de cambiar de tema y antes de parar, siempre se escribe la hoja.** Si escribir falla, se dice y se arregla antes de seguir.
- **Lo que no sabe, no se inventa:** va a «Para averiguar», con quién lo puede saber (el contador, un proveedor, mirar una planilla).
- **Lo que el asistente sugiere va marcado como sugerencia.** Lo que el dueño dice va con sus palabras cuando la forma importa (un precio, una frase que usa, un nombre).
- **Las decisiones se separan de las ideas:** «lo vamos a hacer así» es una decisión; «podría ser» es una idea.
- Cuando el tema se agota o el dueño dice «paremos», se para. Una última pregunta, solo si no se tocó: «¿Qué te preocupa de esto que no te pregunté?».

## La hoja

```
# <Tema> · charla del <fecha> · tipo: <bajar una idea / armar un plan / completar el contexto>
Estado: en curso | pausada | terminada

## Lo que quedó claro
- <hecho o decisión, con las palabras del dueño si importan>

## Lo que está por decidirse
- <opción A / opción B, qué dato hace falta para decidir>

## Para averiguar
- <qué> → <quién o dónde>

## Sugerencias del asistente (sin confirmar)
- <idea>

## La charla, en orden
- <hora> · <tema de la pregunta> · <lo que dijo, en una línea>
```

Si una respuesta posterior cambia una anterior, la anterior no se borra: se le agrega «(cambió: ver <hora>)».

## Al cerrar o pausar

1. Releer la hoja buscando contradicciones (dos cosas que no pueden ser verdad a la vez). Se marcan en «Lo que está por decidirse»; el asistente no elige por el dueño.
2. **Charla de contexto:** lo de «Lo que quedó claro» se pasa a la página de `contexto/` que corresponda, sin pisar lo que no se habló, con la fecha. Las decisiones, a `decisiones/registro.md`. Lo demás se queda en la hoja.
3. **Idea o plan:** la hoja es el resultado. Si de ahí salió una tarea repetida para delegar, se propone `mejorar-una-tarea`; si salió un producto o servicio nuevo, `lanzar-producto`. No se corren solos.
4. Cierre en 5 líneas: dónde quedó la hoja, qué pasó a `contexto/` o a `decisiones/`, qué quedó por decidir, qué hay que averiguar y por dónde se retoma.

## Lo que no hace

- No manda nada, no cambia reglas de `AGENTS.md` sin el OK, no pide ni guarda claves ni datos de clientes.
- No convierte una sugerencia propia en un hecho del negocio: solo lo que el dueño confirmó llega a `contexto/`.
