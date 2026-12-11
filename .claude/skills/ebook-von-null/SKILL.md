---
name: ebook-von-null
description: Erstellt einen Leitfaden, ein E-Book oder eine Datei zum Herunterladen von Anfang bis Ende, mit Haltepunkten zur Freigabe: Briefing, Recherche, Angebot, Inhaltsverzeichnis, vollständiger Text vom Assistenten, Aussehen und Titelbild, PDF, Boni, Verkaufsseite und Lieferung. Nutzen Sie ihn, wenn jemand sagt «mach einen Leitfaden über X», «ich möchte ein E-Book verkaufen», «mach das PDF für X», «machen wir mit [Leitfaden] weiter». Er funktioniert zum Verkaufen (ein digitale Produkt) oder zum Verschenken (das Geschenk gegen E-Mail auf Ihrer Seite).
---

# Ein E-Book von null, mit Haltepunkten

Der Assistent schreibt den ganzen Text; ein Bildwerkzeug zeichnet Titelbild und Illustrationen; ein Skript baut das PDF. Sie geben an jedem Haltepunkt frei. **Zuerst eins nach dem anderen:** ein Muster, das OK, und erst dann der Rest.

## Nicht verhandelbar

- **Kein Haltepunkt wird übersprungen**, auch nicht mit «mach ohne Pause weiter». Wenn Sie einen überspringen möchten, sagen Sie es mit seinem Code («P4 überspringen»).
- **Nur ein offener Haltepunkt pro Buch.** Jede Nachricht wiederholt das Buch, den Code und was freigegeben wird.
- **Der ganze Fortschritt steht in `arbeiten/<buch>/status.md`**: Phasentabelle mit Ampeln, aktuelle Entscheidungen (höchstens 15 Zeilen) und ein Protokoll. Das macht das Wiederaufnehmen möglich.
- **Nichts Erfundenes:** Fakten mit Quellen, keine Käuferzahlen, keine falschen Kundenstimmen. Was das Titelbild verspricht (Seitenzahl, Prompts, Rezepte), wird im fertigen PDF gezählt.
- **Eine einzige Anrede (Sie oder du) und eine einheitliche Schreibweise** pro Buch.
- Was abgelehnt wird, wird nicht gelöscht: Es kommt nach `arbeiten/<buch>/verworfen/`.

## Der Weg

| Schritt | 🛑 | Was geschickt wird | Womit |
|---|---|---|---|
| Briefing | P0 | 8 bis 10 Zeilen: Thema, für wen, Versprechen, Umfang, Sprache, Marke, verkaufen oder verschenken; bis zu 3 Fragen | `brief-blickwinkel-angebot` Schritt 1 |
| Recherche | P1 | Was es zum Thema gibt (3 Wettbewerber, 3 echte Bücher, was Leser loben und kritisieren), 2 oder 3 Namen, der empfohlene Blickwinkel | `recherche-und-inhalt` Schritt 1 und `brief-blickwinkel-angebot` |
| Angebot und Inhaltsverzeichnis | P2 | Inhaltsverzeichnis in 10 bis 15 Zeilen, jeder Bonus in einer Zeile, der Modus (kurze Testfassung oder vollständiges Buch), der Preis, wenn verkauft wird | `brief-blickwinkel-angebot` Schritte 4 und 5 |
| Inhalt | P2B | Der «Megaprompt»: was das Buch verkauft und was nicht, was verboten ist, was Pflicht ist, Aufbau, wie geschrieben wird | `recherche-und-inhalt` Schritt 3 |
| Text | PILOT | Ein vollständiges Musterkapitel in einem einfachen PDF. Mit dem OK der Rest ohne Pause | Der Assistent schreibt; bei langen Büchern Subagenten pro Kapitel |
| Prüfung | ohne Halt | «Ich habe 12 Kapitel geprüft: 0 verbotene Wörter, 0 Wechsel der Anrede, 3 Fakten mit Quellen geprüft» | Suche über die `.md`-Dateien + der `muttersprachlicher-uebersetzer`, wenn es eine andere Sprache ist |
| Palette und Titelbild | P3 | Ein einziges Bild mit 3 Möglichkeiten A, B, C und einer Zeile pro Möglichkeit; dann das gewählte Titelbild mit seiner kleinen Vorschau (wie es auf dem Handy aussieht) | Bildwerkzeug; `cover-und-mockups` |
| PDF | PDF | Das PDF (wenn es unter 50 MB hat) und ein Blatt mit allen Seiten als Vorschaubilder | `werkzeuge/pdf_erstellen.md` (Markdown → HTML → PDF mit dem Browser) |
| Boni | BONUS | Bonus 1 als Muster; mit dem OK der Rest | Gleiche Methode, kürzer |
| Verkaufsseite | L | Wenn verkauft wird: `verkaufsseite` | |
| Lieferung | FINAL | Wo die Enddatei liegt, wie der Kunde sie bekommt, der Link ohne Anmeldung getestet | `werkzeuge/uebergabe.md` |

