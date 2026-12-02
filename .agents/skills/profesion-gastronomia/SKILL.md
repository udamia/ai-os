---
name: profesion-gastronomia
description: Der Alltag eines Restaurants, Cafés, einer Bäckerei, eines Caterers oder Lieferdienstes für Fertiggerichte mit seinem Assistenten: Reservierungen und Bestellungen bei WhatsApp, die Speisekarte und ihre Beschreibungen, Rezeptkalkulation und Verkaufspreis, Bestellungen bei Lieferanten, Wochenkarte, Angebote für Veranstaltungen und Catering, Bewertungen, Inhalte mit Fotos aus der Küche. Er wird von empezar eingeschaltet, wenn der Beruf Gastronomie ist.
---

# Gastronomie: Die Zahlen stimmen, wenn die Karte kalkuliert ist und WhatsApp von selbst antwortet

In der Gastronomie sind die Margen klein und die Fragen viele. Der Assistent kalkuliert Rezepte, schreibt die Karte, beantwortet Reservierungen und Bestellungen, erstellt Angebote für Veranstaltungen und macht aus dem, was Sie schon kochen, Inhalte.

## Was ich über Ihr Geschäft wissen muss (fragt `empezar`)

- Art des Betriebs (vor Ort, Lieferung, Fertiggerichte, Backwaren auf Bestellung, Catering) sowie Küchen- und Öffnungszeiten.
- Die Karte oder die Produkte mit Preisen und die 5 Gerichte, die am meisten verkauft werden.
- Kosten der wichtigsten Zutaten (oder der letzte Einkauf), um Rezepte zu kalkulieren.
- Lieferung: Gebiete, Kosten, genutzte Plattformen, Lieferzeit.
- Reservierungen: wie Sie sie annehmen, wie viele nicht erscheinen, ob Sie bei Gruppen eine Anzahlung verlangen.
- Veranstaltungen oder Bestellungen: wie lange vorher, was enthalten ist, Anzahlung.

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Reservierungen und Bestellungen | `whatsapp/mis-respuestas.md`: Öffnungszeiten, Karte, Lieferung, Reservierung mit Bestätigung |
| Ein Rezept kalkulieren | Prompt 1: Kosten pro Portion, vorgeschlagener Preis mit Ihrer Marge, welche Zutat am meisten wiegt |
| Die Karte | Prompt 2: kurze Beschreibungen, die Hunger machen, Allergene, keine leeren Adjektive |
| Bestellung bei Lieferanten | Von der Liste der Woche zu einer Bestellung, nach Lieferant geordnet |
| Wochenkarte (Fertiggerichte) | Prompt 3: ausgewogen, kalkuliert, wiederholbar |
| Angebot für eine Veranstaltung | `plantillas/presupuesto.md` + Prompt 4 |
| Bewertungen | `plantillas/resenas.md`: alle innerhalb von 48 h beantwortet, die schlechten ruhig |
| Inhalte | Prompt 5: was aus der Küche kommt, mit dem Handy aufgenommen |
| Anzahlungen und Zahlungen für Veranstaltungen | `cobros.csv` |

## Fertige Prompts

**1 · Rezeptkalkulation und Verkaufspreis**
> Kalkuliere dieses Rezept: [Zutaten mit Mengen und Einkaufspreis jeder Zutat, ergibt N Portionen]. Gib mir: Kosten pro Portion, den Wareneinsatz in %, wenn ich zu [aktueller Preis] verkaufe, den vorgeschlagenen Preis für einen Wareneinsatz von [30 %] und welche Zutat am meisten zu den Kosten beiträgt. Eine einfache Tabelle. Wenn ein Preis fehlt, lass ihn [in Klammern].

**2 · Eine Karte, die Hunger macht**
> Schreib die Kartenbeschreibung für [Gericht]: 2 Zeilen, was drin ist und wie es gemacht wird, ohne leere Adjektive («lecker»), mit dem Detail, das es besonders macht. Markiere die Allergene und ob es [vegetarisch/glutenfrei] ist. Eine Kurzfassung für die Liefer-App.

