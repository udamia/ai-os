---
name: viralidad
description: Finds viral videos on a topic, breaks them down (hook from 0 to 2 seconds, structure, pace, on-screen text, sound, ending and why it took off) and builds the replica shot by shot with your own material, to publish without paying. Use it when someone says «make it go viral», «find viral videos about X», «what format is working», «why did this take off», «break down this video», «replicate this viral video», and before any video for social media. Afterwards it measures what was published and what was learned goes back into the list of patterns.
---

# Virality: radar, breakdown and replica

**A video does not go viral because of its topic: it goes viral because it makes people do something** (watch it to the end, watch it again, save it, send it to someone, comment). This Skill finds the ones that managed it in your topic, breaks them down to understand why, and builds yours with the same template and your material. Someone else's video is never copied: the structure is.

## 1 · The request

| They ask | You do |
|---|---|
| «find viral videos about X», «what format is working» | Radar (§2), sheets (§3) and patterns (§4) |
| a link and «why did it take off», «break it down» | Breakdown of that video (§3) |
| «make it go viral», «replicate this one» | Shot-by-shot replica (§5) |
| «how did what we posted do» | Measurement (§6) |
| any new video for social media | First the template: a viral video with its sheet. No template, no production |

Before starting, in `trabajos/virales/<fecha>-<tema>/00-pedido.md`: the account where it will be posted, topic and languages (yours plus English; formats without voice travel), what for (organic, ads), period (last 12 months; anything older is a «classic»: a template, not a trend).

## 2 · Radar: finding the viral videos

**The golden rule: sort by how many times the account's median it got, not by views.** A video with 400,000 views on an account that usually gets 20,000 (20 times) says more than one with 2 million on an account that always gets 2 million. That is how you find the viral videos of people who teach to camera, which get buried in the general ranking.

**What counts as viral:** 10 times the account's median or more, in the last 12 months (from 5 to 10, «on the rise»). In huge niches the floor goes up to 1 million; in small niches the 10x rule applies.

**How to search without coding:**
- **YouTube Shorts:** in the search bar, the topic + «for beginners», «mistakes», «why», «before and after», «pov»; filter by «most viewed» this year. Then go into each channel that shows up twice and look at its Shorts tab: there you can see the median by eye and the ones that beat it by a lot.
- **Instagram Reels:** the accounts on the topic that already showed up on YouTube or TikTok (almost everyone posts on all three). On the profile, the reels with the most views icon.
- **TikTok:** search the topic and filter by «most liked» in the last month; look at the profiles.
- **Technique hashtags** work better than country ones («#pruning» more than «#gardeninguk»). Try other languages: formats without voice travel.
- **If you have tools:** `yt-dlp` downloads metadata and public videos (ask your assistant to install it and use it); never with your personal account or a login.

During the radar, nothing is ever commented on, posted or downloaded from your own account. What is downloaded goes to `ref/` and **is only for analysis: it is never re-uploaded**.

## 3 · Breakdown: the sheet for each viral video

1. Watch it three times: once straight through, once with the sound off, once frame by frame in the first 3 seconds.
2. Transcribe it (`transcribir-video`) if it has a voice; if not, the text is read from the frames.
3. The sheet, in `informe.md`, grouped by format:

```
### <n> · <account> · «<title>»
- Link · platform · date · language · followers
- Views · times the median · likes · comments (saves and shares if visible)
- Length · number of shots (one every X s)
- Format: <from the list below>
- Hook 0-2 s: what is seen · on-screen text «…» · spoken «…»
- Structure: 1 … (0-2 s) · 2 … · 3 … (with seconds)
- On-screen text: fixed headline, subtitles (words at a time, color, position)
- Sound: voice (who, tone), music, real sound
- Ending: the payoff and the call (question, «comment X», follow)
- Why it took off: one line
- Axes: which bias it touches · which emotion · what it says and how · what it conveys · which behavior it triggers (retention, rewatch, save, share, comment)
- To replicate: structure, pace, type of hook, sound
- Not to replicate: their material, their music, their text, anything untrue
```

**Formats to classify:** person teaching to camera · teacher with a story and a moral · selfie with an opinion · reply to a comment · trivia narrator · detective or rescue · before and after · process with a reveal · step by step with labels · hands without voice (ASMR) · short loop · POV · timelapse · rounds («beginner vs. veteran») · list or top N · carousel of tricks · single slide with a fact · micro-drama · split screen · screen tutorial · curious news.

**Discarded (and say why):** AI-made content that shows something impossible as real, content that teaches something your field advises against, content off the topic, memes.

## 4 · Patterns (living list)

The ones that repeat in viral videos on almost any topic. Each one is marked «seen elsewhere» until one of yours confirms it.

- **The result in frame 0:** the finished thing is shown before explaining anything; the video is «how it got there».
- **The real reason behind something everyone sees:** «why do Japanese gardeners do this?».
- **90% do it wrong:** with the mistake in view, without mocking anyone.
- **Rounds:** beginner vs. expert, 3 levels, before and after in 3 stages.
- **The red arrow in the first second:** pointing at the detail people need to look at.
- **Craft done well even when nobody is watching:** hands, tool, silence, satisfaction.
- **Detective with a fix:** something is wrong, the cause is found, it gets fixed on camera.
- **A question the video answers early** (not at the end: people leave).
- **A line made for sharing:** it ends with something someone would send to someone else («send this to the friend who overwaters»).
- **Emotional content with a real story or craft works; a loose concept does not.**
- **AI-made content:** if it is a character, say so (the platform's AI label); realism with imperfect details; natural voice, never robotic.

What almost never works: starting with a logo or an introduction, «stop scrolling», talking for 10 seconds before showing something, loud music over long text.

## 5 · Shot-by-shot replica

1. **Choose the template** that has a sheet, of the same format and preferably the same topic. Say which one and why.
2. **Shot-by-shot table:** second · what is seen in the template · what is seen in yours (with your material) · on-screen text · what is said · sound. Same length for each shot, same cutting pace.
3. **Your material:** your own photos and videos, of your work, of your place; real screenshots if you are teaching something on screen; generated images only if they are clearly illustrative and you say so. No generic stock images: it shows.
4. **Script with `guiones-y-copys`** (a single register, no price, nothing made up).
5. **Subtitles** always (most people watch without sound), above the lower third, 3 to 5 words at a time.
6. **Before publishing:** the `auditor-de-contenido` scores it with the bar from `contenido-organico`. It only goes out if it reaches it.
7. The owner publishes (or the scheduling tool they use), never this Skill.

## 6 · Measure

- At 24 h and 72 h: views, times the median of **your** account, % who watched it to the end, saves, shares, comments. The 72 h one decides.
- **The bar is your own median** from the previous month, not the template's numbers.
- What reached 3 times the median becomes your own template; what stayed below 0.5 is noted with the likely reason and is not repeated the same way.
- Each measurement goes back to §4: a confirmed pattern is marked ✅ with the data.

## Rules

- Never re-upload or cut someone else's video. The format is copied, never the material, copyrighted music or text.
- Nothing that teaches something your profession advises against, and no health or money promises.
- No customer names or faces without permission.
- Anything AI-generated, disclosed.
