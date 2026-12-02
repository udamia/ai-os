# APIs: your assistant using Claude, ChatGPT or Gemini from a program

This folder is for when **a program of yours** needs AI without you being in the chat (chapter 17 of the book). To chat, use Claude Code or schedule tasks, **you don't need it**: your plan is enough.

## What's inside

| File | What it does |
|---|---|
| `probar_api.py` | Saves your key in the `.env` without showing it and tests it with a tiny request. Works for Claude, OpenAI and Gemini |
| `resumir_y_avisar.py` | The end-to-end exercise: summarizes a file from `trabajos/` with Claude through the API and sends it to you on Telegram |

Both use only what comes with Python: you don't need to install anything. On Mac, type `python3` instead of `python`.

## The short step-by-step

1. **Choose just one company,** the one you already use.
2. **Create the key** with a name that says what it is for, and with an expiry date:
   - Claude: **platform.claude.com > API keys > Create key**, and choose a **Workspace** for the key: your program's or **Default**. A key without a workspace does not work by itself (if you already have one like that, fill in `ANTHROPIC_WORKSPACE_ID` in the `.env`).
   - OpenAI: **platform.openai.com > API keys > Create new secret key** (**Restricted** permissions if you know what it uses).
   - Gemini: **aistudio.google.com > API keys > Create API key**, and then **Add restrictions > Restrict to Gemini API only**.
   It is shown **only once**: copy it right then.
3. **Set a spending limit before using it:**
   - Claude: **Spend limits > Monthly spend limit > Set limit** (better: a separate **Workspace** with its own limit, and the key created in that workspace).
   - OpenAI: **Limits > Spend > Edit spend limit** and turn on **Enforce a hard limit**. On the first purchase, turn off **Use auto-reload**.
   - Gemini: **Spend > Monthly spend cap > Edit spend cap**.
   Load the minimum credit and leave automatic top-up off at the beginning.
4. **Save it** from the main folder:
   ```
   python apis/probar_api.py --configurar claude
   ```
   (or `openai`, or `gemini`). It asks for it without showing it and saves it in the `.env`.
5. **Test it:**
   ```
   python apis/probar_api.py --ver claude
   python apis/probar_api.py claude "Tell me in one sentence what an API is"
   ```
6. **Check the spending** on the **Usage** page of that company's console.
7. **The end-to-end exercise** (it also needs the alerts bot: `python telegram/avisar.py --configurar`):
   ```
   python apis/resumir_y_avisar.py --ver trabajos/lunes.md
   python apis/resumir_y_avisar.py trabajos/lunes.md
   ```
8. **Before each push:** `python herramientas/revisar_repo.py` must say ALL GOOD.

## The rules for a key

- **Never** in a chat (not even the Claude Code one), on GitHub, in AGENTS.md, CLAUDE.md or in a message.
- **Only in the `.env`** of this folder, which is not uploaded. Not as a variable for the whole computer: that way Claude Code keeps using your plan.
- **One key per use,** with a spending limit and an expiry date.
- **Rotate it** every 3 months: create the new one, change it in the `.env`, test it, and only then delete the old one.

## If a key leaked

1. Turn it off or delete it right away from the console (Claude: **Disable** or **Delete**; OpenAI: the trash can; Google: disable it in the Google Cloud console).
2. Create another one and save it with `--configurar`.
3. Check the spending of the last few days.
4. Find where it ended up. If it was on GitHub, deleting the file is not enough: it stays in the history. The key comes first.
5. Write it down in `decisiones/registro.md`.

## Connecting a new API

Ask your assistant like this:

```
I want to connect my brain to the API of [app name] to [what you want it to do]. First read the official documentation and explain to me in simple words what permissions it needs, how much it costs, what limits it has and how to turn it off. Then suggest the plan and wait for my OK. Rules: the program goes in apis/, it reads the key from the .env with the name you tell me (don't ask me for it and don't read the .env), read-only if that is enough, with a --ver option that shows what it would do without doing it, and nothing is sent, deleted or paid without my OK. Before the commit, run herramientas/revisar_repo.py.
```

**Google (Gmail, Calendar, Drive):** the **connector** of your AI is almost always the better choice. If a program of your own needs the Google API, the files `credentials.json` and `token.json` are keys: the `.gitignore` already keeps them out of GitHub.
