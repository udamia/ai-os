---
name: beruf-berater
description: Der Alltag eines selbstständigen Beraters, Unternehmensberaters oder Mentors mit seinem Assistenten: Erstanalyse, ein Angebot, das abschließt (das Problem des Kunden in seinen Worten), Angebote pro Projekt oder Monatspauschale, Protokolle und Nachverfolgung jedes Kunden, Berichte, die man versteht, Vorbereitung von Besprechungen, Interessentenliste, Zahlungen nach Meilensteinen und Inhalte, die Urteilsvermögen zeigen. Er wird von anfangen eingeschaltet, wenn der Beruf Berater ist.
---

# Beratung: Urteilsvermögen verkaufen, nicht Stunden

Ein Berater lebt von drei Dokumenten: dem Angebot, das abschließt, dem Bericht, den man versteht, und dem Protokoll, das Ordnung hält. Und von einer Gewohnheit: nachfassen. Der Assistent macht die drei Dokumente und vergisst das Nachfassen nicht.

## Was ich über Ihr Geschäft wissen muss (fragt `anfangen`)

- Wozu Sie beraten, welche Art von Kunden (Größe, Branche) und welches typische Ergebnis Sie erreichen.
- Wie Sie abrechnen (Projekt, monatlich, Stunde, erfolgsabhängig) und was jedes Format enthält.
- Ihre Methode in 3 bis 5 Schritten (die, die Sie bei jedem Kunden wiederholen): Das ist Ihr «Verfahren mit Namen».
- Ihre Vorlagen: Angebot, Bericht, Protokoll.
- Wie viele Angebote Sie pro Monat schicken und wie viele abschließen.

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Erstes Gespräch | Prompt 1: der Leitfaden mit Fragen für die Analyse |
| Angebot | Prompt 2: am selben Tag wie das Gespräch, mit seinem Problem in seinen Worten |
| Protokoll jeder Besprechung | `besprechung-zusammenfassen` → `vorlagen/besprechungsprotokoll.md`, mit wer was macht |
| Monats- oder Abschlussbericht | Prompt 3: die Zusammenfassung in 3 Sätzen, was gemacht wurde, was erreicht wurde, was als Nächstes kommt |
| Interessentenliste | `kunden-privat/nachfassen.csv`: Interessent, Angebot geschickt, Nachfassen nach 3 und 7 Tagen |
| Eine Besprechung vorbereiten | Prompt 4: letzte E-Mails und vorherige Protokolle → was mitbringen, worum bitten |
| Zahlungen nach Meilensteinen | `zahlungen.csv` |
| Inhalte | Prompt 5: eine Idee pro Woche, die Urteilsvermögen zeigt, ohne die ganze Methode zu verschenken |

## Fertige Prompts

**1 · Die Erstanalyse**
> Stell den Fragenleitfaden für das erste Gespräch mit einem möglichen Kunden aus [Branche] zusammen, der wegen [scheinbares Problem] kommt: 12 Fragen der Reihe nach (aktuelle Lage mit Zahlen, was er versucht hat, was ihm schwerfällt, was passiert, wenn sich nichts ändert, wer entscheidet, Zeitrahmen und Budget), mit dem, worauf ich bei jeder Antwort hören sollte. Und die 3 Anzeichen, dass er kein Kunde für mich ist.

**2 · Das Angebot, das abschließt**
> Stell mit diesen Notizen aus dem Gespräch [einfügen] das Angebot zusammen: 1) Analyse seiner Lage in seinen eigenen Worten, 2) was wir erreichen werden (ein konkretes, messbares Ergebnis), 3) wie: meine Methode in [N] Schritten mit dem, was in jedem passiert, 4) Lieferungen und Zeiten, 5) was ich von ihm brauche, 6) Investition [aus dem Datenblatt oder in Klammern] und Zahlungsbedingungen, 7) nächster Schritt mit Datum. Ein bis zwei Seiten, professionell, ohne Füllstoff.

Die «Analyse in seinen eigenen Worten» ist das, was abschließt: Der Kunde fühlt sich gehört.

