---
name: set-up-expert
description: Opens this same folder in VS Code with Claude Code, to run several jobs at once in tabs. Used only when they type the command /set-up-expert (in Codex, $set-up-expert).
disable-model-invocation: true
---

# Expert mode

The same folder, on a screen with the files on the left and several conversations at once. Everything they already set up stays the same.

1. Have them install **Visual Studio Code**, free, from https://code.visualstudio.com
2. **File > Open Folder** > `my-brain`. Have them confirm that they trust the folder.
3. Extensions (the icon with the little squares) > search for **Claude Code**, the one by Anthropic > **Install**. Sign in with their Claude account.
4. Open the chat: `Ctrl+Shift+P` (on a Mac, `Cmd+Shift+P`) > **Claude Code: Open in New Tab**. Type «How are we doing?»: their same assistant answers.
5. **Several tasks at once:** another tab with the same command. Try it: in one, a quote; in the other, the week's posts. The habit that works best is one job per tab, in different files.
6. **See what changed:** each edit is shown before and after, with accept or reject.
7. **Tasks with a day and time:** from the Claude app, in **Code > Scheduled**, on this same folder (`scheduled-tasks/README.md`).
8. **Teach it something of their own:** Skill `memory-and-skills`, to turn one of their tasks into a slash command.

Official guide: https://code.claude.com/docs/en/vs-code

Add `- [x] /set-up-expert` to `context/my-options.md`.
