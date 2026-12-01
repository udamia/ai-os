---
name: aprender
description: Las lecciones de la sesión. Repasa la conversación buscando errores, cosas que salieron recién después de varios intentos y correcciones del dueño; las redacta como lección con su señal («estás por hacer X → pará»), las numera y las guarda en memoria/lecciones.md sumando, reforzando la que ya existe o reemplazándola. Usala cuando digan «aprender», «¿qué aprendimos?», «sacá las lecciones», «que no vuelva a pasar», «anotá el error», después de algo que salió mal y antes de «ordenar». Es la versión completa de lecciones-del-dia.
---

# Aprender: que cada error se pague una sola vez

Cada error se vuelve una lección con su aviso: «cuando estés por hacer esto, leé esto primero». Es uno de los tres mecanismos que mantienen vivo el cerebro (ordenar, aprender, podar: `memoria-y-skills`).

## AP1 · Buscar candidatas

Repasá la conversación y anotá:

- Un error del asistente: un dato mal, una regla que no se aplicó, un comando que falló por algo evitable.
- Una corrección del dueño («no, así no», «te dije que…»).
- Algo que salió recién después de varios intentos.
- Un error del lado del dueño que el asistente podría haber prevenido avisando o frenando.

**Solo pasa si un asistente futuro haría algo distinto por leerla.** Lo que ya dice una regla escrita y simplemente no se leyó no es lección nueva: es una recurrencia de la que existe (AP3).

## AP2 · Redactar y mostrar

Cada candidata con número y cuatro renglones:

```
L<n> · <tema en pocas palabras>
Qué pasó: <hecho, con fecha>
Por qué: <la causa, no el síntoma>
Cómo se evita: <la regla>
Señal: <estás por hacer X → pará y Y>
Va a: <lección nueva | refuerza L<m> | reemplaza L<m> | regla de AGENTS.md | una Skill>
```

**Qué se guarda solo y qué se pregunta:**
- Las que hacen al sistema más ágil (menos pasos para el dueño, menos repreguntas, menos trabas) **se guardan sin preguntar** y se muestran al cerrar: «si alguna no va, decime cuál y la saco».
- Las que suman un paso para el dueño o tocan una regla dura de `AGENTS.md`, **se muestran antes** y se escriben solo si las confirma: «¿Cuáles guardo? Ninguna también está bien.» Lo que no se confirma no se escribe.

## AP3 · Buscar antes de escribir

Grep en `memoria/lecciones.md` por el tema.

- **No hay una parecida → SUMAR:** la lección con el formato de abajo.
- **Hay una que dice lo mismo → REFORZAR:** se suma el caso con su fecha y sube el contador de veces.
- **Hay una que dice lo contrario → REEMPLAZAR:** la vieja queda marcada «REEMPLAZADA por L<n> el <fecha>». Nada se borra.
- Si es la regla de un proceso, además va adentro de la Skill de ese proceso, en el paso donde se usa.

Formato en `memoria/lecciones.md`:

```
### L<n> · <tema> · <fecha> · veces: 1
Señal: Si estás por <X>, pará y <Y>.
Por qué: <qué pasó y cuándo>.
Cómo: <lo concreto>.
```

## AP4 · La escalera

| Veces que hubo que decirla | Qué se hace |
|---|---|
| 1 | Lección en `memoria/lecciones.md` |
| 2 | `veces: 2` y se **propone una línea para `AGENTS.md`** (la edita con el OK del dueño) |
| 3 | `veces: 3` y se **propone una guardia**: un chequeo en un script, un paso obligatorio en la Skill, o un recordatorio automático. La regla que hay que repetir tres veces no se arregla redactándola mejor |

## AP5 · Techo

`memoria/lecciones.md` no pasa de unas 60 lecciones vivas. Cuando se acerca, antes de sumar: las que ya hace cumplir un script pasan a la sección «Ya son automáticas»; dos con la misma causa se funden; las que no se repitieron en 90 días pasan a «Histórico». Lo mueve la poda (`memoria-y-skills`), con el OK del dueño.

## AP6 · Cerrar

```
🧠 Lecciones <fecha>
Guardadas: L<n> nueva · L<m> refuerza L<k> (2.ª vez)
Sin guardar: L<j>
Para decidir: <línea propuesta para AGENTS.md o guardia, si hubo>
```

El respaldo (commit) no lo hace esta Skill: lo hace `ordenar`. Si van juntas, primero `aprender` y después `ordenar`.

## Reglas

- No se culpa a nadie: la lección es para que el sistema no lo repita.
- Sin datos de clientes ni claves en una lección.
- Fechas absolutas (15/03/2026), nunca «ayer».
- Una lección es una señal, no un párrafo: si no entra en 4 renglones, pide una guardia, no más texto.
