---
name: see-options
description: Shows everything that can be added to this Second Brain, in simple cards with their command, and marks with ✅ what the person already uses. Use it when they type «/see-options», «see options», «the menu» or «what else can I do with this». Also when they ask for a setup without the slash («set up WhatsApp», «set-up-instagram»), to tell them the exact command.
---

# See options

1. Run `python tools/options.py` (on a Mac, `python3`).
2. Show the cards complete and in that order, with their emojis and with the ✅ where it appears. The commands, with the slash in front.
3. Close with a single line: «You also have them in the `options.html` file in your folder: it opens with a double click.»

The cards stay in view and the person decides when to use one. Don't ask which one they want or suggest starting. If none has a ✅, just show them, without commenting on it.

If there is no Python, read the `FICHAS` list in `tools/options.py` and show it all the same.

When a setup ends without leaving a trace the program can see (email, agents, assistants, phone, backup, product, meta, expert), the Skill that did it adds a line to `context/my-options.md`: `- [x] /set-up-email`.

In Codex, commands are typed with `$`: `$set-up-whatsapp`.

If someone asks for a setup without the slash, don't start it on your own: tell them in one sentence what to type, for example: «Type `/set-up-whatsapp` and we'll do it together, step by step». Those commands all exist, even if you don't see them among your Skills.
