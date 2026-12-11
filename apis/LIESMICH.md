# APIs: Ihr Assistent nutzt Claude, ChatGPT oder Gemini aus einem Programm

Dieser Ordner ist für den Fall, dass **ein Programm von Ihnen** KI braucht, ohne dass Sie im Chat sind (Kapitel 17 des Buches). Zum Chatten, für Claude Code oder für geplante Aufgaben **brauchen Sie ihn nicht**: Ihr Abo reicht.

## Was drin ist

| Datei | Was sie tut |
|---|---|
| `api_testen.py` | Speichert Ihren Schlüssel in der `.env`, ohne ihn anzuzeigen, und testet ihn mit einer winzigen Anfrage. Geht für Claude, OpenAI und Gemini |
| `zusammenfassen_und_benachrichtigen.py` | Die Übung von Anfang bis Ende: fasst eine Datei aus `arbeiten/` mit Claude über die API zusammen und schickt sie Ihnen per Telegram |

Beide nutzen nur, was bei Python dabei ist: Sie müssen nichts installieren. Auf dem Mac `python3` statt `python` tippen.

## Die kurze Anleitung

1. **Wählen Sie nur eine Firma,** die, die Sie schon nutzen.
2. **Erstellen Sie den Schlüssel** mit einem Namen, der sagt, wofür er ist, und mit Ablaufdatum:
   - Claude: **platform.claude.com > API keys > Create key**, und wählen Sie einen **Workspace** für den Schlüssel: den Ihres Programms oder **Default**. Ein Schlüssel ohne Workspace funktioniert nicht von selbst (wenn Sie schon so einen haben, füllen Sie `ANTHROPIC_WORKSPACE_ID` in der `.env` aus).
   - OpenAI: **platform.openai.com > API keys > Create new secret key** (Berechtigungen **Restricted**, wenn Sie wissen, was er nutzt).
   - Gemini: **aistudio.google.com > API keys > Create API key** und dann **Add restrictions > Restrict to Gemini API only**.
   Er wird **nur einmal** angezeigt: Kopieren Sie ihn sofort.
3. **Setzen Sie ein Ausgabenlimit, bevor Sie ihn nutzen:**
   - Claude: **Spend limits > Monthly spend limit > Set limit** (besser: ein eigener **Workspace** mit eigenem Limit und der Schlüssel in diesem Workspace erstellt).
   - OpenAI: **Limits > Spend > Edit spend limit** und **Enforce a hard limit** einschalten. Beim ersten Kauf **Use auto-reload** ausschalten.
   - Gemini: **Spend > Monthly spend cap > Edit spend cap**.
   Laden Sie das Mindestguthaben und lassen Sie das automatische Aufladen am Anfang aus.
4. **Speichern Sie ihn** aus dem Hauptordner:
   ```
   python apis/api_testen.py --einrichten claude
   ```
   (oder `openai` oder `gemini`). Es fragt danach, ohne ihn anzuzeigen, und speichert ihn in der `.env`.
5. **Testen Sie ihn:**
   ```
   python apis/api_testen.py --zeigen claude
   python apis/api_testen.py claude "Erkläre mir in einem Satz, was eine API ist"
   ```
6. **Prüfen Sie die Ausgaben** auf der Seite **Usage** in der Konsole dieser Firma.
7. **Die Übung von Anfang bis Ende** (sie braucht auch den Hinweis-Bot: `python telegram/benachrichtigen.py --einrichten`):
   ```
   python apis/zusammenfassen_und_benachrichtigen.py --zeigen arbeiten/montag.md
   python apis/zusammenfassen_und_benachrichtigen.py arbeiten/montag.md
   ```
8. **Vor jedem Push:** `python werkzeuge/repo_pruefen.py` muss ALLES IN ORDNUNG sagen.

## Die Regeln für einen Schlüssel

- **Nie** in einen Chat (auch nicht den von Claude Code), auf GitHub, in AGENTS.md, CLAUDE.md oder in eine Nachricht.
- **Nur in der `.env`** dieses Ordners, die nicht hochgeladen wird. Nicht als Variable für den ganzen Computer: So nutzt Claude Code weiter Ihr Abo.
- **Ein Schlüssel pro Zweck,** mit Ausgabenlimit und Ablaufdatum.
- **Wechseln Sie ihn** alle 3 Monate: den neuen erstellen, in der `.env` ändern, testen und erst dann den alten löschen.

## Wenn ein Schlüssel nach außen gelangt ist

1. Sofort in der Konsole abschalten oder löschen (Claude: **Disable** oder **Delete**; OpenAI: der Papierkorb; Google: in der Google-Cloud-Konsole deaktivieren).
2. Einen neuen erstellen und mit `--einrichten` speichern.
3. Die Ausgaben der letzten Tage prüfen.
4. Herausfinden, wo er gelandet ist. Wenn er auf GitHub war, reicht es nicht, die Datei zu löschen: Er bleibt im Verlauf. Der Schlüssel kommt zuerst.
5. Es in `entscheidungen/protokoll.md` festhalten.

## Eine neue API anbinden

Bitten Sie Ihren Assistenten so:

```
Ich möchte mein Gehirn mit der API von [Name der App] verbinden, um [was sie tun soll]. Lies zuerst die offizielle Dokumentation und erkläre mir in einfachen Worten, welche Berechtigungen sie braucht, was sie kostet, welche Grenzen sie hat und wie man sie abschaltet. Dann schlag den Plan vor und warte auf mein OK. Regeln: Das Programm kommt nach apis/, es liest den Schlüssel aus der .env unter dem Namen, den du mir sagst (frag mich nicht danach und lies die .env nicht), nur lesend, wenn das reicht, mit einer Option --zeigen, die zeigt, was es tun würde, ohne es zu tun, und nichts wird ohne mein OK gesendet, gelöscht oder bezahlt. Vor dem Commit führe werkzeuge/repo_pruefen.py aus.
```

**Google (Gmail, Kalender, Drive):** Der **Konnektor** Ihrer KI ist fast immer die bessere Wahl. Wenn ein eigenes Programm die Google-API braucht, sind die Dateien `credentials.json` und `token.json` Schlüssel: Die `.gitignore` hält sie schon von GitHub fern.
