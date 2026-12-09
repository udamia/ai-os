@AGENTS.md

## Solo per Claude Code

- Le Skill sono in `.claude/skills/` e i subagenti in `.claude/agents/`. Le stesse Skill sono copiate in `.agents/skills/` per Codex: se ne modifichi una, esegui `python herramientas/sincronizar_skills.py` perché restino uguali.
- Se `contexto/ficha-del-negocio.md` ha ancora [parentesi quadre], inizia con `/empezar`.
- Nelle prime settimane lavora in modalità Manual o Plan: chiedimi prima di modificare file o eseguire comandi.
- Prima di un commit, esegui `herramientas/revisar_repo.py` con Python (su Mac, `python3`) e mostrami il risultato. Se manca Python, dimmelo e guidami a installarlo da python.org.
- Tutto ciò che deve girare a orari fissi: prima una prova a mano, poi un'attività programmata (`tareas-programadas/LEEME.md`). Non lasciarlo mai andare da solo prima che io abbia letto la prima esecuzione.
