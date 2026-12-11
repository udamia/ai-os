---
name: configurar-agentes
description: Mette al lavoro un agente della cartella agentes/ (preventivi senza risposta, appuntamenti di domani, recensioni, fatture da incassare, scadenze), con il suo giorno e la sua ora. Si usa soltanto quando scrivono il comando /configurar-agentes (in Codex, $configurar-agentes). Nominare gli agenti in una conversazione non la attiva.
disable-model-invocation: true
---

# I tuoi agenti

Un agente fa un'attività da solo, nel giorno che la persona sceglie, e le lascia il lavoro pronto da approvare.

1. Leggi `agentes/LEEME.md`, la sua professione e `contexto/sobre-mi.md` (cosa le pesa della giornata). Mostrale i tre che le servono di più, una riga ciascuno: cosa fa e cosa le lascia pronto. Più sotto, in una riga, gli altri per nome.
2. Con quello che dice, apri il suo file e completa le [parentesi quadre] con la sua scheda.
3. Se usa la sua e-mail o il suo calendario, prima va collegato (`/configurar-correo`).
4. Fai l'attività una volta adesso, con i suoi dati, e mostrale il risultato. Sistema quello che vuole.
5. Programmalo come dice il file, con il giorno e l'ora che sceglie (`tareas-programadas/LEEME.md` spiega dove). Nell'app di Claude: **Code > Scheduled > New task**.
6. Dille quando avrà il primo e dove lo trova.

Aggiungi `- [x] /configurar-agentes` in `contexto/mis-opciones.md`.
