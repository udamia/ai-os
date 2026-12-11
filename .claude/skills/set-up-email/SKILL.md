---
name: set-up-email
description: Connects the person's email and calendar, so the assistant tells them what to answer and who they are seeing today. Used only when they type the command /set-up-email (in Codex, $set-up-email). Mentioning an email in a conversation doesn't start it.
disable-model-invocation: true
---

# Your email and your calendar

1. Tell them what they get: every morning they know which emails are waiting for an answer and what is on the calendar. The assistant reads and prepares drafts; they are the one who sends them.
2. In the Claude app: **Settings > Connectors > Gmail > Connect**. A Google window opens: they choose their account and accept. They type their password only there.
3. Have them close this folder and open it again. Try: «Which of today's emails are waiting for an answer?». Show them three, one line each.
4. The same with **Google Calendar**. Try: «What do I have tomorrow?».
5. If they use Outlook or another email, look for it in that same list of connectors. More detail: `references/connectors.md`.
6. Run the Skill `morning`: it now includes emails and calendar.

To close, add `- [x] /set-up-email` to `context/my-options.md` (create the file if it isn't there).
