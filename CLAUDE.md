@AGENTS.md

## Solo para Claude Code

- Las Skills están en `.claude/skills/` y los subagentes en `.claude/agents/`. Las mismas Skills están copiadas en `.agents/skills/` para Codex: si cambiás una, corré `python herramientas/sincronizar_skills.py` para que queden iguales.
- Si `contexto/ficha-del-negocio.md` tiene [corchetes], arrancá con `/empezar`.
- Las primeras semanas trabajá en modo Manual o Plan: preguntame antes de editar o correr órdenes.
- Antes de un commit, corré `herramientas/revisar_repo.py` con Python (en Mac, `python3`) y mostrame el resultado. Si falta Python, avisame y guiame para instalarlo desde python.org.
- Lo que haga falta programar con horario: primero una prueba a mano, después una tarea programada (`tareas-programadas/LEEME.md`). Nunca la dejes sola sin que yo haya leído la primera corrida.
