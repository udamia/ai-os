---
name: memoria-y-skills
description: La que enseña a escribir lo demás. Qué va a la memoria y qué no (y qué va a AGENTS.md, a contexto/, a una Skill, a un estado.md o a decisiones/), cómo se escribe y se actualiza una lección, cómo se poda (duplicadas, vencidas, contradicciones), el estado.md para retomar un trabajo largo, y cómo se escribe una Skill nueva (encabezado, disparadores, pasos, paradas, versión). Usala cuando digan «guardá esto», «acordate de», «esto es una regla», «depurá la memoria», «hacé la Skill de X», «pasalo a Skill», «cómo retomo X», y antes de crear o editar cualquier SKILL.md.
---

# Memoria y Skills

Que lo aprendido no se pierda, esté en un solo lugar, y cualquier sesión lo encuentre y lo aplique igual.

## 1 · Dónde va cada cosa (antes de escribir, elegí el lugar)

| Qué es | Dónde va |
|---|---|
| Una corrección o preferencia del dueño que vale para muchas tareas | `memoria/lecciones.md` (Skill `aprender`) |
| Un hecho del negocio (precio, horario, política, herramienta) | `contexto/ficha-del-negocio.md` o la página de `contexto/` que toque |
| Quién es el dueño, cómo trabaja, cómo quiere las respuestas | `contexto/sobre-mi.md`, `contexto/voz.md` |
| Una instrucción que toda sesión tiene que tener cargada siempre | `AGENTS.md` (y `CLAUDE.md` la importa). Con el OK del dueño |
| El detalle largo de algo (una lista de precios, un procedimiento, un manual) | `referencias/` |
| El saber hacer de una tarea con principio y fin | **Una Skill** (sección 4) |
| El avance de un trabajo largo | `trabajos/<trabajo>/estado.md` (sección 3) |
| Una decisión que importa | `decisiones/registro.md`, al final, nunca se borra |
| Lo abierto para hacer | `clientes-privado/tareas.md` |

**Nunca a la memoria ni a `contexto/`:** datos de clientes (van a `clientes-privado/`, que no se sube), claves o tokens (van al `.env`), lo que se deduce leyendo los archivos, los números del día.

**Cuándo se guarda:** cuando el dueño corrige algo, confirma una regla o dice «acordate», y cuando aparece un hecho estable que la próxima sesión necesita y no puede deducir. No por cada detalle.

## 2 · Los tres mecanismos (para que el cerebro no se degrade)

| Mecanismo | Qué es | Cómo se hace acá |
|---|---|---|
| **Ordenar** | Al cerrar cada sesión, lo nuevo va a su archivo con fecha y fuente | Skill `ordenar` |
| **Aprender** | Cada error se vuelve una lección con su aviso: «cuando estés por hacer esto, leé esto» | Skill `aprender`; si es de un proceso, también adentro de su Skill |
| **Podar** | Una pasada periódica que retira lo viejo, une lo repetido y marca lo que se contradice | Esta Skill, sección 5, una vez por mes |

## 3 · El estado.md para retomar un trabajo largo

El asistente que se reinicia no ve el chat. Todo trabajo de más de una sesión lleva `trabajos/<trabajo>/estado.md` con tres bloques:

1. **Tabla de fases** con semáforo y fecha (🟢 hecho · 🟡 espera al dueño · 🔴 trabado · ⚪ sin empezar · ⏸️ parado a propósito).
2. **Decisiones vigentes, máximo 15 líneas:** nombre, alcance, qué está aprobado. Lo nuevo pisa lo viejo. Es lo único que hay que leer para retomar.
3. **Bitácora:** una línea por hecho, con fecha, hora y origen («15/03 10:40 (el dueño, por chat): tapa aprobada, opción B»).

Se escribe al abrir y cerrar cada parada, al elegir algo y al terminar una fase. Lo rechazado va a `descartados/`. «Seguimos con X» = leer el `estado.md` y mandar la tarjeta de qué hay, qué parada está abierta y qué se necesita.

**La diferencia:** la memoria guarda cómo se trabaja; el `estado.md` guarda dónde quedó este trabajo.

