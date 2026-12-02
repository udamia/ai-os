---
name: profesion-inmobiliaria
description: Der Alltag eines Immobilienbüros oder Maklers mit seinem Assistenten: Exposés, die verkaufen, Antworten auf Anfragen aus Immobilienportalen und WhatsApp, Besichtigungen planen und bestätigen, Interessenten nachfassen, Berichte an den Eigentümer, Unterlagen für einen Abschluss als Entwurf, Mietverwaltung (Fälligkeiten, Mieterhöhungen, Mieterbeschwerden). Er wird von empezar eingeschaltet, wenn der Beruf Immobilien ist.
---

# Immobilien: keine Anfrage ohne Antwort, keine Besichtigung ohne Bestätigung

Immobiliengeschäfte gehen über die Antwortzeit verloren: Der Interessent, der drei Büros schreibt, geht zu dem, das zuerst und am besten geantwortet hat. Der Assistent beantwortet die wiederholten Fragen, plant Besichtigungen, fasst bei jedem Interessenten nach und berichtet dem Eigentümer.

## Was ich über Ihr Geschäft wissen muss (fragt `empezar`)

- Was Sie machen: Verkauf, Vermietung, Verwaltung, Bewertungen, Neubauprojekte.
- Gebiete und Art der Objekte.
- Provisionen nach örtlicher Praxis und Gesetz und was jede Partei zahlt (in Deutschland gilt bei Vermietung das Bestellerprinzip, beim Kauf von Wohnungen und Einfamilienhäusern die Teilung).
- Welche Unterlagen Sie für eine Vermietung verlangen (Selbstauskunft, Einkommensnachweise, Mietschuldenfreiheit) und für einen Verkauf (Grundbuchauszug, Energieausweis, Teilungserklärung).
- Die Portale, auf denen Sie inserieren und über die Anfragen kommen.
- Wie viele Anfragen pro Woche und wie viele Besichtigungen zu einem Abschluss führen.

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Ein Exposé | Prompt 1: Titel, Beschreibung, die verkauft, harte Fakten, welche Fotos zu machen sind |
| Anfragen aus Portalen und WhatsApp | `whatsapp/mis-respuestas.md`: Verfügbarkeit, Preis, Nebenkosten, Voraussetzungen, Besichtigung vereinbaren |
| Besichtigungen | Bestätigung am Vortag; nach der Besichtigung die Nachfass-Nachricht |
| Interessenten nachfassen | `clientes-privado/seguimiento.csv` mit `proximo_paso`; der Morgenhinweis sagt Ihnen, wem Sie schreiben |
| Bericht an den Eigentümer | Prompt 3: Anfragen, Besichtigungen, was die Leute gesagt haben, was anzupassen ist |
| Unterlagen | Prompt 4: die Liste dessen, was fehlt, und die Nachricht an den Kunden |
| Vermietung | Fälligkeiten und Mieterhöhungen in `cobros.csv`; Mieterbeschwerden mit der Vorlagenantwort und dem Hinweis an den Eigentümer |
| Bewertung | Prompt 5: der Aufbau des Berichts mit Vergleichsobjekten, die Sie ausfüllen |

## Fertige Prompts

**1 · Das Exposé**
> Stell das Exposé für [Art des Objekts] in [Gegend] zusammen: harte Fakten [m², Zimmer, Baujahr, Ausrichtung, Nebenkosten, Zustand, Energieausweis] und was nicht in der Tabelle steht [Licht, Aussicht, Viertel, was in der Nähe ist]. Schreib: 1) einen Titel mit bis zu 60 Zeichen, der das Beste zuerst nennt, 2) die Beschreibung für Portale (120 bis 180 Wörter, für wen es ist, wie es sich dort lebt, ohne leere Adjektive), 3) die Kurzfassung für WhatsApp, 4) die Liste mit 10 Fotos, die zu machen sind, und in welcher Reihenfolge sie gezeigt werden. Nichts erfinden.

**2 · Einem Interessenten antworten**
> Ein Interessent fragt «[einfügen, ohne Namen]» zu [Objekt]. Antworte in 4 Zeilen: die konkrete Antwort (Verfügbarkeit, Preis, Nebenkosten, Voraussetzungen aus dem Datenblatt), eine Frage zur Einordnung (ab wann, wie viele Personen, welche Sicherheit) und das Angebot einer Besichtigung mit zwei Terminvorschlägen.

