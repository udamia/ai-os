# Agent 13 · Fristen im Haushalt

**Typ:** Wecker · **App und Mindestabo:** bezahltes Claude, mit Drive und Kalender

## Das Profil

| | |
|---|---|
| Was er ansieht | Die Tabelle mit den Fristen und Ihr Kalender. |
| Was er nicht tut | Bezahlt nichts und meldet sich auf keiner Webseite an, auch nicht bei der Bank. |
| Wo er das Ergebnis ablegt | Die Liste und, nach Ihrem Ja, die Erinnerungen. |
| Wann er um Ihr OK fragt | Bevor er etwas sendet, veröffentlicht, anlegt oder ändert |

## Die Anweisung (ändern Sie die [Klammern])

```
Jeden Montag um 9 Uhr öffne die Tabelle [Fristen im Haushalt] in Google Drive (Spalten: was, Fälligkeit, Notizen). Mach mir nach Datum die Liste der Fristen in den nächsten 30 Tagen und was ich jeweils tun muss. Für die, die noch keine Erinnerung in meinem Kalender haben, schlag eine [7] Tage vorher vor und warte auf mein Ja, bevor du sie anlegst. Bezahl nichts und melde dich auf keiner Webseite an.
```

## Wo Sie ihn planen

Mit Zeitplan. In Claude: eine geplante Aufgabe aus dem Chat (Scheduled > New task) oder in Claude Code (Scheduled > New task). In ChatGPT: ein neuer Chat mit dem Zeitplan in der Anweisung. In Gemini: geplante Aktionen oder Task. Siehe `geplante-aufgaben/LIESMICH.md`.

**Zuerst ein Test von Hand:** Fügen Sie die Anweisung in einen Chat ein und ändern Sie den Zeitplan auf «jetzt» (oder «nimm die neueste E-Mail»). Wenn das Ergebnis eine Woche lang nützlich ist, planen Sie ihn erst dann.

In die Tabelle gehören keine Ausweisnummern, Codes oder Passwörter.
