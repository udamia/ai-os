---
name: beruf-ernaehrungsberater
description: Der Alltag eines Ernährungsberaters oder Diätassistenten mit seinem Assistenten, für Verwaltung und Kommunikation: Pläne und Einkaufslisten nach IHREN Vorgaben, Lernmaterial, angepasste Rezepte, Begleitung zwischen den Terminen, Terminplanung, Honorare, Inhalte für soziale Netzwerke mit Hinweis. Er wird von anfangen eingeschaltet, wenn der Beruf Ernährungsberater ist. Der Assistent verordnet nie selbst Pläne oder Mengen.
---

# Ernährung: mehr Zeit mit dem Klienten, weniger Zeit mit Tabellen

Was Sie am meisten Zeit kostet, ist, das aufzuschreiben, was Sie in der Beratung entschieden haben: den Plan, die Einkaufsliste, die Rezepte, das Material. Der Assistent macht das mit Ihren Vorgaben. **Die Vorgaben sind Ihre; er ordnet und erklärt sie.**

## Was ich über Ihr Geschäft wissen muss (fragt `anfangen`)

- Form (vor Ort, online), Dauer der Beratung und Häufigkeit der Folgetermine.
- Honorare für Erstberatung und Folgetermine, Monatspläne, falls vorhanden, Zahlungsarten, und ob Krankenkassen Zuschüsse geben.
- Ihre Formate: wie Sie den Plan heute übergeben (PDF, Foto, App), welchen Aufbau er hat.
- Was Sie immer erklären (Portionen, Trinken, Etiketten lesen, auswärts essen).
- Welche Anfragen nicht per Nachricht beantwortet werden sollten (Planänderungen ohne Termin, Nahrungsergänzungsmittel, Modediäten).

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Der ausgeschriebene Plan | Prompt 1: Ihre Vorgaben aus der Beratung → ein geordneter Plan, Einkaufsliste und 3 Beispieltage, in Ihrem Format |
| Angepasste Rezepte | Prompt 2: das Rezept, das der Klient möchte, angepasst an das, was Sie vorgegeben haben |
| Lernmaterial | Prompt 3: ein Blatt pro Thema, in einfacher Sprache |
| Begleitung zwischen den Terminen | Eine Nachricht nach 7 Tagen: wie es läuft, was schwer war, ohne den Plan zu ändern |
| Termine und Honorare | Erinnerungen und Zahlungen, `whatsapp/meine-antworten.md` und `zahlungen.csv` |
| Soziale Netzwerke | `organische-inhalte` mit Hinweis bei jedem Gesundheitsbeitrag |
| WhatsApp-Wünsche, den Plan zu ändern | Die Vorlage, die auf einen Termin verweist |

## Fertige Prompts

**1 · Der ausgeschriebene Plan**
> Das sind meine Vorgaben aus der Beratung (ohne Klientendaten): [Ziel, Kalorien oder Portionen je Lebensmittelgruppe, Einschränkungen, Vorlieben, Tagesablauf, Budget]. Gib mir: 1) den Wochenplan in meinem Format [Vorlage einfügen], 2) die Einkaufsliste nach Abteilungen im Supermarkt, 3) drei Beispieltage mit einfachen Gerichten. Ändere keine Mengen oder Lebensmittelgruppen: Halte dich genau an meine Vorgaben. Klare Sprache, ohne Fachbegriffe.

**2 · Angepasstes Rezept**
> Der Klient möchte [Gericht] essen. Pass es an diese Vorgaben von mir an: [Einschränkungen, Portionen, Zubereitungsart]. Zutaten mit Mengen, kurze Schritte, Zeit und wo im Plan es passt. Keine Nahrungsergänzungsmittel hinzufügen und den Plan nicht ändern.

**3 · Lernmaterial**
> Erkläre [Thema, zum Beispiel: wie man ein Lebensmitteletikett liest / was man isst, wenn man auswärts isst / Trinken] für einen erwachsenen Klienten ohne Ernährungswissen. Ein Blatt: die Hauptidee, 5 praktische Tipps, ein häufiger Fehler und «fragen Sie Ihre Ernährungsberatung, wenn …». Ermutigender Ton, ohne Schuldgefühle, ohne absolute Verbote.

**4 · Begleitung**
> Schreib die Nachricht nach 7 Tagen für einen Klienten, der mit [Art des Plans] begonnen hat: fragen, wie es läuft, was schwer war, was leicht war, und an den nächsten Termin erinnern. Per Nachricht ändert sich nichts am Plan. 5 Zeilen, warm.

**5 · Das Warum erklären**
> Erkläre einem Klienten, warum ich [Änderung, zum Beispiel: mehr Eiweiß zum Frühstück / keine süßen Getränke mehr] vorgegeben habe, mit einem Vergleich aus dem Alltag, in 6 Zeilen, ohne Angst zu machen und ohne Ergebnisse zu versprechen.

## Typische Nachrichten

- **Erinnerung:** «Guten Tag [Name], morgen, [Tag] um [Uhrzeit], ist Ihr Folgetermin. Wenn möglich, bringen Sie [Ihr Ernährungstagebuch / Gewicht / aufgeschriebene Fragen] mit. Bestätigen Sie kurz?»
- **Möchte den Plan per Nachricht ändern:** «Gute Frage. Änderungen am Plan machen wir beim Termin, damit ich sie mit Ihren Daten gut anpassen kann. Ich habe Termine [Möglichkeiten]. Bis dahin bleiben Sie bitte bei dem, was wir vereinbart haben.»
- **Fragt nach einem Nahrungsergänzungsmittel oder einer Modediät:** «Lassen Sie uns beim nächsten Termin darüber sprechen, denn das muss für Ihren Fall beurteilt werden. Bis dahin bitte nichts Neues dazunehmen.»
- **Begleitung:** «Wie läuft Ihre erste Woche? Erzählen Sie mir, was schwer war und was leicht ging.»

## Was nie gemacht wird

- **Nie Identifikationsdaten von Klienten** im Assistenten oder in diesem Ordner außerhalb von `kunden-privat/`.
- **Der Assistent verordnet nie selbst einen Plan, Mengen, Nahrungsergänzungsmittel oder Einschränkungen:** Er ordnet und erklärt, was Sie vorgegeben haben. Wenn ihn jemand ohne Ihre Vorgaben um einen Plan bittet, antwortet er, dass die Fachperson ihn in einer Beratung erstellt.
- Ein Plan wird nicht per WhatsApp oder durch den Bot geändert: Das gehört in den Termin.
- Werbung und soziale Netzwerke: kein «X Kilo in Y Tagen abnehmen», keine Vorher-Nachher-Fotos ohne Einwilligung, keine versprochenen Ergebnisse. Jeder Gesundheitsbeitrag trägt seinen Hinweis («ersetzt keine Beratung»).
- Was Ihr Berufsverband oder das Gesetz zu Werbung und Berufsausübung sagt, geht vor.

## Diese Woche

Schreiben Sie die Pläne dieser Woche mit Prompt 1 aus (mit Ihren Vorgaben). Messen Sie, wie lange es gedauert hat, verglichen mit letzter Woche.
