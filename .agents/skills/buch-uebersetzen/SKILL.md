---
name: buch-uebersetzen
description: Übersetzt einen schon freigegebenen Leitfaden, ein E-Book oder ein langes Dokument in eine andere Sprache, an das Land angepasst (Gesetze, Namen, Apps, die es dort nicht gibt, ohne Preise), in Abschnitten mit Glossar, mit mechanischer Prüfung, Prüfung durch einen muttersprachlichen Lektor, Titelbild in dieser Sprache und PDF. Nutzen Sie ihn, wenn jemand sagt «übersetze [Leitfaden] ins [Sprache]», «bring das Dokument auf Englisch», «mach die Fassung für [Land]», «Titelbilder auf [Sprache]». Zwei Wege: ein Text-PDF mit Titelbild (schnell, um einen Markt zu testen) oder eine illustrierte Ausgabe Seite für Seite.
---

# Ein Buch oder Dokument übersetzen

Übersetzen heißt nicht, Wörter auszutauschen: Es heißt, dass ein Mensch aus diesem Land es liest, als wäre es dort geschrieben worden. Deshalb gibt es ein Glossar, die Anpassung an das Land, eine mechanische Prüfung und einen muttersprachlichen Lektor, der prüft.

## Schritt 0 · 🛑 TL0 · Briefing (ein Bildschirm)

1. **Was übersetzt wird, in welche Sprache, für welches Land.** Dieselbe Sprache ändert sich je nach Land (brasilianisches oder europäisches Portugiesisch; Spanisch aus Mexiko oder Spanien; amerikanisches oder britisches Englisch; Deutsch für Deutschland, Österreich oder die Schweiz).
2. **Der Weg:** A, Text-PDF mit Titelbild (um zu testen, ob der Markt reagiert: schnell und günstig), oder B, illustrierte Ausgabe Seite für Seite (wenn der Markt schon gekauft hat). Standard: A.
3. **Die Quelle:** die am besten geprüfte Fassung, die Sie haben. Wenn Sie in mehrere Sprachen übersetzen, ist es am besten, zuerst eine saubere englische Fassung zu machen und von dieser zu übersetzen («Zwischensprache»): Was veraltet war, wird einmal korrigiert, nicht in jeder Sprache.
4. **Wie der Leser angesprochen wird** (Sie oder du; manche Sprachen haben zwei Formen) und der Titel jedes Kapitels.
5. **Was es schon gibt**, damit nichts doppelt gemacht wird.

## Schritt 1 · Das Glossar der Sprache (🛑 TL1)

`arbeiten/<buch>/uebersetzung/glossar-<sprache>.md`:

- **Anrede** gegenüber dem Leser (und gegenüber der KI, wenn das Buch Prompts enthält: Sie kann anders sein), die Anführungszeichen der Sprache und das Zahlenformat.
- **Feste Beschriftungen** im Buch (TAG 1, «Ergebnis:», «Probieren Sie das:»), im ganzen Buch immer gleich.
- **Eigennamen und Figuren:** eine Tabelle Original → örtlich, derselbe Name im ganzen Buch, Städte aus diesem Land.
- **Landesspezifisches:** Datenschutzrecht und örtliche Behörde, Notrufnummern, «die App Ihrer Bank» statt eines Dienstes, den es dort nicht gibt, örtliches Ausweisdokument. **Keine erfundenen Gesetze, Paragrafen oder Zahlen:** Wenn es keine sichere Entsprechung gibt, allgemein bleiben.
- **Apps und Werkzeuge, die fehlen oder anders sind** in dieser Sprache oder diesem Land (Menüs auf Englisch, nicht verfügbare Funktionen). Was nicht geprüft werden konnte, wird mit «zu prüfen» notiert, und das Buch nutzt die Formulierung «oder ein ähnlicher Name».
- **Keine Preise oder Beträge mit Währung**, auch nicht in Beispielen.

Glossar und Titel werden gezeigt. Wer freigibt: der Inhaber (oder ein Muttersprachler seines Vertrauens).

## Schritt 2 · Übersetzung in Abschnitten

- Abschnitte von bis zu 30.000 Zeichen; ein Subagent pro Abschnitt (oder der Assistent einer nach dem anderen), mit der Anweisung: vor dem Start Glossar und Regeln lesen; **nichts wird hinzugefügt, zusammengefasst oder ausgelassen** (gleiche Überschriften, Listen, Kästen, Prompts und Tabellen wie in der Quelle); es soll muttersprachlich klingen, nicht übersetzt; die Anrede aus dem Glossar.
- Was nicht angefasst wird: der Aufbau des Dokuments (Überschriften, Formatierungszeichen), die Nummerierung, die Dateinamen.

