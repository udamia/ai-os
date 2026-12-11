---
name: mein-gehirn-pruefen
description: Prüft, ob das Zweitgehirn gut gebaut und aktuell ist: vollständiger und aktueller Kontext, Regeln ohne Widersprüche, Skills und Subagenten richtig aufgebaut und für Codex kopiert, Pfade, die existieren, keine Passwörter oder Kundendaten am falschen Ort, und was genutzt wird und was nicht. Er legt einen datierten Bericht in arbeiten/pruefungen/ ab, mit Punkten pro Bereich und den 3 Verbesserungen, die am meisten bringen. Nutzen Sie ihn, wenn jemand sagt «prüf mein Gehirn», «prüf den Ordner», «ist alles richtig eingerichtet?», einmal im Monat und vor einem Umzug auf einen anderen Computer.
---

# Mein Gehirn prüfen

Eine Prüfung des Aufbaus: Ist es gut gebaut? (Welcher Teil des Geschäfts verbessert wird, gehört zu `aufgabe-verbessern`.) Er liest nur. Er hinterlässt einen Bericht und schlägt vor; er ändert etwas nur mit OK.

## Schritt 1 · Der mechanische Teil

```
python werkzeuge/repo_pruefen.py
```

(Auf dem Mac `python3`.) Pflichtdateien, Skills mit Kopf und einem name gleich dem Ordner, eine gleiche Kopie für Codex, richtig aufgebaute Subagenten, `.gitignore` mit dem, was nicht hochgeladen wird, keine Passwörter, keine persönlichen Daten außerhalb von `kontext/` und `kunden-privat/`. Was es markiert, steht im Bericht ganz oben.

## Schritt 2 · Die vier Bereiche (je 0 bis 5 Punkte)

### A · Kontext (kennt er mich?)
- `kontext/` ohne [Klammern] in datenblatt, ueber-mich, ton und prioritaeten.
- Das Datenblatt hat Preise, Öffnungszeiten, Regeln und mindestens 5 häufige Fragen.
- `prioritaeten.md` vor weniger als 60 Tagen geprüft (Dateidatum oder letzte Zeile ansehen).
- `ton.md` mit mindestens einer eingefügten echten Nachricht.

### B · Regeln (weiß er, wie gearbeitet wird?)
- `AGENTS.md` und `CLAUDE.md` stimmen überein (CLAUDE importiert AGENTS; nichts, was in beiden das Gegenteil sagt).
- Die festen Regeln sind da (nichts wird ohne OK gesendet; Passwörter in `.env`; Kunden in `kunden-privat/`; Altes nach `archiv/`).
- `gedaechtnis/lektionen.md` mit lebenden Lehren und ohne Widerspruch zwischen zweien.
- Kein in `AGENTS.md` oder in einem Skill zitierter Pfad zeigt auf eine Datei, die es nicht gibt (nach `` `pfad/` `` suchen und prüfen).

### C · Fähigkeiten (hat er, was er braucht?)
- Skills: jeder mit `name` gleich dem Ordner und einer `description`, die sagt, wann er genutzt wird; keine zwei, die vom selben Satz ausgelöst werden (Beschreibungen vergleichen).
- Subagenten mit `name`, `description` und minimalen Werkzeugen.
- Skripte in `werkzeuge/`: Jedes läuft mit `--help` oder ohne Argumente, ohne abzustürzen (mindestens `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`).
- Konnektoren: Die, die laut `ueber-mich.md` genutzt werden, sind wirklich verbunden (fragen, wenn es sich nicht prüfen lässt).

### D · Nutzung (wird er genutzt?)
- `arbeiten/` mit Dateien der letzten 14 Tage.
- `entscheidungen/protokoll.md` mit Einträgen des letzten Monats.
- Laufen die geplanten Aufgaben, die in `geplante-aufgaben/` als aktiv gelten, wirklich? (die letzte Ausgabe in `arbeiten/`).
- Skills, die in 60 Tagen nie genutzt wurden: Kandidaten zum Archivieren, nicht zum Löschen.

## Schritt 3 · Der Bericht

`arbeiten/pruefungen/JJJJ-MM-TT.md`:

```
# Prüfung · <Datum>
Mechanisch: ALLES IN ORDNUNG / <n> Hinweise
A Kontext: n/5 · B Regeln: n/5 · C Fähigkeiten: n/5 · D Nutzung: n/5 · Summe: n/20

## Was nicht stimmt, mit Beleg
- <Bereich> · <was> · <wo> · <wie es geprüft wurde>

## Die 3 Verbesserungen, die am meisten bringen (der Reihe nach)
1. <was> → <wer> → <wie man prüft, dass es erledigt ist>
2. ...
3. ...

## Verglichen mit der vorherigen Prüfung (falls vorhanden)
<was gestiegen ist, was gesunken ist, was behoben wurde>
```

Jeder Fehler mit Beleg: Pfad, Zeile oder Befehl. Ohne Beleg ist es kein Fehler, sondern ein Verdacht, und so wird es auch genannt.

## Schritt 4 · Was mit jedem Punkt passiert

- Das Mechanische (ein Skill ohne Kopie für Codex, ein name anders als der Ordner): sofort mit OK behoben, es ist harmlos.
- Ein Widerspruch zwischen Regeln: wird gezeigt, und der Inhaber entscheidet. Es wird nicht selbst gewählt.
- Ein kaputter Pfad: auf den richtigen Namen korrigiert oder der Verweis entfernt.
- Alter Kontext: `interviewe-mich` mit dem konkreten Thema vorschlagen.
- Eine fehlende Fähigkeit: `aufgabe-verbessern` vorschlagen.
- Keine höhere Punktzahl behaupten bis zur nächsten Prüfung: Nutzung entsteht durch Nutzung.

## Regeln

- Nur lesen. Er schreibt nur den Bericht (und die mechanischen Korrekturen mit OK).
- Er öffnet nie `.env` oder `kunden-privat/`, um den Inhalt zu zeigen: Er bestätigt nur, dass sie existieren und außerhalb von git sind.
- Einmal im Monat reicht. Vor dem Umzug des Gehirns auf einen anderen Computer ist sie Pflicht.
