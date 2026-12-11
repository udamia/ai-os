@AGENTS.md

## Само за Claude Code

- Skills са в `.claude/skills/`, а подагентите в `.claude/agents/`. Същите Skills са копирани в `.agents/skills/` за Codex: ако смениш някой, изпълни `python herramientas/sincronizar_skills.py`, за да останат еднакви.
- Ако в `contexto/ficha-del-negocio.md` има [скоби], започни с `/empezar`.
- Първите седмици работи в режим Manual или Plan: питай ме, преди да редактираш или да изпълняваш команди.
- Преди commit изпълни `herramientas/revisar_repo.py` с Python (на Mac `python3`) и ми покажи резултата. Ако няма Python, кажи ми и ме преведи през инсталирането от python.org.
- Каквото трябва да върви по график: първо проба на ръка, после задача по график (`tareas-programadas/LEEME.md`). Никога не я оставяй сама, преди да съм прочел първото изпълнение.
