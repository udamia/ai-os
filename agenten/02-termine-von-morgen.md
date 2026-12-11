# Agent 02 · Die Termine von morgen

Für Kanzleien, Büros, Immobilienmakler und Handwerk mit Hausbesuchen · **Typ:** Wecker · **App und Mindestabo:** bezahltes Claude oder ChatGPT, mit Gmail und Kalender

## Das Profil

| | |
|---|---|
| Was er ansieht | Den Kalender von morgen und die E-Mails mit diesen Personen. |
| Was er nicht tut | Sendet nichts und ändert den Kalender nicht. |
| Wo er das Ergebnis ablegt | Den Kalender und die Bestätigungen. |
| Wann er um Ihr OK fragt | Bevor er etwas sendet, veröffentlicht, anlegt oder ändert |

## Die Anweisung (ändern Sie die [Klammern])

```
Montag bis Freitag um 17 Uhr schau dir meine Termine für den nächsten Arbeitstag an (am Freitag die vom Montag). Für jeden Termin mit einem Kunden: 1) bereite eine Bestätigung als Entwurf vor, kurz und freundlich, mit Tag, Uhrzeit und [Adresse oder Link zur Videokonferenz]; 2) such die letzten E-Mails mit dieser Person und sag mir in 2 Zeilen, was ich vorbereiten muss. Wenn Name oder E-Mail fehlen, sag es mir. Sende nichts und ändere den Kalender nicht.
```

## Wo Sie ihn planen

Mit Zeitplan. In Claude: eine geplante Aufgabe aus dem Chat (Scheduled > New task) oder in Claude Code (Scheduled > New task). In ChatGPT: ein neuer Chat mit dem Zeitplan in der Anweisung. In Gemini: geplante Aktionen oder Task. Siehe `geplante-aufgaben/LIESMICH.md`.

**Zuerst ein Test von Hand:** Fügen Sie die Anweisung in einen Chat ein und ändern Sie den Zeitplan auf «jetzt» (oder «nimm die neueste E-Mail»). Wenn das Ergebnis eine Woche lang nützlich ist, planen Sie ihn erst dann.

Sie bekommen: um 17 Uhr den Kalender von morgen mit dem, was Sie vorbereiten müssen, und die Bestätigungen fertig.