**3 · Bericht an den Eigentümer**
> Stell mit diesen Daten der letzten 2 Wochen [Anfragen, Besichtigungen, Kommentare der Besucher, Preise ähnlicher Objekte] den Bericht für den Eigentümer von [Objekt] zusammen: was passiert ist, in Zahlen, was die Leute gesagt haben (gruppiert, ohne Namen), wie der Preis im Marktvergleich liegt, und eine konkrete Empfehlung (so lassen, Preis anpassen, Fotos verbessern, kleine Reparaturen). Ehrlicher und respektvoller Ton, eine Seite.

**4 · Unterlagen für einen Abschluss**
> Liste für [Vermietung / Verkauf] von [Art des Objekts] in [Bundesland / Land] die Unterlagen auf, die üblicherweise von jeder Partei verlangt werden, und die Nachricht, mit der ich [Mieter / Käufer / Eigentümer] darum bitte, mit Fristen. Lass, was von örtlichen Vorschriften abhängt, [in Klammern], damit ich es prüfe.

**5 · Aufbau einer Bewertung**
> Stell den Aufbau eines Bewertungsberichts für [Objekt] zusammen: Beschreibung, Verfahren (Vergleichswert, mit der Tabelle, in die ich [N] ähnliche Objekte mit ihren Daten eintrage), Anpassungen, vorgeschlagener Wert mit Spanne und Annahmen. Klare Sprache für den Eigentümer. Die Zahlen trage ich ein.

**6 · Mieterbeschwerde**
> Ein Mieter meldet «[Problem, zum Beispiel: ein Wasserschaden]». Schreib: 1) die Antwort an den Mieter (was getan wird und wann), 2) den Hinweis an den Eigentümer mit dem Vorschlag (wer laut Mietvertrag zahlt, welcher Kostenvoranschlag nötig ist), 3) die Nachricht an den Handwerker, falls nötig. Lösungsorientierter Ton.

## Typische Nachrichten

- **Anfrage über ein Portal:** «Guten Tag! Ja, [Objekt] ist verfügbar. [Kaufpreis / Kaltmiete], Nebenkosten [Betrag], [wichtigste Voraussetzung]. Ab wann brauchen Sie es und für wie viele Personen? Ich kann es Ihnen [Tag und Uhrzeit] oder [Tag und Uhrzeit] zeigen.»
- **Besichtigung bestätigen:** «Ich bestätige die Besichtigung in [Adresse] morgen, [Tag] um [Uhrzeit]. Wir treffen uns vor der Tür. Wenn Sie nicht können, sagen Sie mir hier Bescheid.»
- **Nach der Besichtigung:** «Wie hat Ihnen [Objekt] gefallen? Wenn Sie Interesse haben, schicke ich Ihnen die Unterlagen für die Reservierung; wenn nicht, sagen Sie mir, was Sie suchen, und ich melde mich, wenn etwas Passendes reinkommt.»
- **Fälligkeit der Miete:** «Guten Tag [Name], eine Erinnerung, dass die Miete für [Monat] am [Tag] fällig ist. Betrag: [Betrag]. Zahlungsarten: [Datenblatt].»
- **Mieterhöhung:** «Laut Mietvertrag wird die Miete ab [Monat] auf [Betrag] angepasst ([Index oder Klausel]). Die Einzelheiten hängen an.»

## Was nie gemacht wird

- **Nie Objektdaten erfinden** (m², Nebenkosten, Baujahr, Zustand): Was fehlt, wird erfragt oder bleibt leer.
- **Provisionen, Sicherheiten und Verträge** folgen Gesetz und Praxis dort, wo Sie arbeiten; was der Assistent schreibt, ist ein Entwurf, und der Makler oder der Notar prüft ihn.
- Ein Objekt wird nicht zwei Interessenten versprochen; die Reservierung ist Ihr Ablauf.
- Daten von Mietern, Eigentümern und Bürgen nur in `clientes-privado/`.
- Werbung: keine Fotos anderer Objekte, keine «einmalige Gelegenheit», wenn es keine ist, keine Diskriminierung bei den Voraussetzungen (was das Gesetz verbietet, ist verboten).

## Diese Woche

Tragen Sie jeden aktiven Interessenten mit seinem nächsten Schritt in `seguimiento.csv` ein. Der Morgenhinweis sagt Ihnen jeden Tag, wem Sie schreiben.