## Schritt 3 · Mechanische Prüfung

- Gleiche Zahl an Überschriften, Listen, Kästen und Prompts wie die Quelle, Datei für Datei (ein kleines Skript zählt sie). Unterschiede = Abschnitt neu machen.
- Verirrte Wörter in der Ausgangssprache (nach den 50 häufigsten suchen).
- Ersatzzeichen (�) und Reste aus dem Ursprungsland (Währungen, Namen von Diensten).

## Schritt 4 · Prüfung als muttersprachlicher Lektor

- Ein Prüfer pro Buch (zwei kurze zusammen; ein langes in zwei Hälften): der Subagent `muttersprachlicher-uebersetzer`, mit angegebenem Land. Er korrigiert in der Datei, er schreibt nicht neu.
- Was er üblicherweise korrigiert: Beträge mit Währung in Beispielen, Beugung von Marken und Namen, Figuren, die ihren Originalnamen behalten haben, gemischtes Geschlecht in der ersten Person (auf eine Form vereinheitlicht), Titel, die zwischen zwei Hälften desselben Buchs abweichen (der Koordinator gleicht sie am Ende an).
- Keine Ausgabedaten, keine Versionsnummern von Chat-Modellen, keine Teamnamen.
- Jeder Prüfer antwortet in 6 Zeilen: was sich geändert hat, mit Zahlen, und **welche Knöpfe oder Namen ungeprüft blieben, App für App.** Das kommt ins Protokoll.

## Schritt 5 · Titelbild (🛑 TL2)

`cover-und-mockups` Schritt 4: das ganze Titelbild an das Bildwerkzeug, mit den genauen Texten in der Sprache; neu gemacht bei echten Fehlern, nicht wegen eines Akzents. Prüfung Buchstabe für Buchstabe, auch der kleinen Schmucktexte (Siegel, Buchrücken).

## Schritt 6 · PDF und Abschluss (🛑 TL3)

- PDF mit Inhaltsverzeichnis, Seitenzahlen und Lesezeichen (`ebook-von-null`, «Das PDF»). Feste Texte des PDF (Inhalt, «Seite») in der Sprache.
- Prüfen: vollständige Lesezeichen, letztes Kapitel vorhanden, kein �, keine Reste aus dem Ursprungsland.
- Ein Blatt mit 6 Seiten als Vorschaubilder, um Zeichen und Zeilenumbrüche zu prüfen.
- Lieferung: der Endordner der Sprache, der Link ohne Anmeldung getestet und die Liste «zu prüfen» (ungeprüfte Knöpfe, zweifelhafte örtliche Namen).

**Mit dem rausgehen, was da ist:** Feinanpassungen pro Land werden gemacht, wenn der Markt reagiert; wenn es nicht verkauft, wird nichts angepasst.

## Weg B · Illustrierte Ausgabe

Wenn der Markt schon gekauft hat: Jede Seite wird im Bildwerkzeug neu gemacht, **mit der Endseite der Quelle als einzigem Bezug** (sie kommt gleich heraus, nur die Sprache ändert sich), ein Pilot aus Titelbild plus 2 Seiten mit OK vor dem Rest, zwei Prüfdurchgänge (das Werkzeug schmuggelt in 10 bis 15 % der Seiten Fehler ein), Seitenzahl beim Bauen des PDF gesetzt, nie ins Bild eingebrannt.

## Regeln

- [ ] Freigegebene Quelle. Nichts wird hinzugefügt, zusammengefasst oder ausgelassen.
- [ ] Keine Preise oder Beträge mit Währung.
- [ ] Nichts aus dem Ursprungsland: Figuren, Gesetze, Dokumente, Dienste.
- [ ] Nichts erfunden: Ohne sichere Angabe für das Land allgemein bleiben.
- [ ] Ganzes Titelbild, keine Flicken.
- [ ] Ungeprüfte Knöpfe notiert.
- [ ] Wenn das Ziel Deutsch ist: eine einzige Anrede (Sie oder du) und eine einzige Variante (Deutschland, Österreich oder Schweiz). Bei Spanisch: argentinisches voseo, neutrales tú oder Spanisch aus Spanien, nur eins. Bei Englisch: amerikanische oder britische Schreibweise, nur eine.
