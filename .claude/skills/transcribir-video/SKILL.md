---
name: transcribir-video
description: Trasforma un video o un audio (una riunione registrata, un vocale, un video di riferimento, una testimonianza) in testo per riassumerlo, tirarne fuori il copione o tradurlo. Usala quando qualcuno condivide un file audio o video e chiede «trascrivi questo», «cosa dice?», «tira fuori il copione», «riassumi la riunione», «traduci questo video». Usa Whisper sul tuo computer se è installato; se no, ti guida a installarlo o a usare la trascrizione dell'app stessa.
---

# Trascrivere un video o un audio

L'assistente da solo non ascolta l'audio: un programma di riconoscimento vocale lo trasforma in testo e poi lavora con il testo.

## Passo 1 · Il file

- Un file sul tuo computer (`.mp4`, `.mov`, `.m4a`, `.mp3`, `.ogg`, `.wav`): dagli il percorso.
- Un vocale di WhatsApp: esportalo sul telefono o sul computer (condividi → salva).
- Un video di internet: se è tuo o pubblico, scaricalo con `yt-dlp` (chiedi all'assistente di installarlo: `pip install yt-dlp`); mai con l'accesso ai tuoi social.
- Una riunione in videochiamata: quasi tutte le app (Meet, Zoom, Teams) trascrivono già da sole; incolla qui quella trascrizione e salta il Passo 2.

## Passo 2 · Trascrivere

**Opzione A · Whisper sul tuo computer (gratis, privato, si installa una volta sola):**

```
pip install faster-whisper
```

e l'assistente scrive `herramientas/transcribir.py` nella tua cartella (20 righe: apre il file, sceglie il modello `small` o `medium`, la lingua, e scrive il testo con i tempi). Legge direttamente audio e video. La prima volta scarica il modello (qualche minuto).

- **Sempre la lingua vera dell'audio.** Con un'altra lingua, il programma traduce o si confonde.
- `small` basta per sapere cosa dice; `medium` per un copione che si riutilizzerà o se c'è musica forte o più voci (è 3 volte più lento).
- Tempi indicativi: circa 20 secondi per minuto di audio con `small` su un computer normale.

**Opzione B · Senza installare niente:** l'app delle note del telefono o il registratore del computer spesso trascrivono; anche la dettatura del sistema. Incolla il testo.

**Opzione C · Un servizio online:** carica il file presso terzi; non usarlo per riunioni con dati dei clienti.

## Passo 3 · Ripulire prima di usare

Il riconoscimento vocale sbaglia con nomi, marchi e forme regionali. Correggi prima di mostrare:

- Nomi propri e marchi (confronta con quello che sai del tema).
- Parole capite male o attaccate.
- Forme regionali e dialetto: se la persona parla con espressioni della sua zona, si scrivono come le dice; lo stesso testo non mescola forme.
- Quello che non è ovvio non si indovina: resta com'è uscito, con `[?]`.
- Con i tempi, unisci i segmenti tagliati a metà frase.
- Frasi che il programma inventa sopra musica o silenzio («grazie per la visione»): fuori.

## Passo 4 · Lavorare con il testo

- **Riunione:** `resumen-de-reunion` → verbale con decisioni e attività (`plantillas/acta-de-reunion.md`).
- **Video di riferimento:** `viralidad` (smontaggio) o `guiones-y-copys` (modello).
- **Tradurre:** prima si trascrive nella lingua originale e si ripulisce; poi si traduce il testo. Mai chiedere al programma la lingua di destinazione. In italiano, con il registro della scheda (tu o Lei); in inglese, americano o britannico.
- **Vocale con una richiesta:** rispondi alla richiesta, non mostrare tutta la trascrizione.

## Passo 5 · Consegnare

- Breve (un video di un minuto): il testo pulito, direttamente.
- Lungo (più di una pagina): in `trabajos/transcripciones/AAAA-MM-GG-<tema>.txt`, e nella chat la conclusione e le prime righe.
- Se l'audio contiene dati di clienti (una riunione con nomi e importi): il file va in `clientes-privado/` e non si manda via Telegram o e-mail.
