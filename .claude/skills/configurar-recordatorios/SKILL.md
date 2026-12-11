---
name: configurar-recordatorios
description: Inserisce i promemoria di pagamenti, telefonate e scadenze, perché escano nell'avviso del mattino o nel calendario del telefono. Si usa soltanto quando scrivono il comando /configurar-recordatorios (in Codex, $configurar-recordatorios).
disable-model-invocation: true
---

# I tuoi promemoria

1. Chiedi, una alla volta: «Quali pagamenti hai tutti i mesi e in che giorno?», «Chi devi chiamare in questi giorni?», «Cosa ti scade quest'anno? (assicurazione, patente, contratto, tasse)». Se li hai già nella cartella, mostrali invece di chiedere.
2. Inserisci ognuno (su Mac, `python3`):
   ```
   python herramientas/recordatorios.py agregar "Pagare l'affitto" 2026-03-10 --repite mes --antes 2
   python herramientas/recordatorios.py agregar "Chiamare Marta" 2026-03-12 --hora 15:00
   ```
   Restano in `clientes-privado/recordatorios.csv`, che è solo suo e si apre con Excel.
3. Mostrale l'elenco (`python herramientas/recordatorios.py todos`) ed esegui `python herramientas/aviso_manana.py`: lì li vede come li vedrà ogni mattina.
4. Come le arrivano:
   - **Ogni mattina, con l'avviso:** `tareas-programadas/aviso-de-la-manana.md` lo rende automatico. Con `/configurar-telegram`, arriva sul telefono.
   - **A un'ora precisa:** se ha Google Calendar collegato (`/configurar-correo`), con il suo OK crea l'evento con la sveglia. Il telefono la avvisa anche a computer spento.

Da quel giorno basta dirlo: «ricordami il 10 di pagare l'affitto», «l'ho già pagato».
