---
name: configurar-instagram
description: Collega l'account professionale di Instagram con l'API ufficiale di Meta e pubblica foto, caroselli e reel dopo aver mostrato come vengono, con il calendario della settimana. Insegna anche il percorso senza collegare niente, con Meta Business Suite. Si usa soltanto quando scrivono il comando /configurar-instagram (in Codex, $configurar-instagram). Nominare Instagram in una conversazione non la attiva.
disable-model-invocation: true
---

# Il tuo Instagram, con il tuo assistente

Alla fine, la persona dice «pubblica la foto del lavoro di oggi», vede come viene e, con il suo sì, esce sul suo account.

**Come lavori:** un passo per messaggio, aspettando il suo «fatto». Inizia da `python instagram/publicar.py --revisar` (su Mac, `python3`): se è già collegato, vai direttamente a «Pubblicare».

Raccontale in una riga ogni percorso e prosegui con quello che ti dice:
- **Con Meta Business Suite:** tu prepari il post e lei lo carica o lo lascia con giorno e ora. Pochi minuti.
- **Collegato:** tu lo prepari, glielo mostri e, con il suo sì, lo pubblichi. Mezz'ora o poco più, una volta sola.

## Con Meta Business Suite

1. Sul computer, che entri in https://business.facebook.com con l'account di Facebook o Instagram della sua attività.
2. Tu lasci le foto e il testo in `trabajos/instagram/`, pronti da copiare (Skill `contenido-organico`).
3. **Planner > Crea post**: sceglie Instagram, carica le foto, incolla il testo e sceglie **Pubblica** o **Programma** con giorno e ora.

## Collegato

### Passo 1 · Il suo account
In Instagram: **Impostazioni > Tipo di account e strumenti > Passa a un account professionale** (Azienda o Creator, è gratis). E che l'account sia **pubblico**.

### Passo 2 · La sua applicazione di Meta
Se non ce l'ha, segui `/configurar-meta` con la parte di Instagram e torna qui. Per pubblicare sul proprio account basta quell'applicazione, senza passare dalla revisione di Meta.

### Passo 3 · La chiave
1. In https://developers.facebook.com/apps, la sua applicazione > **Instagram > API setup with Instagram login** > **Generate token** accanto al suo account > accede > accetta i permessi > copia la chiave.
2. Esegui `python instagram/publicar.py --abrir-llave`: si apre una finestra, la incolla e preme Invio. Resta salvata sul suo computer, solo per lei. Da lì si rinnova da sola ogni volta che pubblica; se passano due mesi senza pubblicare, ne genera un'altra con questo stesso passo.
3. `python instagram/publicar.py --revisar` mostra il nome del suo account.

Se la chiave compare nella chat, che ne generi un'altra: così quella valida ce l'ha soltanto lei.

## Pubblicare (sempre in quest'ordine)

1. Prepara il testo con la Skill `contenido-organico`, con la voce della scheda, e salvalo in `trabajos/instagram/texto.txt`.
2. Le foto: prima le sue. Verticali da 1080 × 1350 o quadrate da 1080 × 1080. Se un'immagine o un video è stato fatto con l'IA, aggiungi `--ia`: Instagram lo mostra nel post.
3. `python instagram/publicar.py preparar <foto o più foto o video> --texto trabajos/instagram/texto.txt`. Si apre l'anteprima.
4. Chiedi: «Lo pubblico così?». Se cambia qualcosa, correggi e prepari di nuovo.
5. **Solo con un sì a quell'anteprima:** `python instagram/publicar.py publicar "<cartella>" --ok <codice>`. Un sì vale per quel post. Se qualcosa è cambiato dopo, il programma chiede di guardarla di nuovo.
6. Passale il link. La prima volta, che apra il suo profilo da un altro telefono e lo veda pubblicato.

Per la prima volta, `ensayar "<cartella>"` manda tutto a Instagram e si ferma proprio prima di pubblicare.

## Il calendario della settimana

«Prepara i contenuti della settimana»: la Skill `contenido-organico` compila `plantillas/contenido-semanal.md` in `trabajos/contenido/`. Ogni giorno, l'avviso del mattino può portare il post del giorno: glielo mostri e, con il suo sì, esce. Quello che è pubblicato resta in `trabajos/instagram/registro.csv`.

## Messaggi e commenti

Le risposte le prepara la Skill `comentarios-y-dms`. Perché Instagram e Messenger rispondano da soli a un primo messaggio: **Meta Business Suite > Posta > Automazioni** (guida ufficiale: https://www.facebook.com/business/help/318238182723007).

Guida ufficiale per pubblicare: https://developers.facebook.com/documentation/instagram-platform/content-publishing
