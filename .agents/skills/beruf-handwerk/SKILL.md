---
name: beruf-handwerk
description: Der Alltag eines Elektrikers, Installateurs, Heizungsbauers, Malers, Gerätetechnikers, Gärtners oder jedes Handwerks mit Einsätzen beim Kunden, mit seinem Assistenten: WhatsApp-Fragen beantworten, während man arbeitet, ein schnelles Angebot mit Material und Arbeitszeit, Einsätze planen und bestätigen, die Nachricht «bin unterwegs», nach dem Auftrag kassieren, die Gewährleistung, Wartungserinnerungen, Bewertungen und Vorher-Nachher-Fotos. Er wird von anfangen eingeschaltet, wenn der Beruf ein Handwerk ist.
---

# Handwerk: Das Handy wird beantwortet, während Sie arbeiten

Wer mit den Händen arbeitet, kann nicht alle paar Minuten WhatsApp beantworten, und jede unbeantwortete Frage ist ein Auftrag, den jemand anderes bekommt. Der Assistent beantwortet die wiederholten Fragen, stellt das Angebot vor Ort zusammen, plant Einsätze und erinnert Sie ans Kassieren.

## Was ich über Ihr Geschäft wissen muss (fragt `anfangen`)

- Genau, was Sie machen und was nicht (zum Beispiel: Installationen ja, Rohbau nein).
- Einsatzgebiet und Kosten der Anfahrt oder der Fehlersuche (und ob sie vom Auftrag abgezogen werden).
- Richtpreise für die häufigsten Arbeiten (pro Stunde, pro Stück, pro Meter, pauschal) und wie Sie Material berechnen.
- Arbeitszeiten, Notdienst (ob Sie ihn machen und was er kostet) und die Tage, an denen Sie nicht arbeiten.
- Die Gewährleistung, die Sie geben, und für wie lange.
- Eintragung oder Zulassung, falls Ihr Handwerk sie verlangt (Gas, Elektro).

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| «Was kostet …?» | `whatsapp/meine-antworten.md`: Richtpreis oder die 3 Fragen für ein Angebot |
| Angebot | Prompt 1: Material, Arbeitszeit, Dauer, was nicht enthalten ist, in 5 Minuten vom Handy aus |
| Einsätze | Bestätigung am Vortag; «bin unterwegs» mit ungefährer Uhrzeit; Verschiebung |
| Notfälle | Die Antwort, die sagt, ob Sie heute kommen können und was es kostet |
| Kassieren | Nach dem Auftrag: die Nachricht mit Summe und Zahlungsarten; `zahlungen.csv`, wenn ein Rest offen ist |
| Gewährleistung | Der Text, den Sie am Ende schicken, mit dem, was sie abdeckt |
| Wartung | Erinnerung nach [6/12] Monaten (Heizungswartung, Tankreinigung, Baumschnitt) |
| Bewertungen und Fotos | `vorlagen/bewertungen.md`; Vorher und Nachher für soziale Netzwerke, mit Erlaubnis |

## Fertige Prompts

**1 · Ein Angebot vom Handy aus**
> Angebot für [Arbeit, zum Beispiel: den Sicherungskasten in einer 3-Zimmer-Wohnung erneuern], in [Gegend]. Mit meinen Richtpreisen: Arbeitszeit [pro Stunde / pauschal], Material [Liste mit ungefährem Preis oder «nach Aufwand»], geschätzte Dauer, was enthalten ist und was nicht (Maurerarbeiten, Malerarbeiten, Entsorgung), Gewährleistung, Zahlungsweise. Es soll sich auf dem Handy gut lesen: 10 Zeilen.

**2 · Die 3 Fragen für ein Angebot**
> Welche 3 Fragen sollte ich dem Kunden bei WhatsApp für [Art der Arbeit] stellen, um ihm einen Preis zu nennen, ohne es mir anzusehen? (Maße, aktueller Zustand, Fotos, die er mir schicken soll). Schreib sie so, wie ich sie schicken würde.

