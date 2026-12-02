---
name: mejorar-una-tarea
description: Picks the task of the week that is worth getting off your plate and turns it into something the assistant does (a template, a Skill, an automatic reminder), one at a time, with a week of hands-on testing before leaving it to run on its own. Use it when someone says «what do I automate next?», «I do this by hand every week», «improve this task», «what do I teach the assistant this week», on Fridays, or when aprender flagged a lesson for the third time.
---

# Improve a task: the task of the week

One per week, finished. Not a plan of ten things: one task that by Friday you no longer do yourself. After a month of this the assistant becomes truly useful, and you start seeing which ones come next on your own.

## When

- Friday afternoon, 20 minutes: the task for next week is chosen.
- When a task «bugs» you in the middle of the week.
- When `aprender` flagged the same lesson for the third time: it is no longer a lesson, it is something that needs building.

## What it reads before asking

`contexto/prioridades.md`, `contexto/sobre-mi.md` (what is hardest), `decisiones/registro.md` (what was already built or discarded), `memoria/lecciones.md`, the existing Skills and `trabajos/` from the last 14 days (that is where you see what was asked for by hand several times).

## 1 · Find the candidate: three drawers

Instead of talking about «what to automate», the week is reviewed with three questions, in this order:

1. **The drawer of repeats:** «What did you write or explain to more than one person this week in almost the same words?» (messages, quotes, directions, the same «here are the details»).
2. **The drawer of put-offs:** «What didn't get done, or got done late, because you didn't get to it?» (collecting payment, replying, asking for a review, updating the spreadsheet).
3. **The drawer of scares:** «What slipped through or went wrong this week?» (an unconfirmed appointment, a due date, an old price).

What shows up in two drawers is the candidate. If it shows up in all three, there is nothing more to discuss.

Output: up to 3 candidates, one line each, with the drawer they fell into. «Which one this week?»

## 2 · The instruction sheet

Before building anything, the owner explains the task to the assistant **as they would explain it to someone starting work tomorrow**, in a short sheet the assistant fills in with their answers:

- **Starts when:** what triggers it (a message arrives, it is Monday, something is due, a job ends).
- **Needs:** where the data comes from (the sheet, a spreadsheet, an email, what the customer sends).
- **Does:** the steps, the way you do them, including the ones that seem obvious.
- **Delivers:** what comes out and where it goes (a draft, a row in the spreadsheet, a notice).
- **What only you decide:** the point where you do not want anyone else deciding (approving, signing, giving a price outside the list).
- **How you know it went well:** the detail you look at to tell.

If the owner cannot fill in «Does» in fewer than 8 clear steps, the task is not ready to delegate yet: it is noted as «to look at more calmly» and another candidate is chosen. It is not a failure, it is information.

## 3 · What happens to the task?

With the sheet filled in, one of three, in this order:

| Verdict | When | What happens |
|---|---|---|
| **Drop it** | Nobody notices if it stops being done, or it is done «because it always has been» | It stops being done. Noted in `decisiones/registro.md`. It is the best possible result |
| **Shorten it** | It is needed, but half the steps are copying, searching or writing things out cleanly | The assistant takes those steps; the owner keeps the decision. It is the most common case |
| **Keep it** | It is purely your judgment or it is what the customer values about you in person | It is not touched. Noted so it is not proposed again |

## 4 · How much it does on its own: three gears

For what gets «shortened», the assistant starts in the lowest gear and only moves up when a week went cleanly.

| Gear | How it works | Moves to the next one when |
|---|---|---|
| **With you beside it** | You ask for it every time and look at every result | Five runs in a row without correcting anything |
| **Leaves you the draft** | It does it without being asked (or with a scheduled task) and leaves you the result to approve | Two weeks in which you approved almost everything without changes |
| **Only flags the unusual** | It does it and saves it; it only shows you what is out of the ordinary | Never for what sends, charges, publishes or deletes: that always stays with your OK |

Anything that touches money, customers or something public does not go past the second gear. Period.

## 5 · The smallest thing that works

Build the minimum that solves the sheet, in this order, and stop at the first one that is enough:

1. **A template** in `plantillas/` that the assistant fills in when you ask.
2. **A Skill** with the steps from the sheet (`memoria-y-skills`, section 4), so any session does it the same way.
3. **A reminder or a scheduled task** (`tareas-programadas/`), only once the Skill has worked by hand for a week.
4. **A small script** in `herramientas/` if the copying and clean-up part is always the same.

At the top of the file that is created goes one line: «Test week: from [date]. Run by hand and read every result until [date + 7]». Until that date it is not scheduled and does not move up a gear.

## 6 · The following Friday

Before choosing the next task, last week's task is measured with the last line of the sheet («how you know it went well») and a simple number: how many times it ran, how many times it had to be corrected, how much time it gave back to you. Three possible results: it moves up a gear, it stays the same one more week, or it goes back to the sheet because something was missing.

## What it leaves each time

- An entry in `decisiones/registro.md`: the task, the verdict, the gear and the dates of the test week.
- What was built (template, Skill, task or script), with its test-week line.
- A 6-line wrap-up: which task, which drawer, what was built, how it is measured, when it is reviewed.

## Rules

- One task per week. The second one waits until the next Friday.
- Drop before shortening; shorten before building something new.
- Nothing that sends, charges, publishes or deletes goes past «leaves you the draft».
- If the instruction sheet cannot be written, the task is not delegated yet.
- Only `decisiones/registro.md` and what gets built are touched.
