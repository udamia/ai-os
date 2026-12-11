---
name: configurar-experto
description: Apre questa stessa cartella in VS Code con Claude Code, per portare avanti più lavori insieme in schede diverse. Si usa soltanto quando scrivono il comando /configurar-experto (in Codex, $configurar-experto).
disable-model-invocation: true
---

# Modalità esperto

La stessa cartella, in una schermata con i file a sinistra e più conversazioni insieme. Tutto quello che ha già preparato resta uguale.

1. Che installi **Visual Studio Code**, gratis, da https://code.visualstudio.com
2. **File > Open Folder** > `mi-cerebro`. Che confermi che si fida della cartella.
3. Estensioni (l'icona con i quadratini) > cercare **Claude Code**, quella di Anthropic > **Install**. Accedere con il suo account di Claude.
4. Aprire la chat: `Ctrl+Shift+P` (su Mac, `Cmd+Shift+P`) > **Claude Code: Open in New Tab**. Scrivere «Come andiamo?»: risponde il suo stesso assistente.
5. **Più attività insieme:** un'altra scheda con lo stesso comando. Provalo: in una, un preventivo; nell'altra, i post della settimana. L'abitudine che funziona meglio è un lavoro per scheda, su file diversi.
6. **Vedere cosa è cambiato:** ogni modifica si mostra prima e dopo, con accetta o rifiuta.
7. **Attività con giorno e ora:** dall'app di Claude, in **Code > Scheduled**, su questa stessa cartella (`tareas-programadas/LEEME.md`).
8. **Insegnargli qualcosa di tuo:** Skill `memoria-y-skills`, per trasformare una sua attività in un comando con la barra.

Guida ufficiale: https://code.claude.com/docs/en/vs-code

Aggiungi `- [x] /configurar-experto` in `contexto/mis-opciones.md`.
