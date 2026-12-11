---
name: set-up-telegram
description: Connects Telegram to this Second Brain, to talk to it from the phone and receive alerts. Does the installation with the person, one step at a time. Used only when they type the command /set-up-telegram (in Codex, $set-up-telegram). Mentioning Telegram in a conversation doesn't start it.
disable-model-invocation: true
---

# Your assistant, on Telegram

At the end, the person writes to their bot from wherever they are («who owes me money?», «make a quote for Marta») and this same brain answers, with its files and its rules.

**How it works, so you can tell them:** on the computer a window stays open that answers Telegram. Leave your computer on: that is where your assistant works from. It is a Claude Code feature called «channels», included in their plan; Anthropic offers it as a preview and keeps improving it. Official guide: https://code.claude.com/docs/en/channels

**How you work:** one step per message. You do the computer part; they do the phone part. Before installing something, tell them what it is in one line and wait for their OK. Always start with `python telegram/connect.py --revisar` (on a Mac, `python3`): it says what is ready and which step comes next. If some steps are already done, carry on from there.

## Step 1 · The bot (on the phone)

1. Open Telegram and search for **@BotFather** (the one with the blue check).
2. Send it `/newbot`. It asks for a name («Marta's assistant») and a username ending in `bot` (`marta_assistant_bot`; if it is taken, another one).
3. BotFather answers with a **key**: numbers, a colon and letters. It is theirs alone. Have them leave it there: they use it in Step 3.

## Step 2 · The programs (you do this)

Depending on what is missing in `--revisar`:

| | Windows (PowerShell) | Mac |
|---|---|---|
| Claude Code in the terminal | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Bun (joins Telegram and Claude) | `irm bun.sh/install.ps1 \| iex` | `curl -fsSL https://bun.com/install \| bash` |

Then, the official Telegram plugin (it may take a few minutes):

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install telegram@claude-plugins-official
```

If a window you just opened says it can't find `claude`, use the full path: `~/.local/bin/claude`.

## Step 3 · Save the key

Run `python telegram/connect.py --abrir-llave`. A window opens: there they paste the key and press Enter. It isn't visible as they paste it. The program checks that it works and saves it on their computer.

If they paste it in the chat, walk them through asking for another one (in BotFather, `/revoke`): that way only they have the one that works.

## Step 4 · Pair

1. Run `python telegram/connect.py --abrir`. Their assistant's window opens. The first time it may ask them to sign in with their Claude account and to confirm that they trust the folder: have them say yes.
2. From the phone, have them write «hello» to their bot. The bot answers with a code.
3. In **that window**, have them type `/telegram:access pair` and the code.
4. And then: `/telegram:access policy allowlist`. With this the bot answers only them.

## Step 5 · The alerts and the shortcut

1. `python telegram/connect.py --vincular`: the alerts (the morning one, the ones from tasks that finish) come out through the same bot.
2. `python telegram/alert.py "Hello, this is your brain"`: it has to reach them.
3. `python telegram/connect.py --acceso`: leaves «My assistant on Telegram» on the Desktop. Double click and it is answering.
4. So that it answers all day: set the computer not to sleep while it is plugged in (Windows: **Settings > System > Power**; Mac: **System Settings > Battery** or **Energy**).

## Step 6 · The first conversation

Have them try from the phone, in this order: «How are we doing?» · «What can I ask you from here?» · a real quote. When the assistant needs permission for something, buttons reach them on Telegram to say yes or no.

Ask them one single thing: «Would you like me to name your clients on Telegram, or would you rather I gave you only numbers?». Save the answer in `context/telegram.md` (`Client names: yes` or `no`). If they say yes, add with their OK this line at the end of the rules in `AGENTS.md`: «On Telegram, in my private chat with the bot, you may name my clients; phone numbers, documents and health data, no».

How it answers from the phone: Skill `answer-on-telegram`.

Close with `python telegram/connect.py --revisar`: everything on ✅. Note in `decisions/log.md`: «[date] · Telegram connected».

## If something doesn't answer

- The bot doesn't answer: the window needs to be open. Double click on the shortcut.
- It says another program is reading the bot (409): another window was left open. Close them all and open one.
- They changed keys: `--abrir-llave` again.
- Everything on ✅ and still quiet: close the window, open it again and look at the first line it writes.
