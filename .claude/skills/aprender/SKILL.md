---
name: aprender
description: The lessons of the session. It goes over the conversation looking for mistakes, things that only worked after several tries and corrections from the owner; it writes each one as a lesson with its signal («you are about to do X → stop»), numbers them and saves them in memoria/lecciones.md by adding, reinforcing an existing one or replacing it. Use it when someone says «learn», «what did we learn?», «pull out the lessons», «don't let this happen again», «write down the mistake», after something went wrong and before «tidy up» (ordenar). It is the full version of lecciones-del-dia.
---

# Learn: every mistake is paid for only once

Every mistake becomes a lesson with its warning: «when you are about to do this, read this first». It is one of the three mechanisms that keep the brain alive (tidy up, learn, prune: `memoria-y-skills`).

## AP1 · Find candidates

Go over the conversation and note:

- A mistake by the assistant: a wrong fact, a rule that was not applied, a command that failed for an avoidable reason.
- A correction from the owner («no, not like that», «I told you that…»).
- Something that only worked after several tries.
- A mistake on the owner's side that the assistant could have prevented by warning or stopping.

**It only counts if a future assistant would do something differently after reading it.** Something a written rule already says, and that simply was not read, is not a new lesson: it is a repeat of the existing one (AP3).

## AP2 · Write and show

Each candidate with a number and four lines:

```
L<n> · <topic in a few words>
What happened: <fact, with date>
Why: <the cause, not the symptom>
How to avoid it: <the rule>
Signal: <you are about to do X → stop and Y>
Goes to: <new lesson | reinforces L<m> | replaces L<m> | rule in AGENTS.md | a Skill>
```

**What is saved on its own and what is asked:**
- Lessons that make the system faster (fewer steps for the owner, fewer repeated questions, fewer blocks) **are saved without asking** and shown at the end: «if any of them is wrong, tell me which one and I will remove it».
- Lessons that add a step for the owner or touch a hard rule in `AGENTS.md` **are shown first** and only written if the owner confirms: «Which ones should I save? None is fine too.» What is not confirmed is not written.

## AP3 · Search before writing

Grep `memoria/lecciones.md` for the topic.

- **There is no similar one → ADD:** the lesson in the format below.
- **There is one that says the same → REINFORCE:** add the case with its date and raise the times counter.
- **There is one that says the opposite → REPLACE:** the old one is marked «REPLACED by L<n> on <date>». Nothing is deleted.
- If it is the rule of a process, it also goes inside that process's Skill, in the step where it is used.

Format in `memoria/lecciones.md`:

```
### L<n> · <topic> · <date> · times: 1
Signal: If you are about to <X>, stop and <Y>.
Why: <what happened and when>.
How: <the concrete action>.
```

## AP4 · The ladder

| Times it had to be said | What is done |
|---|---|
| 1 | Lesson in `memoria/lecciones.md` |
| 2 | `times: 2` and **a line for `AGENTS.md` is proposed** (edited with the owner's OK) |
| 3 | `times: 3` and **a guard is proposed**: a check in a script, a required step in the Skill, or an automatic reminder. A rule that has to be repeated three times is not fixed by writing it better |

## AP5 · Ceiling

`memoria/lecciones.md` does not go over about 60 live lessons. When it gets close, before adding: lessons that a script already enforces move to the «Already automatic» section; two with the same cause are merged; those not repeated in 90 days move to «History». Pruning does this (`memoria-y-skills`), with the owner's OK.

## AP6 · Close

```
🧠 Lessons <date>
Saved: L<n> new · L<m> reinforces L<k> (2nd time)
Not saved: L<j>
To decide: <proposed line for AGENTS.md or guard, if any>
```

This Skill does not do the backup (commit): `ordenar` does. If they go together, first `aprender` and then `ordenar`.

## Rules

- Nobody is blamed: the lesson is so the system does not repeat it.
- No customer data or passwords in a lesson.
- Absolute dates (03/15/2026), never «yesterday».
- A lesson is a signal, not a paragraph: if it does not fit in 4 lines, it calls for a guard, not more text.
