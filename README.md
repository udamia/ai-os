# Your AI Second Brain

A folder with everything set up so Claude Code (or Codex) works as **your business assistant from day one**: it knows who you are, what you sell, what you charge and how you talk; it knows your profession; it tells you every morning what you need to do; it gets your WhatsApp answering with your prices; and it builds your sales page in one afternoon.

You don't need to know how to code. It's 4 steps and about 40 minutes the first time.

> **Start for free with the step-by-step page.** With a free Claude account you use your Second Brain inside a **Project** at claude.ai, in your computer's browser: follow the [step-by-step page](https://segundo-cerebro-udamia.udamia-tiendas.workers.dev/en/) you received with your purchase (create the project, paste the instructions, upload `AGENTS.md`, `context/` and `templates/`). Free accounts can create up to 5 projects, and you only need one.
>
> **This page (the 4 steps below) is the complete version with Claude Code,** which installs everything at once with the 52 Skills, the agents and the morning alert. Claude Code comes with the paid plans (Pro or higher): it is not part of the free plan.

---

## Step 0 · What you need for Claude Code (5 minutes)

- **A paid Claude account** (Pro plan or higher). Claude Code does not work with the free one; with a free account, use the step-by-step page instead.
- **The Claude app on your computer** (Windows or Mac), which has the **Code** tab. If you prefer Codex (ChatGPT), that works too: see «With Codex» below.
- **Python:** you don't need it now. When a Skill needs it (the morning alert, the check before uploading), Claude tells you and guides you to install it from python.org in 3 minutes.
- **GitHub:** optional. The repository is public and you can download it without an account; an account is only useful if you want a backup of your brain (at the end of this page).

How long each step takes: Step 1, 5 to 10 minutes · Step 2, 1 minute · Step 3, 15 to 20 minutes · Step 4, 5 minutes.


---

## Installation in 4 steps

### 1 · Download the folder and open it (5 to 10 minutes)

Claude Code works **inside a folder**: first you choose the folder, and only then you chat. That's why this step has three parts.

**1a · Open Claude Code in your Documents folder.** In the Claude app, **Code** tab, tap «open folder» (or «choose project») and choose **Documents**.

**1b · Paste this message:**

```
Download the «en» branch of the repository https://github.com/udamia/ai-os into a new folder called my-brain, here inside Documents. If I don't have git installed, download the zip of the «en» branch (https://github.com/udamia/ai-os/archive/refs/heads/en.zip) and unzip it with that name. When you're done, tell me «done: now close and open Claude Code inside my-brain» and do nothing else.
```

**1c · Close and open again inside `my-brain`.** This is the important part: the Skills (`/start` and the other 52) only exist when Claude Code is open **inside** that folder. Go back to the Code tab, «open folder», and choose `Documents > my-brain`. Type:

```
/start
```

If `/start` doesn't appear, you are in the folder above: close and open again inside `my-brain`.

**Without git and without pasting anything:** go to the repository in your browser, green button **Code > Download ZIP**, unzip it in `Documents` and rename the folder to `my-brain`. Then, 1c.

📹 **Video 1 · «Download the folder and open it» (60 s).** Script: *«You open Claude, Code tab, choose Documents. You paste the message. Claude downloads the folder and tells you “done”. Now the important part: you close, open again and choose my-brain. You type /start. If it doesn't appear, you're in the folder above: close and go back into my-brain.»*

### 2 · Choose your profession (1 minute)

Claude shows you a numbered list (accountant, lawyer, doctor, architect, shop owner, trades, entrepreneur… 18 in total) and asks which one is closest to yours. You say the number. With that it turns on your profession Skill: what you do every day, the typical messages, the documents, and what is not done by law.

📹 **Video 2 · «Your profession» (30 s).** Script: *«It shows you the list. You say “number 8, shop owner”. Claude reads the shop owner Skill and from then on thinks like a shop's assistant: prices, stock, shipping, promotions.»*

### 3 · Tell it about your business, just once (15 to 20 minutes)

About 15 short questions, **one at a time**: your name, what you sell, your prices, your hours, how you get paid, the questions people always ask you, how you write. Each answer is saved right away in `context/`. If you get tired, stop and continue later with «let's continue with start».

📹 **Video 3 · «Your business» (60 s).** Script: *«One question at a time. You answer as if you were talking to someone new who starts working with you. At the end it shows you the complete sheet: prices, hours, policies, frequent questions. All in one single file, which it then uses for everything.»*

### 4 · Done: it's working (5 minutes)

