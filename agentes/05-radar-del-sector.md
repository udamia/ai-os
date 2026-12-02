# Agent 05 · Industry radar

For any professional · **Type:** Alarm clock · **App and minimum plan:** paid ChatGPT, Claude or Gemini

## The profile

| | |
|---|---|
| What it looks at | Trusted public websites, starting with yours. |
| Never | makes up news or gives tax or legal advice. |
| Where it leaves the result | 5 news items with links. |
| When it asks for your OK | Before sending, publishing, creating or changing anything |

## The instruction (change the [brackets])

```
Every Monday at 8, look for last week's news about [your industry] in [your country], starting with [the official or industry websites you follow]. Choose the 5 most useful for [who you are, for example: an accounting firm]. For each one: a title, 2 lines on what changes for me and the link to the source. If a news item is not confirmed by an official source, write «to be checked». If there is nothing important, tell me: do not fill space.
```

## Where you schedule it

With a schedule. In Claude: a scheduled task from the chat (Scheduled > New task) or in Claude Code (Scheduled > New task). In ChatGPT: a new chat with the schedule written in the instruction. In Gemini: scheduled actions or Task. See `tareas-programadas/LEEME.md`.

**First, a test by hand:** paste the instruction in a chat and change the schedule to «now» (or «take the latest email»). If the result is useful for a week, only then schedule it.

You will get: every Monday, 5 news items with their link. Before acting, always open the source.
