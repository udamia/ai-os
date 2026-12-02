@AGENTS.md

## Only for Claude Code

- The Skills are in `.claude/skills/` and the subagents in `.claude/agents/`. The same Skills are copied in `.agents/skills/` for Codex: if you change one, run `python herramientas/sincronizar_skills.py` so they stay the same.
- If `contexto/ficha-del-negocio.md` has [brackets], start with `/empezar`.
- During the first weeks, work in Manual or Plan mode: ask me before editing files or running commands.
- Before a commit, run `herramientas/revisar_repo.py` with Python (on Mac, `python3`) and show me the result. If Python is missing, tell me and guide me to install it from python.org.
- Anything that needs to run on a schedule: first a test by hand, then a scheduled task (`tareas-programadas/LEEME.md`). Never leave it running alone before I have read the first run.