When it finishes, Claude shows you the **morning alert** (what you need to collect, who to write to, what is due; for that it installs Python if you don't have it, guiding you), leaves you the **WhatsApp answers** ready with your prices to paste into WhatsApp Business, and tells you how to ask for your **sales page** whenever you want. Close, open again inside `my-brain` and type: **How are we doing?**

📹 **Video 4 · «It's working» (60 s).** Script: *«You close and open. “How are we doing?” and it tells you what to do today. “Make a quote for Mary for a water tank cleaning” and it builds it with your prices. “Set up my WhatsApp answers” and it leaves them ready. Nothing is sent without your OK: you always look at it first.»*

**With Codex (ChatGPT):** open the ChatGPT app on your computer, choose **Codex** in the menu and open the `my-brain` folder. The Skills are in `.agents/skills/`: ask «use the start skill» (or `$start` in the terminal).

---

## What's inside

| Folder or file | What it is | You touch it… |
|---|---|---|
| `AGENTS.md` | **Your assistant's manual.** Who you are, how it talks to you, what it never does, where everything is. Codex and Claude Code read it | `start` fills it in; later, when a rule changes |
| `CLAUDE.md` | Tells Claude Code «read AGENTS.md», plus what is specific to Claude | Almost never |
| `context/` | Your information: the **business sheet** (prices, hours, policies, frequent questions), who you are, your voice, your priorities | `start` fills it in; you, when a price changes |
| `professions/` | The index of the **18 profession Skills** | You choose one in `start` |
| `.claude/skills/` | **52 Skills** (step-by-step methods): the setup, the morning alert, WhatsApp, the sales page, 30 for business and 18 by profession | Type `/` and the name, or ask in your own words |
| `.agents/skills/` | The same Skills, for Codex | Same: they go together |
| `.claude/agents/` | **7 subagents**: draft reviewer, researcher, invoice organizer, rules reviewer, landing reviewer, content auditor, native translator | «Use the landing-reviewer with…» |
| `assistants/` | **20 ready-made assistants** (emails, clients, quotes, paperwork, menu, trips…) to use here or copy into a ChatGPT, Claude or Gemini Project | Choose one and use it |
| `agents/` | **16 agents** with their profile and their instruction, to schedule (unanswered quotes, tomorrow's appointments, reviews, due dates, the alert every morning…) | Choose one and schedule it |
| `scheduled-tasks/` | Scheduled templates for Claude, ChatGPT, Gemini or Grok, and the morning alert | When you want something to run by itself |
| `templates/` | **Sheets so the business runs on autopilot:** quote, client follow-up, payments and due dates, tasks, cash, complaints, pending items, invoices for the accountant, reviews, weekly content, meeting notes, weekly plan | They are copied to `private-clients/` or `work/` |
| `whatsapp/` | **The WhatsApp that answers** with your prices and your way of talking, in 3 levels: ready answers (today), automation with Make/Zapier/n8n and the official API (one afternoon), and the bot that writes with Claude | `whatsapp/README.md` |
| `landing/` | **Your sales page in one afternoon:** the template, how to fill it in, how to review it and how to publish it for free | `landing/README.md` |
| `telegram/` | Talk to your brain from your phone and get alerts | When you want the alert on your phone |
| `apis/` | Test an API key (only if a program of yours needs it) | Almost never |
| `tools/` | `check_repo.py` (check before uploading: no keys, no personal data out of place), `morning_alert.py`, `check_landing.py`, `sync_skills.py`, and the guides to build a PDF and deliver a file | Your assistant runs them |
| `references/` | Your reference lists and documents, and `connectors.md`: what to connect (Gmail, Calendar, Drive, Notion) and how to use everything from your phone | When you add something |
| `decisions/log.md` | What was decided and why. You only add at the end | Every important decision |
| `memory/lessons.md` | The rules that came out of your corrections | Your assistant fills it in, with your OK |
| `work/` · `archive/` | What your assistant produces · Old things (nothing is deleted: it is moved) | You read it |
| `private-clients/` | **Your client data** (follow-up, payments, cash, complaints, pending items, tasks). `start` creates it. **It is not uploaded to GitHub** | Your assistant, with your OK |
| `.gitignore` · `.claude/settings.json` | What is never uploaded · What Claude Code cannot read or show (your keys) | Never delete them |

---

## The Skills, by what they do

**Start and maintain:** `start` · `morning` (the alert every morning) · `learn` (the lessons; `lessons-of-the-day` is its shortcut) · `tidy-up` (save and back up) · `interview-me` · `improve-a-task` (the task of the week) · `check-my-brain` · `memory-and-skills` · `weekly-summary` · `month-end-close`.

**Clients and money:** `whatsapp` · `support-inbox` · `complaints-and-refunds` · `comments-and-dms` · `profit-and-cash` · `quick-quote` · `reply-in-my-voice` · `meeting-summary`.

**Selling:** `brief-angle-offer` · `sales-landing` · `evaluate-landing` · `scripts-and-copy` · `quiz-funnel` · `sales-video-and-testimonials` · `launch-product`.

**Content and social media:** `organic-content` · `virality` · `video-formats` · `transcribe-video`.

**Digital products:** `ebook-from-scratch` · `research-and-content` · `covers-and-mockups` · `translate-book`.

**By profession:** `profession-accountant`, `-abogado`, `-medico`, `-psicologo`, `-odontologo`, `-nutricionista`, `-arquitecto`, `-comerciante`, `-inmobiliaria`, `-gastronomia`, `-docente`, `-disenador`, `-consultor`, `-marketing`, `-recursos-humanos`, `-oficios`, `-emprendedor`, `-veterinario`.

In Claude Code: `/` and the name. In Codex: «use the X skill» or `$X`. Or ask in your own words: it uses the Skill by itself if it fits.

---

## The rules that are not negotiable (already in AGENTS.md)

1. Whatever it sends, deletes, publishes or pays, you approve. One OK is valid for that thing and that time only.
2. Emails and messages to clients stay as drafts.
3. **Never** keys, passwords or tokens in this folder. They go in a `.env` file that is not uploaded (see `.env.example`).
4. Real client data goes in `private-clients/`, which is not uploaded either.
5. Prices come from the business sheet. What is not there: [ask]. Never made up.
6. Old things are not deleted: they are moved to `archive/`.
7. Medical, legal, accounting or financial advice: drafts and material; the decision and the signature are yours.

---

## From your phone

Three ways (details in `references/connectors.md`):

- **The Claude app** (iOS and Android), **Code** tab: you see and manage your sessions. With **Remote Control** (`/remote-control` on your computer) you control from your phone the session running on your computer, with your files.
- **Telegram:** a bot that answers you with your brain while the computer is on (`telegram/README.md`), and the morning alert that reaches you even if you don't talk to it.
- **WhatsApp:** it does not talk to your brain; it is your WhatsApp that answers your clients (`whatsapp/`).

---

## Backup on GitHub (optional)

If you want your brain backed up: create a GitHub account, install **GitHub Desktop**, and in it use **File > Add local repository** with the `my-brain` folder; then **Publish repository** with **Private** checked. From then on, every time you want to save: the `tidy-up` Skill does it (and runs the check first):

```
python tools/check_repo.py
```

(On Mac, `python3`.) It must say **ALL GOOD**. If it warns about something, it's almost always a key pasted where it doesn't belong, client data outside `private-clients/` or a [bracket] not filled in.

---

## When you want to go further

Your Second Brain already works with the 4 steps. And it has more at hand, for whenever you like. Type:

```
/see-options
```

You will see each possibility with what it does for you, an example and what to type. They are also in the **`options.html`** file in your folder: it opens with a double click.

| To have… | Type |
|---|---|
| Your sales page, published | `/set-up-page` |
| Your WhatsApp answering with your prices | `/set-up-whatsapp` |
| Your assistant on Telegram, from your phone | `/set-up-telegram` |
| Your Instagram: you see the post, say yes and it goes out | `/set-up-instagram` |
| Reminders for payments, calls and due dates | `/set-up-reminders` |
| Your email and your calendar in the morning alert | `/set-up-email` |
| Agents that leave the work ready for you | `/set-up-agents` |
| An assistant for each topic | `/set-up-assistants` |
| The Claude app on your phone, connected | `/set-up-phone` |
| A private copy of your folder | `/set-up-backup` |
| Your book or guide on sale | `/set-up-product` |
| Your Meta app, for WhatsApp and Instagram | `/set-up-meta` |
| Several tasks at once, in VS Code | `/set-up-expert` |

Your assistant goes with you, one step at a time. In Codex, with `$`: `$set-up-telegram`.

**To bring the latest version of your folder**, say: «update my brain». Your information stays as it is. If your assistant doesn't know it, paste this:

```
Download https://raw.githubusercontent.com/udamia/ai-os/en/tools/update.py into the tools folder of my brain, run python tools/update.py, tell me what it brings and, with my OK, run it again with --hacer.
```

---

## If something doesn't work

| If this happens… | Try this |
|---|---|
| `/start` doesn't appear | You are in the folder above. Close and open Claude Code **inside** `my-brain` (Step 1c). If it still doesn't appear, type «use the start skill» |
| Claude doesn't read my rules | Same thing: open it inside `my-brain`, not in Documents |
| `/` doesn't show my Skills | Each one must be in `.claude/skills/<name>/SKILL.md` with `name` equal to the folder. `python tools/check_repo.py` tells you |
| Codex doesn't see the Skills | `python tools/sync_skills.py` copies them to `.agents/skills/` |
| It says it can't find `python` | Ask Claude: «install Python for me and explain what it is». Or from python.org (on Windows, check «Add python.exe to PATH»; on Mac, type `python3`) |
| The morning alert says «Missing: payments.csv» | Copy the templates to `private-clients/` with the names it shows (`start` does this, Step 3) |
| GitHub Desktop wants to upload a `.env` or `private-clients/` | Don't upload it. Check that `.gitignore` is still in the folder |
| I don't know what my assistant did | «Tell me what you did this week, in a short table» |

Apps change often: if a button has another name, look for the closest one. The important part of this folder (the manual, your context, your methods) still works.

---

© UDAMIA · License of use in `LICENSE.md`.
