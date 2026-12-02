---
name: entrevistame
description: A guided conversation to get something out of your head that is not written down yet (an idea, a plan, how you do something only you know, a hard decision) and leave it organized in a file. Use it when someone says «interview me», «ask me questions about X», «help me think through X», «I want to put this idea on paper», «let's fill in what's missing about my business». What is confirmed goes to contexto/ or decisiones/; the rest stays in the conversation file.
---

# Interview me: the conversation with a note-taker

For what you have in your head and not in a file. The assistant acts as interviewer and note-taker at the same time: asks short questions, every so often repeats back what it understood, and at the end leaves you an organized sheet with what is clear, what still needs deciding and what needs to be found out.

## Three kinds of conversation

| Kind | What for | How it ends |
|---|---|---|
| **Get an idea down** | A new service, a promotion, a change in how you work | A sheet with the idea written cleanly and the next steps |
| **Build a plan** | Something with dates and parts (moving the shop, a season, a launch) | A week-by-week plan, with who does what |
| **Fill in the context** | What the assistant does not know yet about your business or about you | The `contexto/` pages updated |

If it is not clear which one, that is the first question.

## Before the first question

1. Read `AGENTS.md` and whatever in `contexto/` touches the topic. What is already written is not asked again; if needed, it is confirmed in one line («I have it noted that you're open 9 to 6: is that still right?»).
2. Open the conversation sheet in `trabajos/charlas/YYYY-MM-DD-<tema>.md` (if there is already one on the same topic, ask whether to continue that one). At the top: topic, kind of conversation, date, and the three empty sections below.
3. One line for the owner: where the sheet is and how the conversation will go («short questions, every three I'll sum up what I understood, stop whenever you want»).

## How the conversation goes

- **One question, short.** If the answer needs an example, give one from their field, said as an example.
- **From big to small:** first what for and for whom; then how; at the end how much and when.
- **Every three answers, the echo:** the assistant repeats in two or three lines what it understood («so: X, Y, and Z is still open») and writes it in the sheet. If the echo is wrong, the owner corrects it right there and the sheet is corrected. That way misunderstandings do not pile up.
- **Before changing topic and before stopping, the sheet is always written.** If writing fails, say so and fix it before continuing.
- **What is not known is not made up:** it goes to «To find out», with who can know it (the accountant, a supplier, checking a spreadsheet).
- **What the assistant suggests is marked as a suggestion.** What the owner says goes in their own words when the wording matters (a price, a phrase they use, a name).
- **Decisions are kept apart from ideas:** «we're going to do it this way» is a decision; «it could be» is an idea.
- When the topic runs out or the owner says «let's stop», stop. One last question, only if it was not covered: «What worries you about this that I didn't ask?».

## The sheet

```
# <Topic> · conversation on <date> · kind: <get an idea down / build a plan / fill in the context>
Status: in progress | paused | finished

## What is clear
- <fact or decision, in the owner's words if it matters>

## What still needs deciding
- <option A / option B, what information is needed to decide>

## To find out
- <what> → <who or where>

## Assistant's suggestions (not confirmed)
- <idea>

## The conversation, in order
- <time> · <topic of the question> · <what they said, in one line>
```

If a later answer changes an earlier one, the earlier one is not deleted: add «(changed: see <time>)».

## When closing or pausing

1. Reread the sheet looking for contradictions (two things that cannot both be true). They are marked under «What still needs deciding»; the assistant does not choose for the owner.
2. **Context conversation:** what is under «What is clear» goes to the matching `contexto/` page, without overwriting what was not discussed, with the date. Decisions go to `decisiones/registro.md`. The rest stays in the sheet.
3. **Idea or plan:** the sheet is the result. If a repeated task to delegate came out of it, suggest `mejorar-una-tarea`; if a new product or service came out of it, `lanzar-producto`. They do not run on their own.
4. Close in 5 lines: where the sheet is, what went to `contexto/` or `decisiones/`, what still needs deciding, what needs to be found out and where to pick up.

## What it does not do

- It does not send anything, does not change rules in `AGENTS.md` without the OK, and does not ask for or store passwords or customer data.
- It does not turn its own suggestion into a business fact: only what the owner confirmed reaches `contexto/`.