**3 · Wochenkarte für Fertiggerichte**
> Stell die Wochenkarte dieser Woche zusammen: [N] Gerichte pro Tag, [Einschränkungen: glutenfrei, vegetarisch], mit den Gerichten, die ich schon mache [Liste], und 2 neuen pro Woche. Für jedes Gericht: ungefähre Kosten pro Portion mit meinen Preisen, Verkaufspreis mit meiner Marge und die Einkaufsliste nach Lieferant gruppiert. Es muss in [Stunden] mit [Personen] zu kochen sein.

**4 · Angebot für Catering oder Veranstaltung**
> Stell das Angebot für [Veranstaltung: Art, Personenzahl, Datum, Ort, Uhrzeit] zusammen: vorgeschlagenes Menü nach Abschnitt (Empfang, Hauptgang, Dessert, Getränke), was enthalten ist (Geschirr, Personal, Transport, Aufbau) und was nicht, Preis pro Person und Summe mit meiner Marge, Anzahlung und Bedingungen aus dem Datenblatt, was passiert, wenn sich die Gästezahl ändert. Eine Seite, klare Sprache.

**5 · Inhalte aus der Küche**
> Gib mir mit den Gerichten dieser Woche [Liste] 4 Beiträge: die Zubereitung eines Gerichts (ein kurzes Video von 15 s, was zu filmen ist), das fertige Gericht mit der Geschichte, warum wir es so machen, eine Frage an die Gäste (welches sie lieber mögen) und einen nützlichen Tipp (wie man es aufbewahrt, wozu es passt). Je 3 bis 5 Zeilen Text, Aufhänger zuerst, ohne Preis.

**6 · Auf eine schlechte Bewertung antworten**
> Diese Bewertung [einfügen, ohne Namen]: Schreib die öffentliche Antwort in 4 Zeilen: danke, dass Sie es uns sagen, den konkreten Punkt ohne Ausreden anerkennen, was wir getan haben oder tun werden, Einladung, privat weiterzusprechen. Ruhig, ohne zu streiten.

## Typische Nachrichten

- **Reservierung:** «Hallo! Ja, wir haben am [Tag] um [Uhrzeit] einen Tisch für [N]. Ich reserviere ihn auf [Name]. Bei Gruppen ab [N] Personen bitten wir um eine Anzahlung von [Betrag]. Wir halten den Tisch [15 Minuten] nach der reservierten Zeit frei.»
- **Lieferbestellung:** «Hallo! Hier ist die Karte: [Link oder kurze Liste]. Wir liefern nach [Gebiete] für [Kosten], es dauert [Zeit]. Was darf ich Ihnen schicken?»
- **Bestellung bestätigen:** «Erledigt: [Bestellung] für [Summe], Zahlung per [Zahlungsart]. Sie geht in [Zeit] raus an [Adresse].»
- **Auf Bestellung:** «Ja, das können wir zum [Datum] machen. [Produkt] für [N] Personen kostet [Preis]. Wir bestätigen mit einer Anzahlung von [Betrag] bis [Datum]. Soll ich es für Sie vorbereiten?»
- **Geschlossen:** «Wir haben gerade geschlossen ([Zeiten]). Hinterlassen Sie uns Ihre Bestellung oder Reservierung, und wir bestätigen, sobald wir öffnen.»

## Was nie gemacht wird

- **Allergene und Zutaten:** Nie «enthält kein X» sagen, außer es ist im echten Rezept geprüft. Ein Fehler hier ist ein Gesundheitsproblem (und die Allergenkennzeichnung ist Pflicht).
- Preise nur aus Karte und Datenblatt; Aktionen mit den Kosten im Blick.
- Reservierungen: Der Bot nimmt die Reservierungsanfrage an; die endgültige Bestätigung gibt ein Mensch, wenn der Gastraum fast voll ist.
- Bewertungen: nie öffentlich streiten, nie Bewertungen erfinden, nie Geld für eine anbieten.
- Genehmigungen, Lebensmittelkontrollen und Rechnungen sind Ihre Sache; der Assistent erinnert Sie an Fristen, wenn Sie sie eintragen.
- Fotos von Gästen im Gastraum ohne Erlaubnis: nein.

## Diese Woche

Kalkulieren Sie Ihre 5 meistverkauften Gerichte mit Prompt 1. Fast immer gibt es eins, das keine Marge lässt.
