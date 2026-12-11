# Agent 01 · Unbeantwortete Angebote

Für Handwerk, Agenturen und Berater · **Typ:** Wecker · **App und Mindestabo:** bezahltes Claude oder ChatGPT, mit Gmail

## Das Profil

| | |
|---|---|
| Was er ansieht | Ihre gesendeten E-Mails und die Antworten. |
| Was er nicht tut | Sendet nichts und ändert keine Preise. |
| Wo er das Ergebnis ablegt | Die Liste und die Entwürfe. |
| Wann er um Ihr OK fragt | Bevor er etwas sendet, veröffentlicht, anlegt oder ändert |

## Die Anweisung (ändern Sie die [Klammern])

```
Jeden Montag um 9 Uhr such in meinen gesendeten E-Mails nach Nachrichten mit dem Wort [Angebot] im Betreff, die vor 7 bis 14 Tagen verschickt wurden. Behalte nur die, auf die der Kunde nicht geantwortet hat. Bereite für jede einen Entwurf zum Nachfassen vor: eine Begrüßung mit dem Namen, ein Bezug auf das Angebot und eine einfache Frage, ob etwas zu klären ist. Höchstens 5 Zeilen, freundlich, ohne Druck. Ändere keine Preise oder Bedingungen und sende nichts. Am Ende die Liste der Kunden und Daten.
```

## Wo Sie ihn planen

Mit Zeitplan. In Claude: eine geplante Aufgabe aus dem Chat (Scheduled > New task) oder in Claude Code (Scheduled > New task). In ChatGPT: ein neuer Chat mit dem Zeitplan in der Anweisung. In Gemini: geplante Aktionen oder Task. Siehe `geplante-aufgaben/LIESMICH.md`.

**Zuerst ein Test von Hand:** Fügen Sie die Anweisung in einen Chat ein und ändern Sie den Zeitplan auf «jetzt» (oder «nimm die neueste E-Mail»). Wenn das Ergebnis eine Woche lang nützlich ist, planen Sie ihn erst dann.

Sie bekommen: am Montag die offenen Angebote mit je einem Entwurf.
