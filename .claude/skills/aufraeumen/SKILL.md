---
name: aufraeumen
description: Abschluss einer Sitzung. Er speichert nur das Neue aus diesem Gespräch an seinem Ort (Lehren, Entscheidungen, Kontext, Stand einer langen Arbeit), sucht vorher, damit er aktualisiert statt zu verdoppeln, führt die Prüfung des Repositorys aus und sichert alles mit einem einzigen Commit auf GitHub. Nutzen Sie ihn, wenn jemand sagt «räum auf», «speichere die Arbeit von heute», «schließ die Sitzung», «es soll nichts verloren gehen», «mach eine Sicherung», und beim Abschluss einer langen Arbeit. Wenn es nichts Neues gibt, sagt er es und fasst nichts an.
---

# Aufräumen: Das Neue bleibt nicht im Chat

Beim Abschluss kommt, was entschieden, gelernt oder vorangebracht wurde, in seine Datei und wird gesichert. Es ist der erste der drei Mechanismen des Gehirns (aufräumen, lernen, ausdünnen).

## O1 · Was neu war

Gehen Sie das Gespräch durch und listen Sie nur auf, was eine neue Angabe hinterlassen hat:

| Was es war | Wohin es kommt |
|---|---|
| Eine Korrektur, Regel oder Vorliebe des Inhabers | `gedaechtnis/lektionen.md` (mit dem Skill `dazulernen`) oder eine Zeile in `AGENTS.md`, wenn sie dauerhaft ist (mit seinem OK) |
| Eine Geschäftsangabe (Preis, Öffnungszeiten, Regel, neues Werkzeug) | `kontext/geschaeftsdatenblatt.md` oder die passende Seite in `kontext/` |
| Eine Entscheidung | `entscheidungen/protokoll.md`, eine Zeile am Ende: Datum · was · warum |
| Eine halb fertige lange Arbeit | ihre `arbeiten/<arbeit>/status.md` (Phasentabelle, aktuelle Entscheidungen, Protokoll) |
| Etwas Offenes, das später weitergeht | `kunden-privat/aufgaben.md` |
| Ein Fehler, der mehrere Versuche brauchte | die Lehre (`dazulernen`) |

**Was nicht hingehört:** was schon in den Dateien steht oder was nur für dieses Gespräch zählt.

**Wenn die Liste leer ist und `git status` keine Änderungen zeigt:** «nichts Neues zu speichern», und Schluss. Kein leerer Commit.

## O2 · Suchen vor dem Schreiben

Durchsuchen Sie für jeden Punkt die Zieldatei mit zwei oder drei Wörtern zum Thema. Eins von vier:

- **ERGÄNZEN:** gibt es nicht. Es wird ergänzt.
- **AKTUALISIEREN:** gibt es schon. Diese Stelle wird bearbeitet, ohne den Grund zu verlieren («Aktualisiert am 15.03.: …»). Nie ein neuer Eintrag für jede Korrektur zum selben Thema.
- **ERSETZEN:** Das Neue hebt das Alte auf. Das Alte wird mit «ERSETZT am <Datum>: jetzt …» markiert. **Nichts wird gelöscht.**
- **NICHTS:** steht schon genauso da.

Alles, was mehr als das Material dieser Sitzung verschiebt, zusammenfasst oder archiviert, wird vorgeschlagen und wartet auf das OK.

## O3 · Schreiben

- Absolute Daten (15.03.2026), nie «heute» oder «gestern».
- Wer es gesagt hat, wenn es wichtig ist (der Inhaber, der Steuerberater, ein Kunde ohne Namen).
- Keine Kundendaten außerhalb von `kunden-privat/`. Nie Passwörter.
- Bevor Sie eine Datei bearbeiten, lesen Sie sie erneut: Eine andere Sitzung kann sie angefasst haben.

## O4 · Prüfen und sichern

1. `python werkzeuge/repo_pruefen.py` (auf dem Mac `python3`). **Wenn es ein Passwort oder persönliche Daten am falschen Ort markiert, gibt es keinen Commit:** zuerst korrigieren.
2. Wenn Sie einen Skill geändert haben: `python werkzeuge/skills_abgleichen.py`, damit die Kopie für Codex gleich ist.
3. `git add` **nach Pfad** für das, was angefasst wurde (nie `git add -A`: So rutscht keine Datei durch, die nicht reingehört).
4. **Ein einziger Commit** mit der Nachricht «Ordenar <Datum> <Uhrzeit>: <was gespeichert wurde>».
5. `git push`. Wenn es heißt, die Zweige sind auseinandergelaufen («diverged», «non-fast-forward»): anhalten und Bescheid geben. Nie ein automatisches Zusammenführen oder ein erzwungener Push. Kein Internet: Der lokale Commit ist schon die Sicherung; sagen Sie «lokal gespeichert, muss noch hochgeladen werden».

Wenn der Inhaber GitHub nicht nutzt, endet O4 bei Schritt 1: Die Dateien liegen schon in seinem Ordner (und in der Sicherung, die er eingerichtet hat).

## O5 · Antwort

```
🗂️ Aufgeräumt <Datum> <Uhrzeit>
Lehren: <n> neu · <n> aktualisiert
Entscheidungen: <n> (oder «keine»)
Kontext: <welche Datei sich geändert hat, oder «keine Änderungen»>
Arbeiten: <angefasste status.md, oder «keine»>
Sicherung: 🟢 auf GitHub hochgeladen · 🟡 nur lokal: <Grund> · ⚪ ohne GitHub
Zum Ausdünnen: <was zum Zusammenfassen oder Archivieren aufgefallen ist, oder «nichts»>
```

## Regeln

- Committet wird auf Bitte: «räum auf» zählt als Bitte. Sonst committet niemand von selbst.
- Nie `git add -A`, nie automatisches Zusammenführen, nie erzwungener Push.
- Nichts wird gelöscht: Altes wird markiert oder nach `archiv/` verschoben.
- `aufraeumen` dünnt nicht aus: Wenn er etwas zum Zusammenfassen oder Archivieren sieht, notiert er es fürs Ausdünnen (`gedaechtnis-und-skills`).
- Wenn beides zusammen kommt, zuerst `dazulernen`, dann `aufraeumen`.
