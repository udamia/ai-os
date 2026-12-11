# Agent 07 · Offene Rechnungen

Für Handwerk, Berater und kleine Firmen · **Typ:** Wecker · **App und Mindestabo:** bezahltes Claude, mit Drive und Gmail

## Das Profil

| | |
|---|---|
| Was er ansieht | Die Tabelle der ausgestellten Rechnungen. |
| Was er nicht tut | Sendet nichts und fasst weder die Bank noch die E-Rechnung an. |
| Wo er das Ergebnis ablegt | Die überfälligen, die Summe und die Erinnerungen. |
| Wann er um Ihr OK fragt | Bevor er etwas sendet, veröffentlicht, anlegt oder ändert |

## Die Anweisung (ändern Sie die [Klammern])

```
Jeden Donnerstag um 9 Uhr öffne die Tabelle [Ausgestellte Rechnungen] in Google Drive (Spalten: Kunde, E-Mail, Nummer, Betrag, Fälligkeit, Status). Such die Rechnungen mit dem Status «offen», die seit mindestens [7] Tagen überfällig sind. Bereite für jede eine Zahlungserinnerung als Entwurf vor: Begrüßung mit Namen, Nummer, Betrag und Fälligkeit, ein freundlicher Satz und mein Kontakt für Fragen. Höchstens 5 Zeilen, nie in scharfem Ton. Schreib keine Bankdaten: Die ergänze ich selbst. Ändere die Tabelle nicht und sende nichts. Am Ende sag mir die Summe.
```

## Wo Sie ihn planen

Mit Zeitplan. In Claude: eine geplante Aufgabe aus dem Chat (Scheduled > New task) oder in Claude Code (Scheduled > New task). In ChatGPT: ein neuer Chat mit dem Zeitplan in der Anweisung. In Gemini: geplante Aktionen oder Task. Siehe `geplante-aufgaben/LIESMICH.md`.

**Zuerst ein Test von Hand:** Fügen Sie die Anweisung in einen Chat ein und ändern Sie den Zeitplan auf «jetzt» (oder «nimm die neueste E-Mail»). Wenn das Ergebnis eine Woche lang nützlich ist, planen Sie ihn erst dann.

Sie bekommen: die überfälligen Rechnungen, die Summe zum Kassieren und eine freundliche Erinnerung für jede. Ein Kunde mit mehreren? Ergänzen Sie: «Bereite eine einzige Erinnerung mit der Liste aller vor.»