## Wie der Text geschrieben wird

- **Eine `.md` pro Kapitel** in `arbeiten/<buch>/text/`, mit dem Megaprompt daneben. Jede Seite oder jeder Abschnitt funktioniert für sich; eine Idee pro Abschnitt.
- **Anrede:** die aus dem Datenblatt oder die für den Markt (Sie oder du; für die Schweiz ohne «ß»). Nie gemischt.
- **Was geprüft ist, mit Quelle und Datum.** Werkzeuge, Apps, Abos und Preise Dritter ändern sich: Prüfen Sie sie am Tag des Schreibens auf der offiziellen Seite und notieren Sie das Datum. Was in Monaten veraltet, wird nicht beigebracht.
- **Keine Preise oder Beträge mit Währung** im Buch (sie veralten), außer das Buch handelt davon.
- **Verboten:** was der Megaprompt verbietet (bei Gesundheit, Geld oder Körper: Heilungen, Abnehmzahlen, garantierte Zeiträume). **Pflicht:** der Hinweis überall dort, wo der Megaprompt ihn verlangt.
- **Jedes Kapitel wird vor dem PDF gegen den Megaprompt geprüft:** Suche nach den verbotenen Wörtern, nach der anderen Anrede, nach den versprochenen Zahlen.

## Das PDF (ohne Grafiker)

1. Markdown → HTML mit einem CSS für das Buch (lesbare Schrift, 11 bis 12 Punkt, breite Ränder, Überschriften in der Palette, Kästen für Prompts oder Tipps).
2. HTML → PDF mit dem Browser im Modus ohne Fenster (`chrome --headless --print-to-pdf`), mit dem Titelbild als randloser erster Seite.
3. Inhaltsverzeichnis mit Seitenzahlen und Lesezeichen. Seitenzahlen beim Bauen gesetzt, nie in ein Bild «eingebrannt».
4. Prüfen: dass das PDF sich öffnet, dass jedes Kapitel da ist, dass die Gesamtzahl an Seiten und Prompts mit dem Titelbild übereinstimmt.

`werkzeuge/pdf_erstellen.md` hat die Anleitung und das Grund-CSS, damit der Assistent das Skript in Ihren Ordner schreibt (etwa 60 Zeilen Python mit dem, was Ihr Computer schon hat, plus dem Browser).

## Wenn es ein Geschenk ist (gegen E-Mail)

Derselbe Weg, kürzer: 10 bis 20 Seiten, ein einziges Thema, ein einziges Ergebnis («die Liste der 7 Dinge, die Sie prüfen sollten, bevor …»). P0, P2, PILOT, P3, PDF, FINAL. Lieferung: der Link zum PDF hinter einem Formular, das nach der E-Mail fragt (das macht Ihr E-Mail-Werkzeug, in der EU mit Einwilligung und Bestätigungs-E-Mail), oder direkt über WhatsApp.

## Zeiten, die vorab genannt werden

- Ein Leitfaden mit etwa 60 Seiten Text, mit Titelbild und PDF: ein Arbeitstag des Assistenten, wenn die Antworten schnell kommen.
- Mit einer Illustration pro Seite: 2 oder 3 Tage und Hunderte Bilder (jedes in voller Größe geprüft).
- Der Engpass ist das Warten an den Haltepunkten, nicht die Produktion: kurze Übersichten, eine Entscheidung pro Nachricht.

## Wiederaufnehmen

«Machen wir mit [Buch] weiter» → `status.md` lesen, die Tabelle auf den neuesten Stand bringen und die Übersicht schicken: was erledigt ist, welcher Haltepunkt offen ist, was gebraucht wird.
