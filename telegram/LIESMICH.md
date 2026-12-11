# Telegram: mit Ihrem Gehirn vom Handy aus sprechen

Um es mit Ihrem Assistenten an der Seite zu machen, einen Schritt nach dem anderen, schreiben Sie `/einrichten-telegram`.

Es gibt zwei Wege. Beginnen Sie mit dem ersten.

| | Wofür | Was es braucht |
|---|---|---|
| **1 · Der Kanal von Claude Code** | Sie schreiben dem Bot, und Ihr Gehirn antwortet, mit Ihren Dateien und Ihren Regeln | Ein bezahltes Claude-Abo, Claude Code mit dem Kanal geöffnet und der Computer an |
| **2 · Der Hinweis** (`benachrichtigen.py`) | Eine geplante Aufgabe schickt Ihnen eine Nachricht, wenn sie fertig ist: «Zusammenfassung fertig» | Python auf Ihrem Computer und **ein zweiter Bot**, nur für Hinweise, mit seinem Token in Ihrer `.env` |

---

## 1 · Der Kanal von Claude Code (in der Testphase)

**Schritt 1 · Den Bot erstellen.** Suchen Sie in Telegram **@BotFather** (mit dem blauen Haken), tippen Sie `/newbot`, wählen Sie einen Namen und einen Benutzernamen, der auf `bot` endet. Er gibt Ihnen einen **Token**: Wer ihn hat, steuert Ihren Bot. Fügen Sie ihn in keinen Chat und nicht in dieses Repository ein.

**Schritt 2 · Den Kanal installieren.** Sie brauchen Bun (bitten Sie Claude Code: «Installiere Bun auf meinem Computer und erkläre mir, was das ist»). Dann in Claude Code:

```
/plugin install telegram@claude-plugins-official
```

Wenn es «Run /reload-plugins to apply» sagt, tippen Sie `/reload-plugins`.

**Schritt 3 · Den Token eingeben.**

```
/telegram:configure <ihr-token>
```

Der Token wird auf Ihrem Computer gespeichert, außerhalb dieses Ordners.

**Schritt 4 · Claude Code mit dem Kanal öffnen.** Mit `/exit` beenden und im Terminal, in Ihrem Ordner:

```
claude --channels plugin:telegram@claude-plugins-official
```

**Schritt 5 · Ihr Telegram koppeln.** Schreiben Sie Ihrem Bot irgendetwas. Er antwortet mit einem Code. In Claude Code:

```
/telegram:access pair <code>
```

**Schritt 6 · Die Tür schließen.** Damit er nur Ihnen antwortet:

```
/telegram:access policy allowlist
```

**Denken Sie daran:**

- Nachrichten kommen nur an, **solange diese Sitzung offen** und der Computer an ist.
- Wer auf der Allowlist steht, kann Berechtigungen erteilen oder ablehnen: nur Sie (oder jemand, dem Sie sehr vertrauen).
- Wenn der Bot nicht antwortet, haben Sie vergessen, ihn mit `--channels` zu öffnen.
- Wenn der Token nach außen gelangt ist: In @BotFather gibt Ihnen `/token` einen neuen, und der alte funktioniert nicht mehr.

---

## 2 · Der Hinweis aufs Handy (`benachrichtigen.py`)

Damit kann Ihnen eine Aufgabe, die auf Ihrem Computer läuft, Bescheid geben, wenn sie fertig ist.

1. **Erstellen Sie einen neuen Bot nur für Hinweise** mit @BotFather (wie in Schritt 1 oben). Wenn Sie denselben Bot wie für den Kanal nutzen, lässt Telegram nicht beide gleichzeitig mitlesen.
2. **Öffnen Sie das Terminal selbst** (bitten Sie nicht Claude Code darum: So geht der Token nie durch einen Chat), gehen Sie mit `cd` in Ihren Ordner und tippen Sie:

```
python telegram/benachrichtigen.py --einrichten
```

   (Auf dem Mac `python3`.) Fügen Sie den Token ein, wenn danach gefragt wird (er bleibt beim Einfügen verborgen), schreiben Sie dem neuen Bot in Telegram «Hallo» und drücken Sie Enter. Das Programm speichert den Token und Ihre Chatnummer in der Datei `.env`, die nicht zu GitHub hochgeladen wird.
3. Testen, ohne etwas zu senden: `python telegram/benachrichtigen.py --zeigen "Hallo, ich bin Ihr Gehirn"`.
4. Wirklich senden: `python telegram/benachrichtigen.py "Hallo, ich bin Ihr Gehirn"`.

Wenn es heißt, Python wird nicht gefunden, installieren Sie es von python.org (unter Windows Haken bei «Add python.exe to PATH»).

**Der Morgenhinweis** nutzt es schon: `python werkzeuge/morgenhinweis.py --telegram` schickt die Zahlen des Tages (ohne Kundennamen), sobald dieser Bot eingerichtet ist.

In einer geplanten Aufgabe ergänzen Sie am Ende der Anweisung: «Wenn du fertig bist, führe `python telegram/benachrichtigen.py "<Zusammenfassung in einer Zeile>"` aus».

**Was nie über Telegram geht:** Schlüssel, Passwörter, Kundendaten. Der Hinweis sagt «fertig, liegt in arbeiten/», nicht den Inhalt.
