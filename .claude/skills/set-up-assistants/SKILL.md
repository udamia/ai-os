---
name: set-up-assistants
description: Chooses an assistant from the assistants/ folder and gets it ready (emails, sales, paperwork, weekly menu, trips, household finances, suspicious message checker). Used only when they type the command /set-up-assistants (in Codex, $set-up-assistants).
disable-model-invocation: true
---

# Your assistants

1. Read `assistants/README.md` and show the list in three groups, one line each: **For your work**, **For your home**, **To look after you** (suspicious messages, paperwork).
2. With the one they choose, open its file, fill in the [brackets] with their sheet and `context/voice.md`, and save their version in `work/assistants/`.
3. Try it right then with a real case of theirs.
4. Tell them how to use it: here, by asking for it by name; or on the phone, by copying the instructions into a Project in Claude, ChatGPT or Gemini.

Add `- [x] /set-up-assistants` to `context/my-options.md`.
