---
name: beruf-tierarzt
description: Der Alltag einer Tierarztpraxis, eines Hundesalons oder eines Zoofachhandels mit Behandlungsraum mit ihrem Assistenten, für Verwaltung und Kommunikation: Termine und Erinnerungen an Impfungen und Entwurmungen, Anweisungen für den Halter nach dem Besuch, Kostenvoranschläge für Operationen und Behandlungen nach Abschnitten, Zahlungen, WhatsApp-Antworten (Notfälle, Zeiten, Preise), Lernmaterial für Halter, Bewertungen und Inhalte. Er wird von anfangen eingeschaltet, wenn der Beruf Tierarzt ist. Nie eine Diagnose per Nachricht.
---

# Tierarztpraxis: Erinnerungen, die Patienten bringen, und ein WhatsApp, das die Sprechstunde nicht unterbricht

In einer Tierarztpraxis ist der Kalender das Geschäft: Impfungen, Entwurmungen, Kontrollen. Der Assistent führt diesen Kalender, beantwortet die wiederholten Fragen und erstellt Kostenvoranschläge, die Halter verstehen. **Die tierärztliche Arbeit ist Ihre: nie eine Diagnose bei WhatsApp.**

## Was ich über Ihr Geschäft wissen muss (fragt `anfangen`)

- Leistungen und Preise: Untersuchung, Impfungen, Entwurmung, Kastration, häufige Operationen, Fellpflege, stationäre Aufnahme, Hausbesuche (in Deutschland nach der GOT).
- Sprechzeiten, Notdienst außerhalb der Zeiten (ob Sie ihn machen und was er kostet; wenn nicht, wohin Sie verweisen).
- Der Gesundheitsplan, dem Sie folgen (Impfplan nach Tierart und Alter), für die Erinnerungen.
- Zahlungsarten, Raten bei Operationen, Anzahlung.
- Die Anweisungen nach dem Besuch, die Sie am häufigsten wiederholen (nach einer Operation, Parasitenmittel, Futter).

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Erinnerungen an Impfung und Entwurmung | `kunden-privat/nachfassen.csv` pro Patient (Name des Tieres und des Halters): `naechster_schritt` = «Impfung X», `naechstes_datum`; der Morgenhinweis bringt sie, und die Nachricht geht als Entwurf raus |
| Termine | Bestätigung am Vortag; Fellpflege mit Abholzeit |
| Nach dem Besuch | Prompt 1: klare Anweisungen für den Halter, sobald er geht |
| Kostenvoranschlag für Operation oder Behandlung | Prompt 2: nach Abschnitten, was enthalten ist, Zahlungsplan |
| Notfälle bei WhatsApp | Die Vorlage: was jetzt zu tun ist und wohin; nie diagnostizieren |
| Lernmaterial | Prompt 3: ein Blatt pro Thema (neuer Welpe, älteres Tier, Läufigkeit, Silvester) |
| Zahlungen | `zahlungen.csv` |
| Bewertungen und soziale Netzwerke | `vorlagen/bewertungen.md`; `organische-inhalte` mit Patienten (mit Erlaubnis des Halters) |

## Fertige Prompts

**1 · Anweisungen nach dem Besuch**
> Schreib die Anweisungen für den Halter nach [Kastration / Impfung / Behandlung X] von [Tierart, Alter]: was in den ersten 24 bis 48 Stunden zu tun ist, Medikamente mit Uhrzeiten [in Klammern, die trage ich ein], was gefüttert wird, was normal ist, Anzeichen, bei denen man sofort anruft, und die Telefonnummer. Beruhigender Ton, höchstens 10 Zeilen, für WhatsApp.

