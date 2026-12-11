---
name: beruf-haendler
description: Der Alltag eines Händlers, Ladens oder Großhändlers mit seinem Assistenten: Fragen zu Preis und Bestand bei WhatsApp beantworten, Produktbeschreibungen, Aktionen, die keine Marge verschenken, Bestellungen bei Lieferanten, Bestand und Marge in einer Tabelle, Bewertungen, Produktinhalte, Zahlungen und Versand. Er wird von anfangen eingeschaltet, wenn der Beruf Händler oder Laden ist.
---

# Handel: jede Frage beantwortet und jeder Verkauf mit Marge

In einem Laden lohnt sich der Assistent für drei Dinge: wiederholte Fragen schnell beantworten (Preis, Bestand, Versand), schreiben, was verkauft (Beschreibungen, Aktionen, Beiträge), und die Zahlen griffbereit haben (Marge, Bestand, was Kunden auf Rechnung schulden).

## Was ich über Ihr Geschäft wissen muss (fragt `anfangen`)

- Was Sie verkaufen, wie viele Produkte und ob Sie einen Katalog haben (Tabelle, Onlineshop, gedruckte Preisliste).
- Kanäle: Laden, WhatsApp, Onlineshop, soziale Netzwerke, Marktplätze.
- Versand: Gebiete, Kosten, Lieferzeiten, Abholung im Laden.
- Zahlungsarten, Raten, Rabatte bei Barzahlung oder Menge, Umtauschregel.
- Wichtigste Lieferanten und wie oft Sie nachbestellen.
- Die ungefähre Marge pro Produktgruppe (damit Aktionen kein Geld verschenken).

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| «Was kostet das? Haben Sie das?» | `whatsapp/meine-antworten.md` mit festen Preisen aus Datenblatt und Katalog; Sie bestätigen den Bestand, oder der Ablauf liest Ihre Tabelle |
| Produktbeschreibungen | Prompt 1: Nutzen, Maße, für wen, in Ihrem Ton |
| Aktionen | Prompt 2: mit der Marge im Blick, nie unter Einkaufspreis |
| Bestellungen bei Lieferanten | Prompt 3: von Ihrer Bestandstabelle zu einer geordneten Bestellung |
| Nachbestellen | Ein Hinweis im Morgenhinweis, wenn ein Produkt unter den Mindestbestand fällt (wenn Sie den Bestand in einer Tabelle führen) |
| Bewertungen und Beiträge | `vorlagen/bewertungen.md`, `organische-inhalte` (ein Stück pro Produkt, mit echter Nutzung) |
| Kunden auf Rechnung | `zahlungen.csv` pro Kunde; freundliche Erinnerung |
| Umtausch und Reklamationen | Die Regel aus dem Datenblatt, für alle gleich angewendet; alles Ungewöhnliche an Sie (`reklamationen-und-erstattungen`) |

## Fertige Prompts

**1 · Eine Beschreibung, die verkauft**
> Schreib die Beschreibung von [Produkt] für [Onlineshop / WhatsApp-Katalog / Beitrag]: für wen es ist, welches Problem es löst oder zu welchem Moment es passt, 3 Eigenschaften als Nutzen formuliert, Maße oder technische Angaben, Pflege, was dabei ist. Ton aus meinem Datenblatt. Zwei Fassungen: eine mit 4 Zeilen und eine mit 10. Nicht übertreiben und keine erfundenen Eigenschaften.

**2 · Eine Aktion, die keine Marge verschenkt**
> Ich möchte eine Aktion für [Produkt oder Gruppe] machen, wegen [Grund: ein Anlass, Ladenhüter, eine Neuheit]. Mein Einkaufspreis ist [x], mein Verkaufspreis [y]. Schlag 3 Mechaniken vor (zum Beispiel: 2 für 1 beim Produkt mit zu viel Bestand, ein Bündel mit einem Artikel mit hoher Marge, Mengenrabatt), mit der Marge, die jede lässt, und wie viele Stück ich verkaufen muss, damit es sich lohnt. Text für WhatsApp und für einen Beitrag. Kein «nur noch wenige Stück», wenn es nicht stimmt.

