@AGENTS.md

## Only for Claude Code

- The Skills are in `.claude/skills/` and the subagents in `.claude/agents/`. The same Skills are copied in `.agents/skills/` for Codex: if you change one, run `python tools/sync_skills.py` so they stay the same.
- If `context/business-sheet.md` has [brackets], start with `/start`.
- During the first weeks, work in Manual or Plan mode: ask me before editing files or running commands.
- Before a commit, run `tools/check_repo.py` with Python (on Mac, `python3`) and show me the result. If Python is missing, tell me and guide me to install it from python.org.
- Anything that needs to run on a schedule: first a test by hand, then a scheduled task (`scheduled-tasks/README.md`). Never leave it running alone before I have read the first run.
