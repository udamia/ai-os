---
name: transcribir-video
description: Turns a video or an audio (a recorded meeting, a voice note, a reference video, a testimonial) into text to summarize it, pull out the script or translate it. Use it when someone shares an audio or video file and asks «transcribe this», «what does it say?», «pull out the script», «summarize the meeting», «translate this video». It uses Whisper on your computer if it is installed; if not, it guides you to install it or to use the app's own transcription.
---

# Transcribe a video or an audio

The assistant does not listen to audio by itself: a speech recognition program turns it into text and then it works with the text.

## Step 1 · The file

- A file on your computer (`.mp4`, `.mov`, `.m4a`, `.mp3`, `.ogg`, `.wav`): give it the path.
- A WhatsApp voice note: export it to your phone or computer (share → save).
- A video from the internet: if it is yours or public, download it with `yt-dlp` (ask the assistant to install it: `pip install yt-dlp`); never with your social media login.
- A video call meeting: almost all apps (Meet, Zoom, Teams) already transcribe on their own; paste that transcript here and skip Step 2.

## Step 2 · Transcribe

**Option A · Whisper on your computer (free, private, installed only once):**

```
pip install faster-whisper
```

and the assistant writes `herramientas/transcribir.py` in your folder (20 lines: opens the file, picks the `small` or `medium` model, the language, and writes the text with timestamps). It reads audio and video directly. The first time it downloads the model (a few minutes).

- **Always the real language of the audio.** With another language, the program translates or gets confused.
- `small` is enough to know what it says; `medium` for a script that will be reused or if there is loud music or several voices (it is 3 times slower).
- Rough times: about 20 seconds per minute of audio with `small` on an ordinary computer.

**Option B · Without installing anything:** your phone's notes app or your computer's recorder often transcribe; so does the system's dictation. Paste the text.

**Option C · An online service:** it uploads the file to a third party; do not use it for meetings with customer data.

## Step 3 · Clean up before using

Speech recognition makes mistakes with names, brands and regional forms. Correct before showing:

- Proper names and brands (compare with what you know about the topic).
- Misheard or run-together words.
- Regional forms: in Spanish, Argentine voseo comes out without the accent («toca», «haces»); if the person uses voseo, it is «tocá», «hacés». The same text does not mix forms.
- What is not obvious is not guessed: it stays as it came out, with `[?]`.
- With timestamps, join segments cut in the middle of a sentence.
- Phrases the program makes up over music or silence («thanks for watching»): out.

## Step 4 · Work with the text

- **Meeting:** `resumen-de-reunion` → minutes with decisions and tasks (`plantillas/acta-de-reunion.md`).
- **Reference video:** `viralidad` (breakdown) or `guiones-y-copys` (template).
- **Translate:** first transcribe in the original language and clean it up; then translate the text. Never ask the program for the target language. Into Spanish, depending on the market: voseo, neutral tuteo or Spain Spanish; into English, US or UK.
- **Voice note with a request:** answer the request, do not show the whole transcript.

## Step 5 · Deliver

- Short (a one-minute video): the clean text, directly.
- Long (more than a page): to `trabajos/transcripciones/YYYY-MM-DD-<tema>.txt`, and in the chat the conclusion and the first lines.
- If the audio contains customer data (a meeting with names and amounts): the file goes to `clientes-privado/` and is not sent by Telegram or email.
