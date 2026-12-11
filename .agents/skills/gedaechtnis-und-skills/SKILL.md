---
name: gedaechtnis-und-skills
description: Der Skill, der beibringt, wie alles andere geschrieben wird. Was ins Gedächtnis kommt und was nicht (und was nach AGENTS.md, nach kontext/, in einen Skill, in eine status.md oder nach entscheidungen/ gehört), wie eine Lehre geschrieben und aktualisiert wird, wie das Ausdünnen funktioniert (Doppeltes, Abgelaufenes, Widersprüche), die status.md, um eine lange Arbeit wieder aufzunehmen, und wie man einen neuen Skill schreibt (Kopf, Auslöser, Schritte, Haltepunkte, Version). Nutzen Sie ihn, wenn jemand sagt «speichere das», «merk dir das», «das ist eine Regel», «räum das Gedächtnis auf», «mach den Skill für X», «mach daraus einen Skill», «wie nehme ich X wieder auf», und bevor Sie eine SKILL.md anlegen oder bearbeiten.
---

# Gedächtnis und Skills

Damit Gelerntes nicht verloren geht, an einem einzigen Ort lebt und jede Sitzung es findet und gleich anwendet.

## 1 · Wohin was gehört (vor dem Schreiben den Ort wählen)

| Was es ist | Wohin es gehört |
|---|---|
| Eine Korrektur oder Vorliebe des Inhabers, die für viele Aufgaben gilt | `gedaechtnis/lektionen.md` (Skill `dazulernen`) |
| Eine Geschäftsangabe (Preis, Öffnungszeiten, Regel, Werkzeug) | `kontext/geschaeftsdatenblatt.md` oder die passende Seite in `kontext/` |
| Wer der Inhaber ist, wie er arbeitet, wie er Antworten möchte | `kontext/ueber-mich.md`, `kontext/ton.md` |
| Eine Anweisung, die jede Sitzung immer geladen haben muss | `AGENTS.md` (und `CLAUDE.md` importiert sie). Mit OK des Inhabers |
| Die lange Ausführung von etwas (eine Preisliste, ein Verfahren, ein Handbuch) | `referenzen/` |
| Das Wissen über eine Aufgabe mit Anfang und Ende | **Ein Skill** (Abschnitt 4) |
| Der Fortschritt einer langen Arbeit | `arbeiten/<arbeit>/status.md` (Abschnitt 3) |
| Eine Entscheidung, die zählt | `entscheidungen/protokoll.md`, am Ende, nie gelöscht |
| Was offen ist | `kunden-privat/aufgaben.md` |

**Nie ins Gedächtnis oder nach `kontext/`:** Kundendaten (die gehören nach `kunden-privat/`, das nicht hochgeladen wird), Passwörter oder Tokens (die gehören in die `.env`), was man durch Lesen der Dateien herausfinden kann, die Zahlen des Tages.

**Wann gespeichert wird:** wenn der Inhaber etwas korrigiert, eine Regel bestätigt oder «merk dir» sagt, und wenn eine feste Angabe auftaucht, die die nächste Sitzung braucht und nicht herausfinden kann. Nicht für jedes Detail.

## 2 · Die drei Mechanismen (damit das Gehirn nicht verfällt)

| Mechanismus | Was es ist | Wie es hier gemacht wird |
|---|---|---|
| **Aufräumen** | Beim Abschluss jeder Sitzung kommt das Neue mit Datum und Quelle in seine Datei | Skill `aufraeumen` |
| **Lernen** | Jeder Fehler wird zu einer Lehre mit ihrer Warnung: «Wenn Sie gerade das tun wollen, lesen Sie das» | Skill `dazulernen`; wenn er zu einem Ablauf gehört, auch in diesem Skill |
| **Ausdünnen** | Ein regelmäßiger Durchgang, der Altes entfernt, Wiederholtes zusammenfasst und Widersprüche markiert | Dieser Skill, Abschnitt 5, einmal im Monat |

## 3 · Die status.md, um eine lange Arbeit wieder aufzunehmen

Ein Assistent, der neu startet, sieht den Chat nicht. Jede Arbeit, die länger als eine Sitzung dauert, hat `arbeiten/<arbeit>/status.md` mit drei Blöcken:

1. **Phasentabelle** mit Ampel und Datum (🟢 erledigt · 🟡 wartet auf den Inhaber · 🔴 blockiert · ⚪ nicht begonnen · ⏸️ absichtlich pausiert).
2. **Aktuelle Entscheidungen, höchstens 15 Zeilen:** Name, Umfang, was freigegeben ist. Das Neue gilt vor dem Alten. Es ist das Einzige, was man lesen muss, um weiterzumachen.
3. **Protokoll:** eine Zeile pro Ereignis, mit Datum, Uhrzeit und Herkunft («15.03. 10:40 (der Inhaber, per Chat): Titelbild freigegeben, Variante B»).

Geschrieben wird beim Öffnen und Schließen jedes Haltepunkts, wenn etwas gewählt wird und wenn eine Phase endet. Was abgelehnt wird, kommt nach `verworfen/`. «Machen wir mit X weiter» = die `status.md` lesen und die Übersicht schicken, mit dem, was da ist, welcher Haltepunkt offen ist und was gebraucht wird.

**Der Unterschied:** Das Gedächtnis bewahrt, wie gearbeitet wird; die `status.md` bewahrt, wo diese Arbeit stehen geblieben ist.

