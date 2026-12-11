# Agent 06 · Fristen der Kunden

Für Steuerberater, Berater und Agenturen mit festen Kunden · **Typ:** Wecker · **App und Mindestabo:** bezahltes Claude, mit Drive und Gmail

## Das Profil

| | |
|---|---|
| Was er ansieht | Die Tabelle mit den Fristen. |
| Was er nicht tut | Ändert die Tabelle nicht und sendet nichts. |
| Wo er das Ergebnis ablegt | Die Liste der Woche und die Erinnerungen. |
| Wann er um Ihr OK fragt | Bevor er etwas sendet, veröffentlicht, anlegt oder ändert |

## Die Anweisung (ändern Sie die [Klammern])

```
Jeden Freitag um 10 Uhr öffne die Tabelle [Fristen der Kunden] in Google Drive (Spalten: Kunde, E-Mail, was fällig ist, Datum). Mach mir nach Datum die Liste der Fristen der nächsten Woche. Bereite für jeden Kunden eine Erinnerung als Entwurf vor: Begrüßung mit Namen, was wann fällig ist, was ich brauche und [bis wann], und ein Dankeschön. Höchstens 5 Zeilen. Wenn ein Datum nicht klar ist, sag es mir und lass diese Erinnerung aus. Ändere die Tabelle nicht und sende nichts.
```

## Wo Sie ihn planen

Mit Zeitplan. In Claude: eine geplante Aufgabe aus dem Chat (Scheduled > New task) oder in Claude Code (Scheduled > New task). In ChatGPT: ein neuer Chat mit dem Zeitplan in der Anweisung. In Gemini: geplante Aktionen oder Task. Siehe `geplante-aufgaben/LIESMICH.md`.

**Zuerst ein Test von Hand:** Fügen Sie die Anweisung in einen Chat ein und ändern Sie den Zeitplan auf «jetzt» (oder «nimm die neueste E-Mail»). Wenn das Ergebnis eine Woche lang nützlich ist, planen Sie ihn erst dann.

Sie bekommen: am Freitag die nächste Woche auf einen Blick und die Erinnerungen fertig. Er ersetzt nicht Ihren Fristenkalender: Er ergänzt ihn.