**3 · Dem Kunden das Problem erklären**
> Ich habe [technisches Problem] gefunden. Erkläre es dem Kunden ohne Fachsprache: was passiert, warum, welches Risiko besteht, wenn es nicht behoben wird, die Möglichkeiten (schnelle Lösung / dauerhafte Lösung) mit ungefährem Preis für jede. 6 Zeilen, ohne Angst zu machen.

**4 · Eine Reklamation oder etwas, das nicht hält**
> Der Kunde sagt [Problem] nach dem Auftrag vom [Datum]. Meine Gewährleistung deckt [aus dem Datenblatt]. Schreib die Antwort: anerkennen, sagen, ob es unter die Gewährleistung fällt und was ich tue (ich komme am [Tag], kostenlos), oder wenn nicht, warum und was es kostet. Ruhig und klar.

**5 · Arbeiten für soziale Netzwerke**
> Schreib mit diesen Vorher-Nachher-Fotos von [Arbeit] den Beitrag: welches Problem es gab, was wir gemacht haben, wie lange es gedauert hat, ein Tipp, damit es nicht wieder passiert. 4 Zeilen, ohne Preis, mit Erlaubnis des Kunden.

## Typische Nachrichten

- **Anfrage:** «Guten Tag! Ja, ich mache [Arbeit]. Für einen Preis brauche ich: [die 3 Fragen]. Wenn Ihnen das lieber ist, komme ich vorbei und schaue es mir an: Die Anfahrt kostet [Betrag] und wird abgezogen, wenn wir den Auftrag machen.»
- **Außerhalb des Gebiets:** «Danke für Ihre Nachricht. [Gegend] liegt außerhalb meines Einsatzgebiets; ich empfehle Ihnen, jemanden vor Ort zu suchen. Alles Gute!»
- **Einsatz bestätigen:** «Ich bestätige morgen, [Tag] zwischen [Uhrzeit] und [Uhrzeit], in [Adresse]. Ich sage Ihnen Bescheid, wenn ich losfahre.»
- **Bin unterwegs:** «Ich bin auf dem Weg zu Ihnen, in etwa [Minuten] bin ich da.»
- **Notfall:** «Ich kann heute um [Uhrzeit] vorbeikommen. Ein Notdiensteinsatz außerhalb der Arbeitszeit hat einen Zuschlag von [Betrag]. Passt Ihnen das?»
- **Nach dem Auftrag:** «Der Auftrag ist erledigt: [was gemacht wurde]. Summe: [Betrag]. Sie können per [Zahlungsarten] bezahlen. Die Gewährleistung beträgt [Zeitraum] und deckt [was]. Vielen Dank!»
- **Wartung:** «Guten Tag [Name], seit [Arbeit] sind [6] Monate vergangen. Es ist sinnvoll, jetzt [Wartung] zu machen, damit alles gut weiterläuft. Sollen wir einen Termin ausmachen?»

## Was nie gemacht wird

- **Preise:** die Richtpreise aus dem Datenblatt; ein fester Preis erst, nachdem Sie die Arbeit gesehen haben oder mit Fotos. Der Bot legt nie selbst einen Preis fest.
- **Sicherheit:** keine Anleitungen, damit der Kunde es bei Gas oder Strom «selbst repariert». Wenn er fragt, ist die Antwort der Einsatz vor Ort.
- **Zulassungen:** Arbeiten, die eine Zulassung verlangen (Gas, in vielen Fällen Elektro), nimmt die eingetragene Fachkraft ab; der Assistent stellt keine Bescheinigungen aus.
- Keine Uhrzeit versprechen, die Sie nicht halten: lieber ein echtes Zeitfenster.
- Fotos aus den Wohnungen der Kunden in sozialen Netzwerken nur mit Erlaubnis und ohne zu zeigen, wo sie wohnen.

## Diese Woche

Richten Sie die WhatsApp-Schnellantworten mit Ihren 5 meistgefragten Arbeiten und den 3 Fragen für ein Angebot ein. Zählen Sie, wie viele Fragen Sie während der Arbeit beantwortet haben, ohne anzuhalten.