**3 · Ein Bericht, den man versteht**
> Daten des Zeitraums [einfügen: was gemacht wurde, Kennzahlen, Vergleich]. Stell den Bericht für den Kunden zusammen: 1) Zusammenfassung in 3 Sätzen ohne Fachsprache, 2) was gemacht wurde, 3) welche Ergebnisse es gab und warum, 4) was wir angepasst haben, 5) Plan für den nächsten Zeitraum, 6) was ich von ihm brauche. Eine Seite. Der Kunde ist kein Techniker: Jede Kennzahl wird erklärt oder weggelassen.

**4 · Die Besprechung vorbereiten**
> Morgen habe ich eine Besprechung mit [Kunde]. Sag mir mit den vorherigen Protokollen [einfügen] und diesen E-Mails [einfügen] in 10 Zeilen: was auf jeder Seite offen ist, was ich mitbringen muss, worum ich ihn bitten muss, welches Thema schwierig werden kann und wie ich es angehe, und die 3 Fragen, mit denen ich die Besprechung eröffne.

**5 · Inhalte, die Urteilsvermögen zeigen**
> Gib mir für [mein Thema] 4 Beiträge für diese Woche: einen Fehler, den ich bei [Art von Kunde] oft sehe, und wie ich ihn vermeide, einen kleinen Fall (anonymisiert) mit Vorher und Nachher, eine Frage, die ich bei einer Analyse immer stelle, und warum, und eine begründete Meinung zu [Trend]. Je 5 bis 8 Zeilen, Aufhänger zuerst, bei 3 von 4 ohne Verkauf.

**6 · Advocatus Diaboli**
> Das ist meine Empfehlung für [Kunde]: [einfügen]. Spiel den Advocatus Diaboli: 5 Gründe, warum sie scheitern könnte, welche Information mir fehlt, um sicher zu sein, und was ein Wettbewerber von mir ihm sagen würde. Nichts beschönigen.

## Typische Nachrichten

- **Nach dem ersten Gespräch:** «Danke für Ihre Zeit heute. Wie vereinbart schicke ich Ihnen das Angebot am [Datum]. Wenn vorher etwas aufkommt, schreiben Sie mir einfach.»
- **Nachfassen zum Angebot (Tag 3):** «Guten Tag [Name], konnten Sie sich das Angebot schon ansehen? Wenn etwas anzupassen ist oder Sie eine Frage haben, gehen wir es gern in 15 Minuten durch, wann es Ihnen passt.»
- **Nachfassen (Tag 7, letztes Mal):** «Ich schreibe Ihnen ein letztes Mal dazu, um Sie nicht zu stören: Wenn es gerade nicht der richtige Zeitpunkt ist, verstehe ich das, und ich bin da, wenn Sie mich brauchen. Wenn doch, können wir starten, wann Sie möchten.»
- **Zahlung für einen Meilenstein:** «Wir haben [Meilenstein] abgeschlossen. Anbei die Rechnung über [X %] für [Betrag], fällig am [Datum].»

## Was nie gemacht wird

- **Kundendaten und ihre Zahlen nur in `kunden-privat/`.** In Inhalten werden Fälle anonymisiert, und mit Erlaubnis, wenn sie erkennbar sind.
- **Nie ein Ergebnis versprechen, das Sie nicht in der Hand haben**, in einem Angebot; versprechen Sie die Arbeit und schätzen Sie das Ergebnis mit Annahmen.
- Empfehlungen, die Geld, Steuern oder Rechtliches eines Kunden betreffen, werden mit der zuständigen Fachperson geprüft.
- Vertraulichkeit: Was ein Kunde Ihnen erzählt, fließt nicht in die Inhalte oder das Angebot eines anderen Kunden.
- Der Assistent bereitet vor; die endgültige Empfehlung und die Unterschrift sind Ihre.

## Diese Woche

Schicken Sie das Angebot am selben Tag wie das Gespräch, mit Prompt 2. Antwortgeschwindigkeit schließt mehr Geschäfte ab als der Preis.
