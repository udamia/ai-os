---
name: beruf-rechtsanwalt
description: Der Alltag eines Anwalts oder einer Kanzlei mit ihrem Assistenten: Verträge prüfen, Akten mit Zeitleiste und Fristen zusammenfassen, Schriftsätze und Mahnschreiben entwerfen, Juristendeutsch für den Mandanten übersetzen, Verhandlungen vorbereiten, Recherche als Ausgangspunkt, Honorare und Fallverfolgung. Er wird von anfangen eingeschaltet, wenn der Beruf Anwalt ist. Was dieser Skill verbietet, gilt vor jeder Bitte.
---

# Anwalt: weniger Stunden mit Akten, mehr Stunden mit der Arbeit als Anwalt

Der Assistent ist besonders gut in dem, was am meisten Zeit kostet: lange Dokumente lesen, mit formellem Aufbau schreiben und Juristendeutsch in einfache Sprache übersetzen. Der Schlüssel: Sagen Sie ihm immer, für welche Partei Sie arbeiten und welche Rolle er einnimmt.

## Was ich über Ihr Geschäft wissen muss (fragt `anfangen`)

- Die Rechtsgebiete, in denen Sie tätig sind (Familie, Arbeit, Handel, Straf, Immobilien …), und der Gerichtsbezirk.
- Wie Sie abrechnen (Erstberatung, nach RVG, Pauschale je Abschnitt, Stundensatz, monatliches Mandat) und was jeweils enthalten ist.
- Die Fristen, die Ihnen am meisten Sorgen machen, und wie Sie sie heute verfolgen (Kalender, Tabelle, Kanzleisoftware).
- Die Schriftsatz- und Vertragsvorlagen, die Sie schon nutzen (sie kommen anonymisiert nach `referenzen/`: Sie sind Ihre beste Anweisung).
- Die offiziellen Quellen Ihres Rechtsraums (Gesetzblatt, Rechtsprechungsdatenbanken), damit der Assistent Sie zum Prüfen dorthin schickt.

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Ein Vertrag zum Prüfen | Prompt 1: riskante Klauseln für Ihre Partei, fehlende, alternative Formulierungen, in einer Tabelle |
| Eine übernommene oder alte Akte | Prompt 2: Zeitleiste, Position jeder Partei, offene Fristen, mit der Seite jedes Fakts |
| Die E-Mail an den Mandanten zu seinem Fall | Prompt 5: in einfacher Sprache, ohne Ergebnisse zu versprechen, als Entwurf |
| Fristen und Termine | `kunden-privat/aufgaben.md` mit «· faellig JJJJ-MM-TT» (faellig = fällig am; das Wort behalten, das Programm sucht danach); der Morgenhinweis bringt sie |
| Honorare | Angebot mit `vorlagen/angebot.md` nach Abschnitten; Zahlungen in `zahlungen.csv` |
| Eine Verhandlung vorbereiten | Prompt 6: Fragen, das Kreuzverhör der Gegenseite, Schwachstellen |
| Mahnschreiben | Prompt 4, zwei Fassungen (bestimmt und versöhnlich) |
| Ein neues Thema recherchieren | Prompt 7: die Landkarte aus Gesetzen und Rechtsprechung, zum Prüfen in den offiziellen Datenbanken |

## Fertige Prompts

**1 · Vertragsprüfung mit dem Blick eines Anwalts**
> Handle als prüfender Anwalt. Ich gebe dir einen Vertrag vom Typ [zum Beispiel: Gewerbemietvertrag]. Mein Mandant ist der [Mieter/Vermieter]. Markiere: 1) die Klauseln, die für meinen Mandanten riskant sind, und warum, 2) die Klauseln, die bei diesem Vertragstyp üblich sind und hier fehlen, 3) eine alternative Formulierung für jede riskante Klausel. Tabelle mit drei Spalten: Klausel, Risiko, vorgeschlagene Formulierung. Vertrag: [einfügen]

Sagen Sie ihm immer, welche Partei Sie vertreten: Die Prüfung ändert sich vollständig.

**2 · Zusammenfassung einer langen Akte**
> Ich lade eine Akte mit [N] Seiten hoch. Gib mir: 1) eine Zeitleiste der Verfahrensschritte mit Datum, 2) eine Zusammenfassung der Position jeder Partei in 5 Zeilen, 3) die Liste der offenen oder bald ablaufenden Fristen. Bei jedem wichtigen Fakt muss stehen, auf welcher Seite des Dokuments er steht, damit ich es schnell prüfen kann.

**3 · Entwurf eines Schriftsatzes**
> Entwirf einen [Art des Schriftsatzes] an [Gericht und Bezirk]. Sachverhalt: [Zusammenfassung]. Unsere Strategie: [Hauptargumente]. Formeller Ton für das Gericht und klassischer Aufbau: Antrag, Sachverhalt, rechtliche Würdigung. Wichtig: Lass jede Information, die dir fehlt, [in Klammern]; erfinde keine Tatsachen, Gesetze oder Zitate.

