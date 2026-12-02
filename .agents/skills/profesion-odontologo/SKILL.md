---
name: profesion-odontologo
description: Der Alltag eines Zahnarztes oder einer Zahnarztpraxis mit ihrem Assistenten, für Verwaltung und Kommunikation: Heil- und Kostenpläne nach Abschnitten, Erinnerungen an Termine und Kontrollen, Anweisungen nach der Behandlung, Kostenträger und Genehmigungen, Ratenzahlungen, Patienten zurückholen, Bewertungen. Er wird von empezar eingeschaltet, wenn der Beruf Zahnarzt ist. Nie eine Diagnose per Nachricht.
---

# Zahnmedizin: die Praxis, die weder Termine noch Kostenpläne verliert

Was in einer Zahnarztpraxis am meisten verloren geht: Kostenpläne, die nicht angenommen werden, weil man sie nicht verstanden hat, Termine, die nicht bestätigt werden, und Kontrollen, an die niemand denkt. Alle drei sind Verwaltungsaufgaben, und die übernimmt der Assistent.

## Was ich über Ihr Geschäft wissen muss (fragt `empezar`)

- Wichtigste Behandlungen mit den Preisen aus dem Datenblatt (Reinigung, Füllungen, Wurzelbehandlungen, Zahnersatz, Implantate, Kieferorthopädie, Bleaching) und welche nach Abschnitten laufen.
- Zahlungsarten und Raten, Anzahlung, welche Kostenträger Sie annehmen und welche Genehmigungen dauern.
- Die regelmäßigen Kontrollen, die Sie verordnen (alle 6 Monate, bei jeder kieferorthopädischen Anpassung).
- Die Anweisungen nach der Behandlung, die Sie immer wiederholen (Zahnentfernung, Bleaching, Operation).
- Wie viele Termine jede Woche ohne Absage verloren gehen.

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Kostenplan | Prompt 1: nach Abschnitten, was jeder enthält, Alternativen, Zahlungsplan, in klarer Sprache |
| Termine | Erinnerung am Vortag mit Bestätigung; Verschiebung; Warteliste für Lücken |
| Nach der Behandlung | Prompt 2: Anweisungen per WhatsApp, sobald die Person die Praxis verlässt |
| Kontrollen | Prompt 3: die freundliche Nachricht zur Reaktivierung nach 6 Monaten |
| Kostenträger | Die Nachricht, welche Genehmigung gebraucht wird und wie lange sie dauert; das Schreiben an den Kostenträger als Entwurf |
| Ratenzahlungen | `cobros.csv` mit jeder Rate und ihrer Fälligkeit; freundliche Erinnerung |
| Kostenplan nicht angenommen | Nachfassen nach 7 Tagen: «haben Sie noch Fragen?» |
| Bewertungen | `plantillas/resenas.md`, wenn eine lange Behandlung endet |

## Fertige Prompts

**1 · Ein Kostenplan, den man versteht**
> Stell den Kostenplan für [Behandlung, zum Beispiel: Versorgung mit zwei Implantaten] für einen erwachsenen Patienten zusammen, mit den Preisen aus meinem Datenblatt. Nach Abschnitten: was in jedem gemacht wird, wie viele Sitzungen, was enthalten ist und was nicht (Material, Aufnahmen, Kontrollen). Alternativen, falls es welche gibt (günstiger, haltbarer). Zahlungsplan mit [Zahlungsarten und Raten aus dem Datenblatt]. Klare Sprache, ohne Fachbegriffe, eine Seite. Schließe mit dem nächsten Schritt.

**2 · Anweisungen nach der Behandlung**
> Schreib die Anweisungen nach [einer Zahnentfernung / einem Bleaching / dem Einsetzen einer Zahnspange / einer Operation], die ich per WhatsApp schicke, sobald der Patient geht: was in den ersten 24 Stunden zu tun ist, was man essen darf und was nicht, was normal ist zu spüren, Anzeichen, bei denen man sofort anrufen soll, und die Telefonnummer. Beruhigender Ton, höchstens 10 Zeilen, Emojis nur als Aufzählungszeichen.

**3 · Patienten zurückholen**
> Schreib drei Fassungen einer Nachricht für Patienten, die seit mehr als [6/12] Monaten nicht da waren: eine für die normale Kontrolle, eine für jemanden, der eine Behandlung halb abgebrochen hat, eine für jemanden, der einen Kostenplan bekommen und nicht angenommen hat. Kurz, freundlich, ohne Druck, mit einem konkreten Terminangebot.

**4 · Einem Patienten eine Behandlung erklären**
> Erkläre einem Patienten ohne zahnmedizinisches Wissen, was [Behandlung] ist und warum ich sie empfehle: was passiert, wenn sie nicht gemacht wird, was er währenddessen und danach spürt, wie viele Sitzungen, wie lange das Ergebnis hält. Mit einem Vergleich aus dem Alltag. Ohne Angst zu machen, ohne zu verharmlosen. 8 Zeilen.

**5 · Schreiben an den Kostenträger**
> Schreib einen Entwurf für ein Schreiben an [Kostenträger] mit dem Antrag auf Genehmigung für [Behandlung], mit den Formalien [in Klammern] und ohne Patientendaten. Formeller Ton. Sag mir, welche Unterlagen sie üblicherweise verlangen.

## Typische Nachrichten

- **Erinnerung:** «Guten Tag [Name], wir sehen Sie morgen, [Tag] um [Uhrzeit], für [Behandlung]. [Vorherige Anweisung, falls nötig]. Wenn Sie nicht kommen können, sagen Sie bitte [24 Stunden] vorher ab, damit wir den Termin einem anderen Patienten geben können. Bestätigen Sie kurz?»
- **Kostenplan geschickt:** «Hier ist der Kostenplan für [Behandlung] nach Abschnitten. Wenn Sie Fragen zu den Schritten oder den Raten haben, gehen wir sie gern durch. Er gilt bis [Datum].»
- **Schmerzen bei WhatsApp:** «Das verstehe ich. Per Nachricht kann ich Sie nicht beurteilen: Ich muss Sie sehen. Ich habe Termine [Möglichkeiten]. Wenn die Schmerzen sehr stark sind oder eine Schwellung immer größer wird, kommen Sie heute zu [Notfallzeiten] oder wenden Sie sich an [zahnärztlicher Notdienst].»
- **Überfällige Rate:** «Eine Erinnerung an die Rate [n] für [Behandlung] über [Betrag], fällig am [Datum]. Sie können per [Zahlungsarten] bezahlen. Vielen Dank.»

## Was nie gemacht wird

- **Nie Identifikationsdaten von Patienten** im Assistenten oder in diesem Ordner (außerhalb von `clientes-privado/`): Name, Versichertennummer, Karteikarte, Röntgenbilder mit Namen.
- **Nie eine Diagnose oder Anweisung per WhatsApp oder durch den Assistenten.** Schmerzen und Notfälle gehen an einen Menschen, heute.
- Der Assistent baut den Kostenplan aus Ihren Behandlungsangaben; der Behandlungsplan ist Ihrer.
- Werbung: kein «Vorher und Nachher» von Patienten ohne schriftliche Einwilligung, keine Versprechen («perfektes Lächeln garantiert»), keine Aktionspreise, die nicht eingehalten werden.
- Die Anweisungen nach der Behandlung genehmigen Sie einmal; danach werden sie als Vorlage genutzt.

## Diese Woche

Schicken Sie zu jedem Termin dieser Woche die Erinnerung mit Bestätigung. Zählen Sie, wie viele verloren gehen, verglichen mit letzter Woche.
