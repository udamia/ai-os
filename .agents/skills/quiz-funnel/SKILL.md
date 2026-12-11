---
name: quiz-funnel
description: Baut ein Verkaufsquiz (15 bis 25 Bildschirme, die eine Einschätzung geben und in Ihrem Angebot enden) oder ein Einordnungsquiz (8 bis 12 Fragen und dann die Seite), mit dem Ablauf der Bildschirme, den Bildern, dem abgestimmten Angebot und der Messung nach Stufe. Nutzen Sie ihn, wenn jemand sagt «bau ein Quiz», «ein Test für meine Seite», «mach daraus ein Quiz», «wo steigen die Leute im Quiz aus», «miss das Quiz». Zuerst mit einer einfachen Seite bestätigen; ein Quiz vervielfacht, es rettet nicht.
---

# Quiz-Funnel

Ein Quiz verkauft besser als eine Seite, wenn sich das Problem des Kunden «einschätzen» lässt (welcher Hauttyp?, was bremst Sie am Computer?, welcher Plan passt zu Ihnen?), das Produkt im Quiz erklärt wird und der Preis niedrig ist. Wenn diese drei nicht zutreffen, ist es eine Seite mit Fragen, und `verkaufsseite` ist die bessere Wahl.

## Die zwei Bauweisen

| Methode | Wann | Bildschirme |
|---|---|---|
| **1 · Das Quiz verkauft** | Es wird im Quiz erklärt und der Preis ist niedrig | 15 bis 25, direkt zum Angebot und zum Knopf für Zahlung oder WhatsApp |
| **2 · Das Quiz ordnet ein** | Individuelle Leistung, hoher Preis, es braucht ein Gespräch | 8 bis 12 Fragen und dann eine Seite oder WhatsApp mit dem Ergebnis |

Standard: 1, wenn Sie etwas Digitales oder Standardisiertes verkaufen; 2, wenn Sie eine professionelle Leistung verkaufen.

## Haltepunkte

| 🛑 | Was freigegeben wird | Was geschickt wird |
|---|---|---|
| Q0 💲 | Angebotsbriefing: was, an wen, Preis, was NICHT versprochen wird, die Stimme | Das Briefing in der Nachricht (`brief-blickwinkel-angebot`) |
| Q1 | Der Blickwinkel, mit der Stimme des Kunden und der Zerlegung eines Quiz, das in Ihrer Branche schon funktioniert | 5 Zeilen und die Datei |
| Q2 | Der Ablauf der Bildschirme, als Text | `arbeiten/<quiz>/skript.md` |
| Q3 | Die Bildschirme in Handybreite, nach Abschnitt | Bildschirmfotos oder PDF |
| Q4 | Die Bilder der Antwortmöglichkeiten: eins als Muster, dann alle | Bild und Blatt |
| Q5 💲 | Das Angebot abgestimmt mit der Zahlung: Namen, Boni, Garantie und Preis gleich im Quiz und an der Kasse | Kurze Tabelle |
| Q6 | Der Test von Anfang bis Ende | Bericht mit 🟢 und 🔴 |
| Q7 | Veröffentlichen | Mit ausdrücklichem Auftrag |

## Die sieben Abschnitte des Ablaufs (die Reihenfolge zählt, nicht die Zahl der Bildschirme)