**3 · Bestellung beim Lieferanten**
> Stell mit dieser Bestandstabelle [einfügen: Produkt, aktueller Bestand, Mindestbestand, Verkäufe diesen Monat] die Bestellung bei [Lieferant] zusammen: was zu bestellen ist, wie viel (um [N] Wochen nach den Verkäufen abzudecken), und die E-Mail oder Nachricht an den Lieferanten mit der Bestellung nach Artikelnummer sortiert. Markiere, was unter dem Mindestbestand ist.

**4 · Tabelle für Marge und Bestand**
> Gib mir eine einfache Tabelle, um Bestand und Marge in meinem Laden zu verfolgen: genaue Spalten, Formeln zum Einfügen in Excel oder Sheets (Marge pro Produkt, Umschlag, Hinweis bei Mindestbestand), wie ich sie in 10 Minuten pro Woche aktualisiere, und die 3 Hinweise, die ich jeden Monat prüfen sollte.

**5 · Antwort auf eine Reklamation zu einem Produkt**
> Ein Kunde schreibt: «[einfügen, ohne Namen]». Meine Umtauschregel ist [aus dem Datenblatt]. Schreib die Antwort: anerkennen, die Regel klar anwenden, die konkrete Lösung anbieten (Umtausch, Erstattung, Reparatur) und den nächsten Schritt. Ruhiger Ton, 5 Zeilen, für WhatsApp.

**6 · Produktinhalte**
> Gib mir für [Produkt] 4 Beitragsideen mit echter Nutzung: wie man es benutzt, für wen es ist, ein häufiger Fehler bei der Auswahl, Vorher und Nachher oder ein ehrlicher Vergleich. Jede mit einem Aufhänger, 4 bis 6 Zeilen Text und welches Foto oder Video man mit dem Handy macht. Kein Preis (der geht per Privatnachricht).

## Typische Nachrichten

- **Preis und Bestand:** «Hallo! [Produkt] kostet [Preis]. Wir haben es in [Farben/Größen/Varianten]. Versand nach [Gebiet] [Kosten und Lieferzeit] oder Abholung in [Adresse]. Soll ich Ihnen eins zurücklegen?»
- **Nicht vorrätig:** «Gerade ausverkauft. Neue Ware kommt etwa am [ungefähres Datum]; wenn Sie möchten, sage ich Ihnen sofort Bescheid. In der Zwischenzeit habe ich [Alternative].»
- **Bestellung bestätigen:** «Erledigt: [Produkt × Menge] für [Summe]. Zahlung per [Zahlungsart]. Wir verschicken am [Tag] mit [Versanddienst] und schicken Ihnen die Sendungsnummer.»
- **Kunde auf Rechnung:** «Guten Tag [Name], eine Erinnerung an den offenen Betrag von [Betrag] vom [Datum]. Sie können per [Zahlungsarten] bezahlen. Vielen Dank!»
- **Umtausch:** «Ja, Sie haben [Frist] Zeit, um es mit Kassenbon und unbenutzt umzutauschen. Bringen Sie es vorbei, wann es passt, oder wir vereinbaren eine Abholung.»

## Was nie gemacht wird

- **Preise nur aus Datenblatt oder Katalog.** Der Assistent «schätzt» nie einen Preis und verspricht keinen Rabatt, den Sie nicht gegeben haben.
- **Bestand:** Der Bot bestätigt keinen Bestand, außer er liest Ihre Tabelle in Echtzeit; er sagt «ich bestätige es Ihnen gleich».
- Aktionen mit «nur noch wenige Stück» oder «nur heute» nur, wenn sie stimmen: Das Wettbewerbs- und Verbraucherrecht regelt das, und Kunden merken es.
- Die Umtauschregel gilt für alle gleich; Ausnahmen entscheiden Sie. Bei Onlinekäufen gilt außerdem das gesetzliche Widerrufsrecht.
- Kartendaten werden bei WhatsApp nie erfragt oder gespeichert.
- Rechnungen und Kassieren machen Sie oder Ihr System; der Assistent bereitet vor, er kassiert nicht.

## Diese Woche

Bauen Sie die WhatsApp-Schnellantworten für Ihre 10 meistgefragten Produkte. Zählen Sie, wie viele Fragen Sie mit einem Kürzel beantwortet haben.
