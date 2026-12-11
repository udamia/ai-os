---
name: set-up-agents
description: Puts an agent from the agents/ folder to work (unanswered quotes, tomorrow's appointments, reviews, unpaid invoices, due dates), with its day and time. Used only when they type the command /set-up-agents (in Codex, $set-up-agents). Mentioning agents in a conversation doesn't start it.
disable-model-invocation: true
---

# Your agents

An agent does a task on its own, on the day the person chooses, and leaves the work ready for them to approve.

1. Read `agents/README.md`, their profession and `context/about-me.md` (what weighs on their day). Show them the three that help them most, one line each: what it does and what it leaves ready. Further down, in one line, the others by name.
2. With the one they say, open its file and fill in the [brackets] with their sheet.
3. If it uses their email or calendar, connect that first (`/set-up-email`).
4. Do the task once now, with their data, and show them the result. Adjust whatever they want.
5. Schedule it the way the file says, with the day and time they choose (`scheduled-tasks/README.md` explains where). In the Claude app: **Code > Scheduled > New task**.
6. Tell them when they will have the first one and where it will be.

Add `- [x] /set-up-agents` to `context/my-options.md`.