## 4 · Cómo se escribe una Skill

### Antes
1. ¿Ya existe una parecida? (`ls .claude/skills/`). Si existe, se mejora esa.
2. Juntá las fuentes: lecciones del tema, Skills vecinas, scripts que ya existen, lo que dicen los `estado.md` de trabajos reales.
3. Marcá la frontera con las vecinas: qué hace esta y qué le deja a cada otra. Si otra ya cubre un paso, se la llama, no se copia.

### La carpeta y el encabezado
`.claude/skills/<nombre-en-minusculas>/SKILL.md`. Scripts propios en `scripts/` dentro de esa carpeta; si lo usan varias, en `herramientas/`.

```
---
name: <igual a la carpeta>
description: <qué hace, en una o dos oraciones>. Usala cuando digan «<frase textual>», «<otra>», <situación sin frase>.
---
```

**La `description` es lo que decide si la Skill se dispara:** lleva las frases como las dice el dueño, entre comillas, y las situaciones. Hasta 1.024 caracteres.

### El cuerpo
1. **Cuándo se usa y cuándo no** (y qué Skill va en ese caso).
2. **Qué sale y cuándo está hecho.**
3. **Pasos** numerados: qué se lee, qué se corre (comando exacto), qué sale. **Las paradas 🛑 con código:** qué se muestra, qué contesta el dueño, quién decide.
4. **Reglas y checklist** que se tildan punto por punto. Las reglas duras de `AGENTS.md` no se aflojan en una Skill.
5. **Mejora:** versiones y correcciones, una línea cada una.

Si se usa por chat desde el celular: formato corto, un dato por renglón, opciones numeradas.

### Al terminar
1. Si hay script: `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`.
2. `python herramientas/sincronizar_skills.py` (la copia para Codex).
3. `python herramientas/revisar_repo.py`.
4. La línea en `AGENTS.md` si el dueño tiene que saber que existe (con su OK).

### Versiones
- **0.1 borrador:** escrita con las fuentes, sin corrección del dueño.
- **0.x probada:** el dueño pidió un simulacro («contame cómo lo harías, sin hacer nada») y corrigió.
- **1.0:** corrió en un pedido real y salió bien.

## 5 · La poda (una vez por mes, 20 minutos)

Revisar `memoria/lecciones.md`, `AGENTS.md`, `contexto/` y las Skills, buscando:

| Hallazgo | Qué se propone |
|---|---|
| Dos lecciones que dicen lo mismo | Fundir en la más completa; la otra, marcada «fundida en L<n>» |
| Una lección vencida (tenía fecha de fin) | «VENCIDA el <fecha>» y a la sección Histórico |
| Dos que se contradicen | Se escribe en las dos («choca con L<n>: rige …»); manda la más nueva del dueño; si no está claro, se pregunta |
| Una lección que ya hace cumplir un script o una Skill | A «Ya son automáticas», con qué la hace cumplir |
| Una Skill que no se usó en 60 días | Candidata a `archivo/` (no se borra) |
| Una ruta citada que no existe | Se corrige o se saca |
| Contexto con más de 60 días sin tocar | Se propone `entrevistame` sobre ese tema |

Cada hallazgo es una propuesta con su número, de a una, con el OK del dueño. Nada en bloque. Archivar no es borrar: se mueve a `archivo/memoria/<fecha>/`.

**Cuenta lo que se mide, no la sensación:** antes y después, cuántas lecciones vivas, cuántas duplicadas, cuántas rutas rotas. Va en `trabajos/revisiones/poda-<fecha>.md`.

## 6 · Simulacros (cómo se entrena una Skill)

1. El dueño pide algo concreto: «simulacro: armá el presupuesto de una reforma de cocina».
2. El asistente cuenta paso a paso cómo lo haría **sin hacer nada:** qué leería, qué preguntaría (solo lo que no puede deducir), qué parada va primero, cuánto tarda.
3. El dueño corrige. Cada corrección va a la Skill (sección «Mejora») y, si vale para otras tareas, a una lección.
4. Pedido real: se usa y se anota qué se corrigió.
5. Programar solo cuando lo piden, con la Skill probada.