## 4 · Wie man einen Skill schreibt

### Vorher
1. Gibt es schon einen ähnlichen? (`ls .claude/skills/`). Wenn ja, verbessern Sie diesen.
2. Sammeln Sie die Quellen: Lehren zum Thema, benachbarte Skills, vorhandene Skripte, was die `status.md` echter Arbeiten sagen.
3. Ziehen Sie die Grenze zu den Nachbarn: was dieser macht und was er jedem anderen überlässt. Wenn ein anderer einen Schritt schon abdeckt, wird er aufgerufen, nicht kopiert.

### Der Ordner und der Kopf
`.claude/skills/<name-in-kleinbuchstaben>/SKILL.md`. Eigene Skripte kommen in `scripts/` in diesem Ordner; wenn mehrere Skills sie nutzen, nach `werkzeuge/`.

```
---
name: <gleich dem Ordner>
description: <was er tut, in ein oder zwei Sätzen>. Nutzen Sie ihn, wenn jemand sagt «<genauer Satz>», «<noch einer>», <Situation ohne Satz>.
---
```

**Die `description` entscheidet, ob der Skill ausgelöst wird:** Sie enthält die Sätze so, wie der Inhaber sie sagt, in Anführungszeichen, und die Situationen. Bis zu 1.024 Zeichen.

### Der Inhalt
1. **Wann er genutzt wird und wann nicht** (und welcher Skill dann).
2. **Was herauskommt und wann er fertig ist.**
3. Nummerierte **Schritte**: was gelesen wird, was ausgeführt wird (genauer Befehl), was herauskommt. **Die 🛑 Haltepunkte mit Code:** was gezeigt wird, was der Inhaber antwortet, wer entscheidet.
4. **Regeln und eine Checkliste**, die Punkt für Punkt abgehakt wird. Die festen Regeln in `AGENTS.md` werden in einem Skill nicht gelockert.
5. **Verbesserungen:** Versionen und Korrekturen, je eine Zeile.

Wenn er per Chat vom Handy aus genutzt wird: kurzes Format, eine Angabe pro Zeile, nummerierte Möglichkeiten.

### Wenn er fertig ist
1. Wenn es ein Skript gibt: `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`.
2. `python werkzeuge/skills_abgleichen.py` (die Kopie für Codex).
3. `python werkzeuge/repo_pruefen.py`.
4. Die Zeile in `AGENTS.md`, wenn der Inhaber wissen muss, dass es ihn gibt (mit seinem OK).

### Versionen
- **0.1 Entwurf:** aus den Quellen geschrieben, ohne Korrektur des Inhabers.
- **0.x getestet:** Der Inhaber hat um einen Probelauf gebeten («sag mir, wie du es machen würdest, ohne etwas zu tun») und ihn korrigiert.
- **1.0:** Er lief bei einer echten Bitte und es ging gut.

## 5 · Ausdünnen (einmal im Monat, 20 Minuten)

Prüfen Sie `gedaechtnis/lektionen.md`, `AGENTS.md`, `kontext/` und die Skills und suchen Sie:

| Befund | Was vorgeschlagen wird |
|---|---|
| Zwei Lehren, die dasselbe sagen | In der vollständigeren zusammenfassen; die andere wird mit «zusammengefasst in L<n>» markiert |
| Eine abgelaufene Lehre (sie hatte ein Enddatum) | «ABGELAUFEN am <Datum>» und in den Abschnitt Verlauf |
| Zwei, die sich widersprechen | In beiden vermerkt («widerspricht L<n>: … gilt»); die jüngste des Inhabers gewinnt; wenn es nicht klar ist, fragen |
| Eine Lehre, die ein Skript oder Skill schon durchsetzt | Nach «Schon automatisch», mit dem, was sie durchsetzt |
| Ein Skill, der 60 Tage nicht genutzt wurde | Kandidat für `archiv/` (wird nicht gelöscht) |
| Ein zitierter Pfad, der nicht existiert | Korrigiert oder entfernt |
| Kontext, der seit mehr als 60 Tagen nicht angefasst wurde | `interviewe-mich` zu diesem Thema vorschlagen |

Jeder Befund ist ein nummerierter Vorschlag, einer nach dem anderen, mit OK des Inhabers. Nichts auf einmal. Archivieren ist nicht löschen: Es wird nach `archiv/gedaechtnis/<datum>/` verschoben.

**Zählen, was gemessen wird, nicht das Gefühl:** vorher und nachher, wie viele lebende Lehren, wie viele Doppelte, wie viele kaputte Pfade. Das kommt in `arbeiten/pruefungen/aufraeumen-<datum>.md`.

## 6 · Probeläufe (so wird ein Skill trainiert)

1. Der Inhaber bittet um etwas Konkretes: «Probelauf: Stell das Angebot für eine Küchenrenovierung zusammen».
2. Der Assistent erklärt Schritt für Schritt, wie er es machen würde, **ohne etwas zu tun:** was er lesen würde, was er fragen würde (nur, was er nicht herausfinden kann), welcher Haltepunkt zuerst kommt, wie lange es dauert.
3. Der Inhaber korrigiert. Jede Korrektur kommt in den Skill (Abschnitt «Verbesserungen») und, wenn sie für andere Aufgaben gilt, in eine Lehre.
4. Echte Bitte: Er wird genutzt und das Korrigierte notiert.
5. Planen nur, wenn darum gebeten wird, mit getestetem Skill.