1. **Einstieg:** das Versprechen der Anzeige auf Bildschirm 1 wiederholt («Finden Sie in 2 Minuten heraus, welcher …»). Ein Knopf «Starten».
2. **Einordnung:** 1 bis 3 Fragen dazu, wer die Person ist (Alter, Lage, Beruf). Eine gedankliche Frage pro Bildschirm, höchstens 6 Möglichkeiten, jede mit einem eigenständigen Bild.
3. **Schmerzpunkte:** 3 bis 5 Fragen dazu, was gerade passiert. Nach jeweils 3 ein kurzer Bildschirm zur Entlastung («Keine Sorge: 70 % der Menschen, die das antworten, stehen an derselben Stelle, und es gibt eine Lösung»). Nie etwas Medizinisches oder Persönliches als echte Diagnose behaupten.
4. **Wunsch:** 1 oder 2 Fragen dazu, wo die Person hinwill.
5. **Autorität und Beweis:** nur mit überprüfbaren Nachweisen und echten Kundenstimmen mit Erlaubnis. Ohne sie fällt der Abschnitt weg.
6. **Laden und Einschätzung:** ein Bildschirm «Ihre Antworten werden zusammengestellt» (nie «wird analysiert»: Es ist keine klinische Analyse) und das Ergebnis mit eigenem Namen («Ihr Profil: der ordentliche Mensch, der bei der Technik hängen bleibt»), erklärt als Ergebnis der eigenen Antworten.
7. **Angebot:** was enthalten ist, für welches Profil, der Preis, gelesen von Ihrer Kasse (nicht von Hand eingetippt), Garantie, ein einziger Knopf.

Texte: eine einzige, echte Zahl als Beweis von anderen; keine Emojis bei Autorität, Einschätzung und Preis; eine einzige Anrede (Sie oder du).

## Technik (was es zum Laufen bringt)

- Jeder Bildschirm mit einem einzigen Knopf nach vorn. Zwei Wege nach vorn führen dazu, dass Bildschirme übersprungen werden.
- Die Antworten werden in der Browsersitzung gespeichert, und das Ergebnis wird aus ihnen berechnet, nicht zufällig.
- **Der Preis wird von der Zahlungsseite gelesen**, nicht im Quiz geschrieben: So ändert er sich nur an einer Stelle.
- Die Parameter der Anzeige (woher die Person kam) werden bis zum letzten Knopf weitergegeben: Ohne das wissen Sie nicht, welche Anzeige verkauft hat.
- Bilder der Antwortmöglichkeiten: eigenständige Fotos ohne Text oder Bedienoberfläche, dort hochgeladen, wo das Quiz liegt, nie von einer anderen Seite verlinkt.
- Wenn Sie es mit einem Quiz-Werkzeug bauen (es gibt mehrere ohne Programmieren), folgen Sie dessen Baukasten; wenn der Assistent es in HTML baut, eine Datei pro Bildschirm und ein automatischer Test, der jeden Weg durchgeht.
- In der EU: Wenn Sie E-Mail-Adressen sammeln, braucht es eine klare Einwilligung und den Hinweis auf die Datenschutzerklärung.

## Q6 · Der Test vor dem Veröffentlichen

- Das ganze Quiz auf 3 verschiedenen Wegen auf dem Handy durchgehen: keine Fehler, keine toten Knöpfe, das Ergebnis ändert sich mit den Antworten.
- Preisbildschirm: die richtige Zahl und in der Währung des Landes; mit einem Namen mit Umlauten und Anführungszeichen in den Feldern; Zurückgehen und Neuladen macht nichts kaputt.
- Ein echter Testkauf oder eine echte Testeingabe von Anfang bis Ende (mit eigener Karte oder einem Gutschein über 100 %).

## Messen und verbessern (was fast niemand macht)

| Stufe | Ungefähres Ziel |
|---|---|
| Kommt an → startet | ≥ 60 % |
| Beendet das Quiz | ≥ 50 % |
| Hinterlässt seine E-Mail (wenn gefragt) | ≥ 40 % derer, die fertig werden |
| Ergebnis → Zahlungsknopf | ≥ 25 % |
| Zahlung → Kauf | ≥ 10 % |

Entscheidungsregeln, der Reihe nach: Verkäufe pro Besuch optimieren, nicht die Abschlussquote · Ausstieg auf Bildschirm 1 → Bildschirm 1 neu schreiben · Ausstieg in der Mitte → diese Frage wird nicht gebraucht · hohe Abschlussquote und wenig Verkäufe → Einschätzung und Angebot · von E-Mail zu Kauf unter 3 % → das Angebot, nicht die Besucher. **Eine Variable pro Test**, notiert in `arbeiten/<quiz>/tests.csv` (Datum, was A, was B, Kennzahl, Ergebnis, Entscheidung). 2 oder 3 Tage Besucher abwarten, bevor etwas angefasst wird.
