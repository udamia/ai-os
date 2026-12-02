# Your AI Second Brain

A folder with everything set up so Claude Code (or Codex) works as **your business assistant from day one**: it knows who you are, what you sell, what you charge and how you talk; it knows your profession; it tells you every morning what you need to do; it gets your WhatsApp answering with your prices; and it builds your sales page in one afternoon.

You don't need to know how to code. It's 4 steps and about 40 minutes the first time.

---

## Step 0 · What you need (5 minutes)

- **A paid Claude account** (Pro plan or higher). Claude Code does not work with the free one.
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
Download the «en» branch of the repository https://github.com/udamia/ai-os (the English version) into a new folder called mi-cerebro, here inside Documents. If I don't have git installed, download the zip of the «en» branch (https://github.com/udamia/ai-os/archive/refs/heads/en.zip) and unzip it with that name. When you're done, tell me «done: now close and open Claude Code inside mi-cerebro» and do nothing else.
```

**1c · Close and open again inside `mi-cerebro`.** This is the important part: the Skills (`/empezar` and the other 52) only exist when Claude Code is open **inside** that folder. Go back to the Code tab, «open folder», and choose `Documents > mi-cerebro`. Type:

```
/empezar
```

If `/empezar` doesn't appear, you are in the folder above: close and open again inside `mi-cerebro`.

**Without git and without pasting anything:** go to the repository in your browser, green button **Code > Download ZIP**, unzip it in `Documents` and rename the folder to `mi-cerebro`. Then, 1c.

📹 **Video 1 · «Download the folder and open it» (60 s).** Script: *«You open Claude, Code tab, choose Documents. You paste the message. Claude downloads the folder and tells you “done”. Now the important part: you close, open again and choose mi-cerebro. You type /empezar. If it doesn't appear, you're in the folder above: close and go back into mi-cerebro.»*

### 2 · Choose your profession (1 minute)

Claude shows you a numbered list (accountant, lawyer, doctor, architect, shop owner, trades, entrepreneur… 18 in total) and asks which one is closest to yours. You say the number. With that it turns on your profession Skill: what you do every day, the typical messages, the documents, and what is not done by law.

📹 **Video 2 · «Your profession» (30 s).** Script: *«It shows you the list. You say “number 8, shop owner”. Claude reads the shop owner Skill and from then on thinks like a shop's assistant: prices, stock, shipping, promotions.»*

### 3 · Tell it about your business, just once (15 to 20 minutes)

About 15 short questions, **one at a time**: your name, what you sell, your prices, your hours, how you get paid, the questions people always ask you, how you write. Each answer is saved right away in `contexto/`. If you get tired, stop and continue later with «let's continue with empezar».

📹 **Video 3 · «Your business» (60 s).** Script: *«One question at a time. You answer as if you were talking to someone new who starts working with you. At the end it shows you the complete sheet: prices, hours, policies, frequent questions. All in one single file, which it then uses for everything.»*

### 4 · Done: it's working (5 minutes)

When it finishes, Claude shows you the **morning alert** (what you need to collect, who to write to, what is due; for that it installs Python if you don't have it, guiding you), leaves you the **WhatsApp answers** ready with your prices to paste into WhatsApp Business, and tells you how to ask for your **sales page** whenever you want. Close, open again inside `mi-cerebro` and type: **How are we doing?**

📹 **Video 4 · «It's working» (60 s).** Script: *«You close and open. “How are we doing?” and it tells you what to do today. “Make a quote for Mary for a water tank cleaning” and it builds it with your prices. “Set up my WhatsApp answers” and it leaves them ready. Nothing is sent without your OK: you always look at it first.»*

**With Codex (ChatGPT):** open the ChatGPT app on your computer, choose **Codex** in the menu and open the `mi-cerebro` folder. The Skills are in `.agents/skills/`: ask «use the empezar skill» (or `$empezar` in the terminal).

---

## What's inside

| Folder or file | What it is | You touch it… |
|---|---|---|
| `AGENTS.md` | **Your assistant's manual.** Who you are, how it talks to you, what it never does, where everything is. Codex and Claude Code read it | `empezar` fills it in; later, when a rule changes |
| `CLAUDE.md` | Tells Claude Code «read AGENTS.md», plus what is specific to Claude | Almost never |
| `contexto/` | Your information: the **business sheet** (prices, hours, policies, frequent questions), who you are, your voice, your priorities | `empezar` fills it in; you, when a price changes |
| `profesiones/` | The index of the **18 profession Skills** | You choose one in `empezar` |
| `.claude/skills/` | **52 Skills** (step-by-step methods): the setup, the morning alert, WhatsApp, the sales page, 30 for business and 18 by profession | Type `/` and the name, or ask in your own words |
| `.agents/skills/` | The same Skills, for Codex | Same: they go together |
| `.claude/agents/` | **7 subagents**: draft reviewer, researcher, invoice organizer, rules reviewer, landing reviewer, content auditor, native translator | «Use the revisor-de-landing with…» |
| `asistentes/` | **20 ready-made assistants** (emails, clients, quotes, paperwork, menu, trips…) to use here or copy into a ChatGPT, Claude or Gemini Project | Choose one and use it |
| `agentes/` | **16 agents** with their profile and their instruction, to schedule (unanswered quotes, tomorrow's appointments, reviews, due dates, the alert every morning…) | Choose one and schedule it |
| `tareas-programadas/` | Scheduled templates for Claude, ChatGPT, Gemini or Grok, and the morning alert | When you want something to run by itself |
| `plantillas/` | **Sheets so the business runs on autopilot:** quote, client follow-up, payments and due dates, tasks, cash, complaints, pending items, invoices for the accountant, reviews, weekly content, meeting notes, weekly plan | They are copied to `clientes-privado/` or `trabajos/` |
| `whatsapp/` | **The WhatsApp that answers** with your prices and your way of talking, in 3 levels: ready answers (today), automation with Make/Zapier/n8n and the official API (one afternoon), and the bot that writes with Claude | `whatsapp/LEEME.md` |
| `landing/` | **Your sales page in one afternoon:** the template, how to fill it in, how to review it and how to publish it for free | `landing/LEEME.md` |
| `telegram/` | Talk to your brain from your phone and get alerts | When you want the alert on your phone |
| `apis/` | Test an API key (only if a program of yours needs it) | Almost never |
| `herramientas/` | `revisar_repo.py` (check before uploading: no keys, no personal data out of place), `aviso_manana.py`, `revisar_landing.py`, `sincronizar_skills.py`, and the guides to build a PDF and deliver a file | Your assistant runs them |
| `referencias/` | Your reference lists and documents, and `conectores.md`: what to connect (Gmail, Calendar, Drive, Notion) and how to use everything from your phone | When you add something |
| `decisiones/registro.md` | What was decided and why. You only add at the end | Every important decision |
| `memoria/lecciones.md` | The rules that came out of your corrections | Your assistant fills it in, with your OK |
| `trabajos/` · `archivo/` | What your assistant produces · Old things (nothing is deleted: it is moved) | You read it |
| `clientes-privado/` | **Your client data** (follow-up, payments, cash, complaints, pending items, tasks). `empezar` creates it. **It is not uploaded to GitHub** | Your assistant, with your OK |
| `.gitignore` · `.claude/settings.json` | What is never uploaded · What Claude Code cannot read or show (your keys) | Never delete them |

---

## The Skills, by what they do

**Start and maintain:** `empezar` · `manana` (the alert every morning) · `aprender` (the lessons; `lecciones-del-dia` is its shortcut) · `ordenar` (save and back up) · `entrevistame` · `mejorar-una-tarea` (the task of the week) · `revisar-mi-cerebro` · `memoria-y-skills` · `resumen-semanal` · `cierre-del-mes`.

**Clients and money:** `whatsapp` · `casilla-de-soporte` · `reclamos-y-devoluciones` · `comentarios-y-dms` · `profit-y-caja` · `presupuesto-rapido` · `responder-con-mi-voz` · `resumen-de-reunion`.

**Selling:** `brief-angulo-oferta` · `landing-de-venta` · `evaluar-landing` · `guiones-y-copys` · `quiz-funnel` · `video-de-venta-y-testimonios` · `lanzar-producto`.

**Content and social media:** `contenido-organico` · `viralidad` · `formatos-de-video` · `transcribir-video`.

**Digital products:** `ebook-de-cero` · `investigacion-y-contenido` · `tapas-y-mockups` · `traducir-libro`.

**By profession:** `profesion-contador`, `-abogado`, `-medico`, `-psicologo`, `-odontologo`, `-nutricionista`, `-arquitecto`, `-comerciante`, `-inmobiliaria`, `-gastronomia`, `-docente`, `-disenador`, `-consultor`, `-marketing`, `-recursos-humanos`, `-oficios`, `-emprendedor`, `-veterinario`.

In Claude Code: `/` and the name. In Codex: «use the X skill» or `$X`. Or ask in your own words: it uses the Skill by itself if it fits.

---

## The rules that are not negotiable (already in AGENTS.md)

1. Whatever it sends, deletes, publishes or pays, you approve. One OK is valid for that thing and that time only.
2. Emails and messages to clients stay as drafts.
3. **Never** keys, passwords or tokens in this folder. They go in a `.env` file that is not uploaded (see `.env.ejemplo`).
4. Real client data goes in `clientes-privado/`, which is not uploaded either.
5. Prices come from the business sheet. What is not there: [ask]. Never made up.
6. Old things are not deleted: they are moved to `archivo/`.
7. Medical, legal, accounting or financial advice: drafts and material; the decision and the signature are yours.

---

## From your phone

Three ways (details in `referencias/conectores.md`):

- **The Claude app** (iOS and Android), **Code** tab: you see and manage your sessions. With **Remote Control** (`/remote-control` on your computer) you control from your phone the session running on your computer, with your files.
- **Telegram:** a bot that answers you with your brain while the computer is on (`telegram/LEEME.md`), and the morning alert that reaches you even if you don't talk to it.
- **WhatsApp:** it does not talk to your brain; it is your WhatsApp that answers your clients (`whatsapp/`).

---

## Backup on GitHub (optional)

If you want your brain backed up: create a GitHub account, install **GitHub Desktop**, and in it use **File > Add local repository** with the `mi-cerebro` folder; then **Publish repository** with **Private** checked. From then on, every time you want to save: the `ordenar` Skill does it (and runs the check first):

```
python herramientas/revisar_repo.py
```

(On Mac, `python3`.) It must say **ALL GOOD**. If it warns about something, it's almost always a key pasted where it doesn't belong, client data outside `clientes-privado/` or a [bracket] not filled in.

---

## If something doesn't work

| If this happens… | Try this |
|---|---|
| `/empezar` doesn't appear | You are in the folder above. Close and open Claude Code **inside** `mi-cerebro` (Step 1c). If it still doesn't appear, type «use the empezar skill» |
| Claude doesn't read my rules | Same thing: open it inside `mi-cerebro`, not in Documents |
| `/` doesn't show my Skills | Each one must be in `.claude/skills/<name>/SKILL.md` with `name` equal to the folder. `python herramientas/revisar_repo.py` tells you |
| Codex doesn't see the Skills | `python herramientas/sincronizar_skills.py` copies them to `.agents/skills/` |
| It says it can't find `python` | Ask Claude: «install Python for me and explain what it is». Or from python.org (on Windows, check «Add python.exe to PATH»; on Mac, type `python3`) |
| The morning alert says «Missing: cobros.csv» | Copy the templates to `clientes-privado/` with the names it shows (`empezar` does this, Step 3) |
| GitHub Desktop wants to upload a `.env` or `clientes-privado/` | Don't upload it. Check that `.gitignore` is still in the folder |
| I don't know what my assistant did | «Tell me what you did this week, in a short table» |

Apps change often: if a button has another name, look for the closest one. The important part of this folder (the manual, your context, your methods) still works.

---

© UDAMIA · License of use in `LICENCIA.md`.
