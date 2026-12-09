# API: il tuo assistente che usa Claude, ChatGPT o Gemini da un programma

Questa cartella serve quando **un tuo programma** ha bisogno dell'IA senza che tu sia nella chat (capitolo 17 del libro). Per chattare, usare Claude Code o programmare attività, **non ti serve**: basta il tuo piano.

## Cosa c'è dentro

| File | Cosa fa |
|---|---|
| `probar_api.py` | Salva la tua chiave nel `.env` senza mostrarla e la prova con una richiesta piccolissima. Funziona con Claude, OpenAI e Gemini |
| `resumir_y_avisar.py` | L'esercizio completo: riassume un file di `trabajos/` con Claude tramite l'API e te lo manda su Telegram |

Tutti e due usano solo quello che viene con Python: non devi installare niente. Su Mac, scrivi `python3` invece di `python`.

## Il passo dopo passo breve

1. **Scegli una sola azienda,** quella che usi già.
2. **Crea la chiave** con un nome che dica a cosa serve e con una data di scadenza:
   - Claude: **platform.claude.com > API keys > Create key**, e scegli un **Workspace** per la chiave: quello del tuo programma o **Default**. Una chiave senza workspace da sola non funziona (se ne hai già una così, compila `ANTHROPIC_WORKSPACE_ID` nel `.env`).
   - OpenAI: **platform.openai.com > API keys > Create new secret key** (permessi **Restricted** se sai cosa usa).
   - Gemini: **aistudio.google.com > API keys > Create API key**, e poi **Add restrictions > Restrict to Gemini API only**.
   Si mostra **una volta sola**: copiala in quel momento.
3. **Metti un limite di spesa prima di usarla:**
   - Claude: **Spend limits > Monthly spend limit > Set limit** (meglio: un **Workspace** a parte con il suo limite, e la chiave creata in quel workspace).
   - OpenAI: **Limits > Spend > Edit spend limit** e attiva **Enforce a hard limit**. Al primo acquisto, disattiva **Use auto-reload**.
   - Gemini: **Spend > Monthly spend cap > Edit spend cap**.
   Carica il credito minimo e all'inizio lascia spenta la ricarica automatica.
4. **Salvala** dalla cartella principale:
   ```
   python apis/probar_api.py --configurar claude
   ```
   (oppure `openai`, oppure `gemini`). Te la chiede senza mostrarla e la salva nel `.env`.
5. **Provala:**
   ```
   python apis/probar_api.py --ver claude
   python apis/probar_api.py claude "Dimmi in una frase cos'è un'API"
   ```
6. **Controlla la spesa** nella pagina **Usage** della console di quell'azienda.
7. **L'esercizio completo** (serve anche il bot degli avvisi: `python telegram/avisar.py --configurar`):
   ```
   python apis/resumir_y_avisar.py --ver trabajos/lunes.md
   python apis/resumir_y_avisar.py trabajos/lunes.md
   ```
8. **Prima di ogni push:** `python herramientas/revisar_repo.py` deve dire TUTTO OK.

## Le regole di una chiave

- **Mai** in una chat (neanche in quella di Claude Code), su GitHub, in AGENTS.md, CLAUDE.md o in un messaggio.
- **Solo nel `.env`** di questa cartella, che non si carica. Non come variabile di tutto il computer: così Claude Code continua a usare il tuo piano.
- **Una chiave per ogni uso,** con limite di spesa e data di scadenza.
- **Cambiala** ogni 3 mesi: crei quella nuova, la cambi nel `.env`, la provi e solo dopo cancelli quella vecchia.

## Se una chiave è finita in giro

1. Disattivala o cancellala subito dalla console (Claude: **Disable** o **Delete**; OpenAI: il cestino; Google: disattivala nella console di Google Cloud).
2. Creane un'altra e salvala con `--configurar`.
3. Controlla la spesa degli ultimi giorni.
4. Cerca dove è finita. Se era su GitHub, cancellare il file non basta: resta nella cronologia. Prima viene la chiave.
5. Annotalo in `decisiones/registro.md`.

## Collegare una nuova API

Chiedilo al tuo assistente così:

```
Voglio collegare il mio cervello all'API di [nome dell'app] per [cosa vuoi che faccia]. Prima leggi la documentazione ufficiale e spiegami con parole semplici quali permessi chiede, quanto costa, che limiti ha e come si spegne. Poi proponimi il piano e aspetta il mio OK. Regole: il programma va in apis/, legge la chiave dal .env con il nome che mi dici tu (non chiedermela e non leggere il .env), solo lettura se basta, con un'opzione --ver che mostra cosa farebbe senza farlo, e non si invia, cancella o paga niente senza il mio OK. Prima del commit, esegui herramientas/revisar_repo.py.
```

**Google (Gmail, Calendar, Drive):** il **connettore** della tua IA è quasi sempre la scelta migliore. Se un tuo programma ha bisogno dell'API di Google, i file `credentials.json` e `token.json` sono chiavi: il `.gitignore` li tiene già fuori da GitHub.
