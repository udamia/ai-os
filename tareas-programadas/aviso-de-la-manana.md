# Task · The morning alert

- **When:** Monday to Friday at 7:30 (or half an hour before you start).
- **Where it works best:** the Claude app on your computer, as a scheduled task on this folder (it needs the folder, so it is not a cloud task). If you want it to run with the computer off, see option 3.
- **What it never does:** send, delete or pay. It leaves the report in `trabajos/` and, if you set it up, a short alert on Telegram.

## Option 1 · Test it by hand (do this first)

In your assistant, inside the folder:

```
How are we doing?
```

It uses the `manana` Skill. If the result is useful three days in a row, schedule it.

## Option 2 · Have it run by itself on your computer (recommended)

In the Claude app: **Code** tab, open this folder, and in the **Scheduled** menu tap **New task** > **Set up manually**. In the advanced options choose to run it **only on this computer** (that way it sees your folder). Paste this instruction:

```
Monday to Friday at 7:30, do this: use the manana Skill. Run python herramientas/aviso_manana.py (on Mac, python3), add the unanswered emails and today's calendar if I have connectors, save the report in trabajos/ and leave the 3 most urgent drafts in trabajos/borradores/. Do not send anything, do not delete anything and do not change the calendar. If the alerts bot is set up, run python herramientas/aviso_manana.py --telegram at the end.
```

The computer must be on (or awake) at that time. Tap **Run now** the first time and read the result.

## Option 3 · With the computer off (if your plan allows it)

Claude Code's cloud scheduled tasks (`/schedule` in the terminal or claude.ai/code/routines) run without your computer, but they work on a copy of your repository on GitHub and don't see `clientes-privado/` (it isn't uploaded). They are useful for the email and calendar part with connectors, not for your payments and follow-ups. If you want both with the computer off, the alternative is to leave a small computer on or use option 2 on one that is always on.

## Option 4 · Just the alert, without Claude

If you only want the counts of payments, follow-ups and tasks, you don't need AI: your operating system's task scheduler can run `python herramientas/aviso_manana.py --telegram` every morning. Ask your assistant to guide you to create that task on your computer (Windows: Task Scheduler; Mac: a «launchd» job or a reminder with Shortcuts). It is read-only and costs nothing.

## Before leaving it on its own

1. Run it once by hand and check the result.
2. If something is missing, add it in `clientes-privado/` (payments, follow-up, tasks): the alert only shows what is written there.
3. During the first week, read every result.
