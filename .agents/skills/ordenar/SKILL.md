---
name: ordenar
description: El cierre de una sesión. Guarda en su lugar solo lo nuevo de esta conversación (lecciones, decisiones, contexto, el estado de un trabajo largo), buscando antes para actualizar en vez de duplicar, corre el control del repositorio y lo deja respaldado en GitHub con un solo commit. Usala cuando digan «ordenar», «guardá lo de hoy», «cerrá la sesión», «que no se pierda nada», «hacé backup», y al cerrar un trabajo largo. Si no hay nada nuevo, lo dice y no toca nada.
---

# Ordenar: lo nuevo no queda en el chat

Al cerrar, lo que se decidió, se aprendió o se avanzó va a su archivo y queda respaldado. Es el primero de los tres mecanismos del cerebro (ordenar, aprender, podar).

## O1 · Qué hubo de nuevo

Repasá la conversación y listá solo lo que dejó un dato nuevo:

| Qué fue | Adónde va |
|---|---|
| Una corrección, regla o preferencia del dueño | `memoria/lecciones.md` (con la Skill `aprender`) o una línea en `AGENTS.md` si es para siempre (con su OK) |
| Un dato del negocio (precio, horario, política, herramienta nueva) | `contexto/ficha-del-negocio.md` o la página de `contexto/` que toque |
| Una decisión | `decisiones/registro.md`, una línea al final: fecha · qué · por qué |
| Un trabajo largo a medio hacer | su `trabajos/<trabajo>/estado.md` (tabla de fases, decisiones vigentes, bitácora) |
| Algo abierto que sigue después | `clientes-privado/tareas.md` |
| Un error que costó varios intentos | la lección (`aprender`) |

**No va:** lo que ya está en los archivos, ni lo que solo sirve para esta charla.

**Si la lista sale vacía y `git status` no muestra cambios:** «nada nuevo que guardar», y se termina. No hay commit vacío.

## O2 · Buscar antes de escribir

Por cada punto, Grep en el archivo destino con dos o tres palabras del tema. Una de cuatro:

- **SUMAR:** no existe. Se agrega.
- **ACTUALIZAR:** ya existe. Se edita ese lugar sin perder el porqué («Actualizado 15/03: …»). Nunca una entrada nueva por cada corrección del mismo tema.
- **REEMPLAZAR:** lo nuevo deja sin efecto lo viejo. Lo viejo queda marcado «REEMPLAZADO el <fecha>: ahora …». **Nada se borra.**
- **NADA:** ya está dicho igual.

Lo que mueve, fusiona o archiva más de lo de esta sesión se propone y espera el OK.

## O3 · Escribir

- Fechas absolutas (15/03/2026), nunca «hoy» ni «ayer».
- Quién lo dijo si importa (el dueño, el contador, un cliente sin nombre).
- Sin datos de clientes fuera de `clientes-privado/`. Sin claves nunca.
- Antes de editar un archivo, releelo: puede haberlo tocado otra sesión.

## O4 · Controlar y respaldar

1. `python herramientas/revisar_repo.py` (en Mac, `python3`). **Si avisa una clave o un dato personal fuera de lugar, no hay commit:** se arregla primero.
2. Si cambiaste una Skill: `python herramientas/sincronizar_skills.py` para que la copia de Codex quede igual.
3. `git add` **por ruta** de lo que se tocó (nunca `git add -A`: así no se cuela un archivo que no debía).
4. **Un solo commit** con mensaje «Ordenar <fecha> <hora>: <qué se guardó>».
5. `git push`. Si dice que las ramas divergieron («diverged», «non-fast-forward»): frená y avisá. Nunca un merge automático ni un push forzado. Sin internet: el commit local ya es el guardado; se dice «guardado local, falta subir».

Si el dueño no usa GitHub, O4 termina en el paso 1: los archivos ya están en su carpeta (y en la copia de seguridad que tenga configurada).

## O5 · Contestar

```
🗂️ Ordenado <fecha> <hora>
Lecciones: <n> nuevas · <n> actualizadas
Decisiones: <n> (o «ninguna»)
Contexto: <qué archivo cambió, o «sin cambios»>
Trabajos: <estado.md tocado, o «ninguno»>
Respaldo: 🟢 subido a GitHub · 🟡 solo local: <motivo> · ⚪ sin GitHub
Para la poda: <lo que vio para fundir o archivar, o «nada»>
```

## Reglas

- Hacer commit es a pedido: «ordenar» cuenta como pedido. Fuera de eso, nadie commitea solo.
- Nunca `git add -A`, nunca un merge automático, nunca un push forzado.
- Nada se borra: lo viejo se marca o se mueve a `archivo/`.
- `ordenar` no poda: si ve algo para fundir o archivar, lo anota para la poda (`memoria-y-skills`).
- Si van juntas, primero `aprender`, después `ordenar`.
