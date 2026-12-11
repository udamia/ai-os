# Agent 12 · Die Freitags-E-Mail

Für alle, die die Woche mit vollem Postfach beenden · **Typ:** Wecker · **App und Mindestabo:** bezahltes Claude oder ChatGPT, mit Gmail

## Das Profil

| | |
|---|---|
| Was er ansieht | Die E-Mails der Woche. |
| Was er nicht tut | Antwortet nicht, archiviert nicht und löscht nicht. |
| Wo er das Ergebnis ablegt | Drei kurze Listen. |
| Wann er um Ihr OK fragt | Bevor er etwas sendet, veröffentlicht, anlegt oder ändert |

## Die Anweisung (ändern Sie die [Klammern])

```
Jeden Freitag um 16 Uhr lies die E-Mails, die diese Woche angekommen sind, überspring Newsletter und Werbung und teil den Rest in drei Listen. ZU TUN: was ich tun muss, für wen und bis wann, das Dringendste zuerst. WARTE AUF: wo ich auf eine Antwort warte, von wem und seit wie vielen Tagen. ZUM ARCHIVIEREN: die, die nichts verlangen, je eine Zeile. Antworte nicht, archiviere nichts und lösche nichts.
```

## Wo Sie ihn planen

Mit Zeitplan. In Claude: eine geplante Aufgabe aus dem Chat (Scheduled > New task) oder in Claude Code (Scheduled > New task). In ChatGPT: ein neuer Chat mit dem Zeitplan in der Anweisung. In Gemini: geplante Aktionen oder Task. Siehe `geplante-aufgaben/LIESMICH.md`.

**Zuerst ein Test von Hand:** Fügen Sie die Anweisung in einen Chat ein und ändern Sie den Zeitplan auf «jetzt» (oder «nimm die neueste E-Mail»). Wenn das Ergebnis eine Woche lang nützlich ist, planen Sie ihn erst dann.

Sie bekommen: drei kurze Listen. Mit Claude können Sie ergänzen: «Setz in Gmail die Labels Zu tun, Warte auf und Zum Archivieren.» Labels verschieben keine E-Mail. Es ist der erste Staffellauf in `geplante-aufgaben/`.
