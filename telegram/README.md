# Telegram: talk to your brain from your phone

To do it with your assistant beside you, one step at a time, type `/set-up-telegram`.

There are two ways. Start with the first one.

| | What for | What it needs |
|---|---|---|
| **1 · The Claude Code channel** | You write to the bot and your brain answers, with your files and your rules | A paid Claude plan, Claude Code open with the channel and the computer on |
| **2 · The alert** (`alert.py`) | A scheduled task sends you a message when it finishes: «Summary ready» | Python on your computer and **another bot**, only for alerts, with its token in your `.env` |

---

## 1 · The Claude Code channel (in testing)

**Step 1 · Create the bot.** In Telegram, search for **@BotFather** (with the blue check mark), type `/newbot`, choose a name and a username that ends in `bot`. It gives you a **token**: anyone who has it controls your bot. Don't paste it in any chat or in this repository.

**Step 2 · Install the channel.** You need Bun installed (ask Claude Code: «Install Bun on my computer and explain what it is»). Then, inside Claude Code:

```
/plugin install telegram@claude-plugins-official
```

If it says «Run /reload-plugins to apply», type `/reload-plugins`.

**Step 3 · Give it the token.**

```
/telegram:configure <your-token>
```

The token is saved on your computer, outside this folder.

**Step 4 · Open Claude Code with the channel.** Exit with `/exit` and, in the terminal, inside your folder:

```
claude --channels plugin:telegram@claude-plugins-official
```

**Step 5 · Pair your Telegram.** Write anything to your bot. It replies with a code. In Claude Code:

```
/telegram:access pair <code>
```

**Step 6 · Close the door.** So it only answers you:

```
/telegram:access policy allowlist
```

**Keep in mind:**

- Messages only arrive **while that session is open** and the computer is on.
- Whoever is on the allowlist can approve or deny permissions: only you (or someone you trust a lot).
- If the bot doesn't answer, you forgot to open it with `--channels`.
- If the token leaked: in @BotFather, `/token` gives you a new one and the old one stops working.

---

## 2 · The alert to your phone (`alert.py`)

It lets a task running on your computer let you know when it finishes.

1. **Create a new bot only for alerts** with @BotFather (as in step 1 above). If you use the same bot as the channel, Telegram doesn't let both read it at the same time.
2. **Open the terminal yourself** (don't ask Claude Code to do it: that way the token never goes through any chat), go into your folder with `cd` and type:

```
python telegram/alert.py --configurar
```

   (On Mac, `python3`.) Paste the token when it asks for it (it is hidden while you paste it), write «hello» to the new bot from Telegram and press Enter. The program saves the token and your chat number in the `.env` file, which is not uploaded to GitHub.
3. Test it without sending anything: `python telegram/alert.py --ver "Hi, I'm your brain"`.
4. Send it for real: `python telegram/alert.py "Hi, I'm your brain"`.

If it says it can't find Python, install it from python.org (on Windows, check «Add python.exe to PATH»).

**The morning alert** already uses it: `python tools/morning_alert.py --telegram` sends the counts of the day (without client names) once this bot is set up.

In a scheduled task, add at the end of the instruction: «When you finish, run `python telegram/alert.py "<one-line summary>"`».

**What never goes through Telegram:** keys, passwords, client data. The alert says «done, it's in work/», not the content.
