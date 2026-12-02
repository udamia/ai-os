---
name: revisar-mi-cerebro
description: Checks that the second brain is well built and up to date: complete and current context, rules without contradictions, Skills and subagents well formed and copied for Codex, paths that exist, no passwords or customer data out of place, and what is used and what is not. It leaves a dated report in trabajos/revisiones/ with a score per area and the 3 improvements that add the most. Use it when someone says «check my brain», «audit the folder», «is everything set up right?», once a month and before a migration.
---

# Check my brain

A structural review: is it well built? (Which part of the business to improve belongs to `mejorar-una-tarea`.) It only reads. It leaves a report and proposes; it changes something only with the OK.

## Step 1 · The mechanical part

```
python herramientas/revisar_repo.py
```

(On Mac, `python3`.) Required files, Skills with a header and a name equal to the folder, an identical copy for Codex, well-formed subagents, `.gitignore` with what is not uploaded, no passwords, no personal data outside `contexto/` and `clientes-privado/`. Whatever it flags goes first in the report.

## Step 2 · The four areas (score from 0 to 5 each)

### A · Context (does it know me?)
- `contexto/` with no [brackets] in ficha, sobre-mi, voz and prioridades.
- The sheet has prices, hours, policies and at least 5 frequently asked questions.
- `prioridades.md` reviewed less than 60 days ago (check the file date or the last line).
- `voz.md` with at least one real message pasted in.

### B · Rules (does it know how to work?)
- `AGENTS.md` and `CLAUDE.md` consistent (CLAUDE imports AGENTS; nothing that says the opposite in the two).
- The hard rules are there (nothing is sent without OK; passwords in `.env`; customers in `clientes-privado/`; old things to `archivo/`).
- `memoria/lecciones.md` with live lessons and no contradiction between two of them.
- No path cited in `AGENTS.md` or in a Skill points to a file that does not exist (Grep for `` `ruta/` `` and check).

### C · Capabilities (does it have what it needs?)
- Skills: each one with `name` equal to the folder and a `description` that says when to use it; no two triggered by the same phrase (compare descriptions).
- Subagents with `name`, `description` and minimal tools.
- Scripts in `herramientas/`: each one runs with `--help` or with no arguments without breaking (`python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"` at least).
- Connectors: the ones the person said they use in `sobre-mi.md` are actually connected (ask if it cannot be checked).

### D · Use (is it used?)
- `trabajos/` with files from the last 14 days.
- `decisiones/registro.md` with entries from the last month.
- Do the scheduled tasks listed as active in `tareas-programadas/` actually run? (the latest output in `trabajos/`).
- Skills never used in 60 days: candidates for archiving, not for deleting.

## Step 3 · The report

`trabajos/revisiones/YYYY-MM-DD.md`:

```
# Review · <date>
Mechanical: ALL GOOD / <n> warnings
A Context: n/5 · B Rules: n/5 · C Capabilities: n/5 · D Use: n/5 · Total: n/20

## What failed, with evidence
- <area> · <what> · <where> · <how it was checked>

## The 3 improvements that add the most (in order)
1. <what> → <who> → <how to check it is done>
2. ...
3. ...

## Compared with the previous review (if any)
<what went up, what went down, what was fixed>
```

Each failure with evidence: path, line or command. Without evidence it is not a failure, it is a suspicion, and it is called that.

## Step 4 · What is done with each thing

- The mechanical issues (a Skill without a Codex copy, a name different from the folder): fixed on the spot with the OK, it is harmless.
- A contradiction between rules: shown, and the owner decides. It is not chosen on its own.
- A broken path: corrected to the right name or the reference is removed.
- Old context: propose `entrevistame` with the concrete topic.
- A missing capability: propose `mejorar-una-tarea`.
- Do not claim a higher score until the next review: use builds up with use.

## Rules

- Read only. The only thing it writes is the report (and the mechanical fixes with OK).
- It never opens `.env` or `clientes-privado/` to show their content: it only confirms they exist and are outside git.
- Once a month is enough. Before moving the brain to another computer, it is required.
