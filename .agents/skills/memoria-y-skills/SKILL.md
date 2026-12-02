---
name: memoria-y-skills
description: The one that teaches how to write everything else. What goes into memory and what does not (and what goes to AGENTS.md, to contexto/, to a Skill, to an estado.md or to decisiones/), how a lesson is written and updated, how pruning works (duplicates, expired items, contradictions), the estado.md for picking up a long job, and how to write a new Skill (header, triggers, steps, stops, version). Use it when someone says «save this», «remember that», «this is a rule», «clean up the memory», «make the Skill for X», «turn it into a Skill», «how do I pick up X again», and before creating or editing any SKILL.md.
---

# Memory and Skills

So that what was learned is not lost, lives in one single place, and any session finds it and applies it the same way.

## 1 · Where each thing goes (before writing, choose the place)

| What it is | Where it goes |
|---|---|
| A correction or preference from the owner that applies to many tasks | `memoria/lecciones.md` (`aprender` Skill) |
| A business fact (price, hours, policy, tool) | `contexto/ficha-del-negocio.md` or the matching `contexto/` page |
| Who the owner is, how they work, how they want answers | `contexto/sobre-mi.md`, `contexto/voz.md` |
| An instruction every session must always have loaded | `AGENTS.md` (and `CLAUDE.md` imports it). With the owner's OK |
| The long detail of something (a price list, a procedure, a manual) | `referencias/` |
| The know-how of a task with a beginning and an end | **A Skill** (section 4) |
| The progress of a long job | `trabajos/<trabajo>/estado.md` (section 3) |
| A decision that matters | `decisiones/registro.md`, at the end, never deleted |
| What is open to do | `clientes-privado/tareas.md` |

**Never into memory or `contexto/`:** customer data (it goes to `clientes-privado/`, which is not uploaded), passwords or tokens (they go in `.env`), what can be worked out by reading the files, the day's numbers.

**When to save:** when the owner corrects something, confirms a rule or says «remember», and when a stable fact appears that the next session needs and cannot work out. Not for every detail.

## 2 · The three mechanisms (so the brain does not decay)

| Mechanism | What it is | How it is done here |
|---|---|---|
| **Tidy up** | When each session closes, what is new goes to its file with date and source | `ordenar` Skill |
| **Learn** | Every mistake becomes a lesson with its warning: «when you are about to do this, read this» | `aprender` Skill; if it belongs to a process, also inside that Skill |
| **Prune** | A periodic pass that removes what is old, merges what is repeated and flags what contradicts | This Skill, section 5, once a month |

## 3 · The estado.md for picking up a long job

An assistant that restarts does not see the chat. Every job longer than one session has `trabajos/<trabajo>/estado.md` with three blocks:

1. **Phase table** with traffic light and date (🟢 done · 🟡 waiting for the owner · 🔴 blocked · ⚪ not started · ⏸️ paused on purpose).
2. **Current decisions, at most 15 lines:** name, scope, what is approved. What is new overrides what is old. It is the only thing you need to read to pick up again.
3. **Log:** one line per event, with date, time and origin («03/15 10:40 (the owner, by chat): cover approved, option B»).

It is written when opening and closing each stop, when choosing something and when finishing a phase. What is rejected goes to `descartados/`. «Let's continue with X» = read the `estado.md` and send the card with what there is, which stop is open and what is needed.

**The difference:** memory keeps how work is done; `estado.md` keeps where this job was left.

## 4 · How to write a Skill

### Before
1. Does a similar one already exist? (`ls .claude/skills/`). If it does, improve that one.
2. Gather the sources: lessons on the topic, neighboring Skills, scripts that already exist, what the `estado.md` files of real jobs say.
3. Mark the border with the neighbors: what this one does and what it leaves to each of the others. If another one already covers a step, it is called, not copied.

### The folder and the header
`.claude/skills/<nombre-en-minusculas>/SKILL.md`. Its own scripts go in `scripts/` inside that folder; if several Skills use them, in `herramientas/`.

```
---
name: <same as the folder>
description: <what it does, in one or two sentences>. Use it when someone says «<exact phrase>», «<another>», <situation without a phrase>.
---
```

**The `description` is what decides whether the Skill is triggered:** it has the phrases the way the owner says them, in quotes, and the situations. Up to 1,024 characters.

### The body
1. **When it is used and when it is not** (and which Skill to use in that case).
2. **What comes out and when it is done.**
3. Numbered **steps**: what is read, what is run (exact command), what comes out. **The 🛑 stops with a code:** what is shown, what the owner answers, who decides.
4. **Rules and a checklist** that are ticked point by point. The hard rules in `AGENTS.md` are not loosened in a Skill.
5. **Improvements:** versions and corrections, one line each.

If it is used through chat from a phone: short format, one fact per line, numbered options.

### When finished
1. If there is a script: `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`.
2. `python herramientas/sincronizar_skills.py` (the copy for Codex).
3. `python herramientas/revisar_repo.py`.
4. The line in `AGENTS.md` if the owner needs to know it exists (with their OK).

### Versions
- **0.1 draft:** written from the sources, without the owner's correction.
- **0.x tested:** the owner asked for a dry run («tell me how you would do it, without doing anything») and corrected it.
- **1.0:** it ran on a real request and went well.

## 5 · Pruning (once a month, 20 minutes)

Review `memoria/lecciones.md`, `AGENTS.md`, `contexto/` and the Skills, looking for:

| Finding | What is proposed |
|---|---|
| Two lessons that say the same thing | Merge into the more complete one; the other is marked «merged into L<n>» |
| An expired lesson (it had an end date) | «EXPIRED on <date>» and moved to the History section |
| Two that contradict each other | Written in both («conflicts with L<n>: … applies»); the owner's most recent one wins; if it is not clear, ask |
| A lesson that a script or a Skill already enforces | To «Already automatic», with what enforces it |
| A Skill not used in 60 days | Candidate for `archivo/` (not deleted) |
| A cited path that does not exist | Fixed or removed |
| Context not touched in more than 60 days | Propose `entrevistame` on that topic |

Each finding is a numbered proposal, one at a time, with the owner's OK. Nothing in bulk. Archiving is not deleting: it is moved to `archivo/memoria/<fecha>/`.

**Count what is measured, not the feeling:** before and after, how many live lessons, how many duplicates, how many broken paths. It goes in `trabajos/revisiones/poda-<fecha>.md`.

## 6 · Dry runs (how a Skill is trained)

1. The owner asks for something concrete: «dry run: put together the quote for a kitchen remodel».
2. The assistant explains step by step how it would do it **without doing anything:** what it would read, what it would ask (only what it cannot work out), which stop comes first, how long it takes.
3. The owner corrects. Each correction goes into the Skill («Improvements» section) and, if it applies to other tasks, into a lesson.
4. Real request: it is used and what was corrected is noted.
5. Schedule only when asked, with the Skill tested.
