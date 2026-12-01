---
name: revisar-mi-cerebro
description: Revisa que el segundo cerebro esté bien armado y al día: contexto completo y vigente, reglas sin contradicciones, Skills y subagentes bien formados y copiados para Codex, rutas que existen, nada de claves ni datos de clientes fuera de lugar, y qué se usa y qué no. Deja un informe fechado en trabajos/revisiones/ con un puntaje por área y las 3 mejoras que más suman. Usala cuando digan «revisá mi cerebro», «auditá la carpeta», «¿está todo bien armado?», una vez por mes y antes de una migración.
---

# Revisar mi cerebro

Una revisión estructural: ¿está bien armado? (Qué negocio mejorar es de `mejorar-una-tarea`.) Solo lee. Deja un informe y propone; cambia algo solo con el OK.

## Paso 1 · Lo mecánico

```
python herramientas/revisar_repo.py
```

(En Mac, `python3`.) Archivos obligatorios, Skills con encabezado y nombre igual a la carpeta, copia para Codex idéntica, subagentes bien formados, `.gitignore` con lo que no se sube, ninguna clave, ningún dato personal fuera de `contexto/` y `clientes-privado/`. Lo que marque va primero en el informe.

## Paso 2 · Las cuatro áreas (puntaje de 0 a 5 cada una)

### A · Contexto (¿me conoce?)
- `contexto/` sin [corchetes] en ficha, sobre-mi, voz y prioridades.
- La ficha tiene precios, horarios, políticas y al menos 5 preguntas frecuentes.
- `prioridades.md` revisado hace menos de 60 días (mirá la fecha del archivo o la última línea).
- `voz.md` con al menos un mensaje real pegado.

### B · Reglas (¿sabe cómo trabajar?)
- `AGENTS.md` y `CLAUDE.md` coherentes (CLAUDE importa a AGENTS; nada que diga lo contrario en los dos).
- Las reglas duras están (nada se envía sin OK; claves en `.env`; clientes en `clientes-privado/`; lo viejo a `archivo/`).
- `memoria/lecciones.md` con lecciones vivas y ninguna contradicción entre dos.
- Ninguna ruta citada en `AGENTS.md` o en una Skill apunta a un archivo que no existe (Grep de `` `ruta/` `` y comprobar).

### C · Capacidades (¿tiene con qué?)
- Skills: cada una con `name` igual a la carpeta y `description` que diga cuándo usarla; sin dos que se disparen con la misma frase (compará descripciones).
- Subagentes con `name`, `description` y herramientas mínimas.
- Scripts de `herramientas/`: cada uno corre con `--help` o sin argumentos sin romperse (`python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"` como mínimo).
- Conectores: los que la persona dijo usar en `sobre-mi.md` están realmente conectados (preguntar si no se puede comprobar).

### D · Uso (¿se usa?)
- `trabajos/` con archivos de los últimos 14 días.
- `decisiones/registro.md` con entradas del último mes.
- Las tareas programadas que figuran en `tareas-programadas/` como activas, ¿corren? (la última salida en `trabajos/`).
- Skills que nunca se usaron en 60 días: candidatas a archivar, no a borrar.

## Paso 3 · El informe

`trabajos/revisiones/AAAA-MM-DD.md`:

```
# Revisión · <fecha>
Mecánico: TODO BIEN / <n> avisos
A Contexto: n/5 · B Reglas: n/5 · C Capacidades: n/5 · D Uso: n/5 · Total: n/20

## Lo que falló, con evidencia
- <área> · <qué> · <dónde> · <cómo se comprobó>

## Las 3 mejoras que más suman (en orden)
1. <qué> → <quién> → <cómo se verifica que quedó>
2. ...
3. ...

## Contra la revisión anterior (si hay)
<qué subió, qué bajó, qué se arregló>
```

Cada falla con evidencia: ruta, línea o comando. Sin evidencia no es falla, es sospecha, y se dice así.

## Paso 4 · Qué se hace con cada cosa

- Lo mecánico (una Skill sin copia para Codex, un nombre distinto de la carpeta): se arregla en el momento con el OK, es inofensivo.
- Una contradicción entre reglas: se muestra y decide el dueño. No se elige sola.
- Una ruta rota: se corrige al nombre bueno o se saca la cita.
- Contexto viejo: se propone `entrevistame` con el tema concreto.
- Una capacidad que falta: se propone `mejorar-una-tarea`.
- No se reclama un puntaje más alto hasta la revisión siguiente: el uso se acumula con el uso.

## Reglas

- Solo lectura. Lo único que escribe es el informe (y los arreglos mecánicos con OK).
- Nunca abre `.env` ni `clientes-privado/` para mostrar contenido: solo confirma que existen y que están fuera de git.
- Una vez por mes alcanza. Antes de mudar el cerebro a otra computadora, obligatoria.
