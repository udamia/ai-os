# Agent 16 · The alert every morning

For any professional or business · **Type:** Alarm clock · **App and minimum plan:** Claude Code (the Claude app, Code tab) on your folder; Gmail and Calendar optional

## The profile

| | |
|---|---|
| What it looks at | Your payments and due dates, your client follow-ups and your tasks (in `private-clients/`); if there are connectors, unanswered emails and today's calendar. |
| Never | sends, deletes or changes the calendar. |
| Where it leaves the result | `work/morning-<fecha>.md`, the drafts in `work/drafts/`, and a short alert on Telegram if you set it up. |
| When it asks for your OK | Before sending any draft. |

## The instruction (it is ready: it is the `morning` Skill)

```
Monday to Friday at 7:30, do this: use the morning Skill. Run python tools/morning_alert.py (on Mac, python3), add the unanswered emails and today's calendar if I have connectors, save the report in work/ and leave the 3 most urgent drafts in work/drafts/. Do not send anything, do not delete anything and do not change the calendar. If the alerts bot is set up, run python tools/morning_alert.py --telegram at the end.
```

## Where you schedule it

In the Claude app, **Code** tab, with your folder open: **Scheduled > New task > Set up manually**, and in the advanced options, **only on this computer** (it needs your folder). The step-by-step guide and the alternatives (without Claude, in the cloud) are in `scheduled-tasks/morning-alert.md`.

**First, a test by hand:** type «How are we doing?». If the result is useful for three days, only then schedule it.

You will get: at 7:30, the first things you need to do today, in 10 lines, with the drafts ready.