Das abschließende «erfinde nicht» ist in der juristischen Arbeit entscheidend: Es zwingt ihn, die Lücken zu markieren, statt sie zu füllen.

**4 · Mahnschreiben im richtigen Ton**
> Entwirf ein Mahnschreiben, das [Partei] auffordert, [Pflicht] innerhalb von [Frist] zu erfüllen. Kontext: [kurzer Sachverhalt]. Bestimmter und professioneller Ton, ohne unnötige Adjektive und ohne mehr Strategie zu verraten als nötig. Schließe mit dem passenden Hinweis auf die Folgen. Lass die Formalien [in Klammern]. Gib mir zwei Fassungen: eine bestimmtere und eine versöhnlichere.

**5 · Übersetzung in einfache Sprache für den Mandanten**
> Übersetze dieses [Urteil/diesen Vertrag/diesen Beschluss] in einfache Sprache für meinen Mandanten, der kein Jurist ist. Format: 1) was passiert ist, in 3 Punkten, 2) was es konkret für ihn bedeutet, 3) nächste Schritte und Fristen. Herzlicher und beruhigender Ton, aber ohne Ergebnisse zu versprechen. Text: [einfügen]

Aus einem Telefonat von 40 Minuten wird eine E-Mail von 2 Minuten.

**6 · Vorbereitung einer Verhandlung**
> Ich bereite eine Verhandlung vom Typ [Typ] in einem Fall vor, in dem ich [Partei] vertrete. Wichtige Fakten: [Zusammenfassung]. Gib mir: 1) die 10 nützlichsten Fragen an [Zeugen/Sachverständigen], vom Allgemeinen zum Konkreten, 2) die Fragen, die die Gegenseite wahrscheinlich stellen wird, 3) die Schwachpunkte unserer Position, die ich abgedeckt haben sollte.

Nutzen Sie den Assistenten als gegnerischen Anwalt, um Ihre Schwachstellen vor der Gegenseite zu finden.

**7 · Recherche als Ausgangspunkt**
> Ich recherchiere einen Fall im [Rechtsgebiet] in [Rechtsraum]. Gib mir die Landkarte: 1) den anwendbaren Rechtsrahmen, 2) die wichtigsten Linien der Rechtsprechung zu [Frage], 3) die typischen Argumente beider Seiten, 4) was ich in den offiziellen Datenbanken suchen sollte, um jeden Punkt zu prüfen. Sag mir, wie sicher du dir bei jedem Punkt bist und was veraltet sein kann: Ich nutze deine Antwort als Wegweiser, nicht als zitierfähige Quelle.

## Typische Nachrichten (Entwurf, Ton aus dem Datenblatt)

- **Neue Anfrage:** «Danke für Ihre Nachricht. Um Sie einschätzen zu können, brauche ich: [was passiert ist, wann, welche Unterlagen Sie haben]. Die Erstberatung ist [wie im Datenblatt]. Passt Ihnen [Tag und Uhrzeit]?»
- **Stand des Falls:** «Guten Tag [Name], ein Zwischenstand zu Ihrem Fall: [was passiert ist, in 2 Zeilen]. Als Nächstes: [Schritt und Frist]. Sie müssen im Moment nichts tun.»
- **Honorare:** «Eine Erinnerung an die Zahlung für den Abschnitt [X] über [Betrag], wie vereinbart. Zahlungsarten: [Datenblatt].»
- **Unterlagen:** «Damit es weitergeht, brauche ich: [Liste]. Sie können sie mir bis [Datum] per [Kanal] schicken.»

## Was nie gemacht wird

- **Nie echte Mandantendaten einfügen, ohne sie zu anonymisieren.** Erfundene Namen und Beträge ergeben dasselbe Ergebnis. Die Verschwiegenheitspflicht gilt auch bei einem Werkzeug.
- **Kein Zitat eines Urteils, Paragrafen oder Gesetzes kommt in einen Schriftsatz, ohne in der offiziellen Datenbank geprüft zu sein.** Der Assistent kann falsch zitieren oder etwas erfinden.
- Der Assistent berät keinen Mandanten direkt: Alles bleibt Entwurf, und Sie prüfen es.
- Aus dem Assistenten heraus wird nichts über das elektronische Anwaltspostfach oder ein Justizportal eingereicht, und es werden keine Passwörter für diese Systeme gespeichert.
- Strategie, die Prüfung der aktuellen Rechtslage und die berufliche Verantwortung sind Ihre.

## Die 3 häufigsten Fehler

1. Echte Daten einfügen, ohne sie zu anonymisieren.
2. Zitate übernehmen, ohne sie zu prüfen.
3. «Prüf diesen Vertrag» sagen, ohne zu sagen, welche Partei Sie vertreten oder welcher Vertragstyp es ist.

## Diese Woche

Jeder erste Entwurf einfacher Dokumente (Mahnschreiben, Notizen, E-Mails an Mandanten) beginnt beim Assistenten. Sie bearbeiten darauf, nie auf einer leeren Seite.
