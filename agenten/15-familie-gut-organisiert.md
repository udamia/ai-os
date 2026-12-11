# Agent 15 · Die Familie im Griff

**Typ:** Wecker · **App und Mindestabo:** bezahltes Claude oder Gemini, mit Gmail und Kalender

## Das Profil

| | |
|---|---|
| Was er ansieht | Nur die E-Mails der Absender, die Sie wählen. |
| Was er nicht tut | Antwortet nicht und liest keine anderen E-Mails. |
| Wo er das Ergebnis ablegt | Eine Zusammenfassung und, nach Ihrem Ja, die Termine im Kalender. |
| Wann er um Ihr OK fragt | Bevor er etwas sendet, veröffentlicht, anlegt oder ändert |

## Die Anweisung (ändern Sie die [Klammern])

```
Jeden Sonntag um 18 Uhr lies die E-Mails dieser Woche, die nur von diesen Absendern kamen: [die Schule], [die Hausverwaltung], [der Verein]. Öffne keine anderen E-Mails. Schreib mir eine Zusammenfassung der kommenden Woche: was ansteht, was wir tun oder unterschreiben müssen und die Fristen, nach Datum. Wenn etwas nur in einem Anhang steht, sag es mir. Dann schlag die Termine für den Kalender vor und warte auf mein Ja, bevor du sie anlegst. Antworte niemandem.
```

## Wo Sie ihn planen

Mit Zeitplan. In Claude: eine geplante Aufgabe aus dem Chat (Scheduled > New task) oder in Claude Code (Scheduled > New task). In ChatGPT: ein neuer Chat mit dem Zeitplan in der Anweisung. In Gemini: geplante Aktionen oder Task. Siehe `geplante-aufgaben/LIESMICH.md`.

**Zuerst ein Test von Hand:** Fügen Sie die Anweisung in einen Chat ein und ändern Sie den Zeitplan auf «jetzt» (oder «nimm die neueste E-Mail»). Wenn das Ergebnis eine Woche lang nützlich ist, planen Sie ihn erst dann.