**2 · Ein Kostenvoranschlag, den der Halter versteht**
> Stell mit meinen Preisen den Kostenvoranschlag für [Eingriff] bei [Tierart, Größe, Alter] zusammen: was enthalten ist (Voruntersuchungen, Narkose, stationäre Aufnahme, Medikamente, Kontrollen), was nicht, wie viele Besuche, Zahlungsplan [aus dem Datenblatt] und was passiert, wenn während des Eingriffs etwas auftritt. Klare Sprache, ohne Angst zu machen, ohne zu verharmlosen. Eine Seite.

**3 · Material für Halter**
> Erkläre [Thema, zum Beispiel: wie man das Zuhause auf einen Welpen vorbereitet / Pflege eines älteren Hundes / Hitzschlag / Angst vor Feuerwerk] für einen Halter ohne Vorwissen: 5 praktische Tipps, 3 häufige Fehler, Warnzeichen und wann man kommen sollte. Ein Blatt, freundlicher Ton. Keine Anweisungen zu Medikamenten.

**4 · Erinnerungsplan**
> Bau mit dem Gesundheitsplan, den ich dir gebe [Impfungen und Entwurmungen nach Tierart und Alter], die Erinnerungstabelle: was, wann (Wochen oder Monate nach der vorherigen) und die kurze Nachricht für den Halter zu jeder. Ich trage sie pro Patient in nachfassen.csv ein.

**5 · Patienten zurückholen**
> Schreib zwei Nachrichten für Halter, die seit mehr als 12 Monaten nicht da waren: eine für die jährliche Kontrolle mit Impfung, eine für jemanden, der eine Behandlung nicht abgeschlossen hat. Kurz, mit Zuneigung zum Tier (nenne seinen Namen), ohne Druck, mit einem Terminangebot.

## Typische Nachrichten

- **Termin:** «Hallo! Wir haben einen Termin für [Name des Tieres] am [Tag] um [Uhrzeit]. Bitte bringen Sie es [nüchtern / an der Leine / in der Transportbox] mit. Bestätigen Sie kurz?»
- **Erinnerung an eine Impfung:** «Guten Tag [Name], bei [Tier] ist diese Woche die Impfung [X] fällig. Sollen wir einen Termin vereinbaren? Sie kostet [Preis].»
- **Notfall bei WhatsApp:** «Wenn [Tier] [ernstes Anzeichen] hat, warten Sie nicht: Bringen Sie es sofort zu [Adresse] oder in [tierärztliche Notdienstklinik, 24 Stunden]. Per Nachricht kann ich es nicht beurteilen. Auf dem Weg: [eine sichere, allgemeine Anweisung, etwa ruhig und warm halten].»
- **Fellpflege:** «[Tier] ist fertig, Sie können es ab [Uhrzeit] abholen. Es kostet [Preis], Zahlung per [Zahlungsarten].»
- **Nach dem Besuch:** «Hier die Anweisungen für [Tier]: [Prompt 1]. Wenn Ihnen etwas merkwürdig vorkommt, schreiben Sie mir.»

## Was nie gemacht wird

- **Nie Diagnose oder Medikamente bei WhatsApp oder durch den Assistenten.** Dosierungen, Arzneimittel und Behandlungen sind Ihre Sache, in der Sprechstunde.
- **Halterdaten nur in `kunden-privat/`.** Der Name des Tieres darf in Nachrichten vorkommen; Name und Adresse des Halters nicht in sozialen Netzwerken.
- Notfälle: Der Bot gibt sie sofort weiter (die rote Liste in `whatsapp/ablaeufe/` enthält «blutet», «atmet nicht», «Krampfanfall», «Gift», «angefahren»); ein Mensch antwortet.
- Werbung: keine Fotos von Patienten ohne Erlaubnis des Halters, keine Heilversprechen.
- Rezepte und Bescheinigungen (Impfpass, Heimtierausweis für Reisen) unterschreiben Sie; der Assistent bereitet das Format vor.

## Diese Woche

Tragen Sie die anstehenden Impfungen der Patienten dieses Monats in `nachfassen.csv` ein. Der Morgenhinweis sagt Ihnen jeden Tag, wen Sie erinnern sollen.
