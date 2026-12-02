---
name: ordenar
description: Closing a session. It saves in its place only what is new from this conversation (lessons, decisions, context, the status of a long job), searching first so it updates instead of duplicating, runs the repository check and backs it up to GitHub with a single commit. Use it when someone says «tidy up», «save today's work», «close the session», «don't let anything get lost», «make a backup», and when closing a long job. If there is nothing new, it says so and touches nothing.
---

# Tidy up: what is new does not stay in the chat

When closing, what was decided, learned or moved forward goes to its file and gets backed up. It is the first of the brain's three mechanisms (tidy up, learn, prune).

## O1 · What was new

Go over the conversation and list only what left a new piece of information:

| What it was | Where it goes |
|---|---|
| A correction, rule or preference from the owner | `memoria/lecciones.md` (with the `aprender` Skill) or a line in `AGENTS.md` if it is permanent (with their OK) |
| A business fact (price, hours, policy, new tool) | `contexto/ficha-del-negocio.md` or the matching `contexto/` page |
| A decision | `decisiones/registro.md`, one line at the end: date · what · why |
| A long job half done | its `trabajos/<trabajo>/estado.md` (phase table, current decisions, log) |
| Something open that continues later | `clientes-privado/tareas.md` |
| A mistake that took several tries | the lesson (`aprender`) |

**What does not go:** what is already in the files, or what only matters for this conversation.

**If the list comes out empty and `git status` shows no changes:** «nothing new to save», and it ends. No empty commit.

## O2 · Search before writing

For each point, Grep the target file with two or three words from the topic. One of four:

- **ADD:** it does not exist. It is added.
- **UPDATE:** it already exists. That place is edited without losing the reason («Updated 03/15: …»). Never a new entry for each correction on the same topic.
- **REPLACE:** what is new cancels what is old. The old one is marked «REPLACED on <date>: now …». **Nothing is deleted.**
- **NOTHING:** it is already said the same way.

Anything that moves, merges or archives more than this session's material is proposed and waits for the OK.

## O3 · Write

- Absolute dates (03/15/2026), never «today» or «yesterday».
- Who said it, if it matters (the owner, the accountant, a customer without a name).
- No customer data outside `clientes-privado/`. Never passwords.
- Before editing a file, reread it: another session may have touched it.

## O4 · Check and back up

1. `python herramientas/revisar_repo.py` (on Mac, `python3`). **If it flags a password or personal data out of place, there is no commit:** fix it first.
2. If you changed a Skill: `python herramientas/sincronizar_skills.py` so the Codex copy matches.
3. `git add` **by path** for what was touched (never `git add -A`: that way no file that should not go in slips through).
4. **A single commit** with the message «Ordenar <date> <time>: <what was saved>».
5. `git push`. If it says the branches diverged («diverged», «non-fast-forward»): stop and warn. Never an automatic merge or a forced push. No internet: the local commit is already the save; say «saved locally, still needs uploading».

If the owner does not use GitHub, O4 ends at step 1: the files are already in their folder (and in whatever backup they have set up).

## O5 · Reply

```
🗂️ Tidied up <date> <time>
Lessons: <n> new · <n> updated
Decisions: <n> (or «none»)
Context: <which file changed, or «no changes»>
Jobs: <estado.md touched, or «none»>
Backup: 🟢 uploaded to GitHub · 🟡 local only: <reason> · ⚪ no GitHub
For pruning: <what it saw to merge or archive, or «nothing»>
```

## Rules

- Committing happens on request: «tidy up» counts as a request. Outside of that, nobody commits on their own.
- Never `git add -A`, never an automatic merge, never a forced push.
- Nothing is deleted: what is old is marked or moved to `archivo/`.
- `ordenar` does not prune: if it sees something to merge or archive, it notes it for pruning (`memoria-y-skills`).
- If they go together, first `aprender`, then `ordenar`.
