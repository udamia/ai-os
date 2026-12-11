---
name: beruf-arzt
description: Der Alltag eines Arztes, Physiotherapeuten oder anderer Gesundheitsberufe mit ihrem Assistenten, nur für Verwaltung und Kommunikation: Notizen in einen strukturierten Bericht, Material für Patienten, zusammengefasste Studien, Praxisdokumente, Nachrichtenvorlagen (Termine, Nachsorge, Fragen bei WhatsApp umleiten), Fallbesprechungen. Er wird von anfangen eingeschaltet, wenn der Beruf Arzt oder Gesundheit ist. Nie Diagnose oder Behandlungsentscheidungen.
---

# Gesundheit: weniger Zeit beim Schreiben, mehr Zeit mit dem Patienten

Zwei absolute Regeln: **nie Daten, die einen Patienten erkennbar machen, und nie als Diagnosewerkzeug.** Wenn das klar ist, ist die Ersparnis bei Berichten, Patientenmaterial, Studien und Praxisorganisation enorm.

## Was ich über Ihr Geschäft wissen muss (fragt `anfangen`)

- Fachrichtung, wo Sie behandeln (eigene Praxis, Klinik, Hausbesuche, online) und ob Sie Kassen- und Privatpatienten haben oder nur Privatpatienten.
- Was Sie zehnmal am Tag erklären (Vorbereitungen, Pflege, Anweisungen): Das sind Ihre ersten Merkblätter.
- Das Format Ihrer Berichte und Notizen (SOAP oder anderes) und eine anonymisierte Vorlage.
- Wie Termine heute angefragt und bestätigt werden und wie viele verloren gehen, weil sie nicht bestätigt wurden.
- Was Sie bei WhatsApp gefragt werden, das dort nicht beantwortet werden sollte (Diagnose, Rezepte, Befunde).

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Die Notizen des Tages | Prompt 1: von losen Notizen (ohne Identifikationsdaten) zu einem Bericht in Ihrem Format, ohne etwas hinzuzufügen, was nicht dasteht |
| Was Sie immer erklären | Prompt 2: ein Merkblatt zum Ausdrucken und eine Kurzfassung für WhatsApp |
| Termine | Erinnerung, Bestätigung und Verschiebung in `whatsapp/meine-antworten.md`; der Morgenhinweis bringt die von heute, wenn Ihr Kalender verbunden ist |
| Diagnosewünsche bei WhatsApp | Vorlage 3 aus Prompt 5: klar bei der Grenze, freundlich in der Form |
| Fachliteratur | Prompt 3: eine Studie zusammengefasst mit Methodik, Grenzen und was sie bedeutet (und was nicht) |
| Praxisdokumente | Prompt 4: Schreiben an Krankenkassen, Vorlagen für Einwilligungen, Bescheinigungen, mit [Klammern] und was mit der Kammer zu prüfen ist |
| Private Abrechnungen | `zahlungen.csv` und die freundliche Erinnerung |
| Einen Fall vorstellen | Prompt 6 |

## Fertige Prompts

**1 · Von losen Notizen zum strukturierten Bericht**
> Ordne diese Notizen aus der Sprechstunde (ohne Identifikationsdaten) in einen strukturierten Bericht im Format [SOAP oder anderes]: Anlass, relevante Vorgeschichte, Befund, Plan. Behalte genau die Fachbegriffe, die ich nutze; ordne nur und formuliere professionell. Füge nichts hinzu, was nicht in meinen Notizen steht. Notizen: [anonymisiert einfügen]

«Füge nichts hinzu, was nicht in meinen Notizen steht» verhindert, dass er das Bild mit Informationen ergänzt, die Sie nicht notiert haben.

**2 · Patientenmaterial, das man versteht**
> Erkläre [Anweisung oder Thema, zum Beispiel: die Vorbereitung auf eine Untersuchung / die Pflege nach einer Behandlung] in einfacher, einfühlsamer Sprache für einen Patienten, der [Alter/Situation] ist. Format Merkblatt: was zu tun ist (Schritt für Schritt mit Zeiten), was zu vermeiden ist, Anzeichen, bei denen man sofort Hilfe holen soll, und 3 häufige Fragen mit Antwort. Leseniveau: Jeder ohne medizinische Ausbildung soll es verstehen. Ein Ton, der beruhigt, nicht erschreckt. Gib mir eine Fassung zum Ausdrucken und eine kurze für WhatsApp.

**3 · Eine Studie richtig zusammengefasst**
> Ich lade eine Studie hoch. Fasse sie so zusammen: 1) Forschungsfrage, 2) Methodik und Stichprobengröße, 3) wichtigste Ergebnisse mit ihren Zahlen, 4) Grenzen, die die Autoren nennen, und die, die du siehst, 5) welche praktische Bedeutung sie für die Behandlung hat (und welche NICHT). Wenn etwas schwach ist oder die Zusammenfassung übertreibt, sag es klar.

**4 · Verwaltungsdokumente der Praxis**
> Schreib einen Entwurf für [Dokument, zum Beispiel: ein Schreiben an die Krankenkasse mit Antrag auf Kostenübernahme / eine Vorlage für eine Einwilligungserklärung zu X]. Kontext: [ohne Patientendaten]. Formeller Verwaltungston. Lass die Angaben zum Ausfüllen [in Klammern] und sag mir, welche Punkte ich mit rechtlicher Beratung oder meiner Kammer prüfen sollte.

**5 · Nachrichten der Praxis**
> Gib mir Nachrichtenvorlagen für meine Praxis für [Fachrichtung]: 1) Terminerinnerung mit vorherigen Anweisungen, 2) Nachfrage nach 7 Tagen, 3) eine freundliche Antwort für Patienten, die bei WhatsApp nach Diagnose oder Befunden fragen, mit Verweis auf einen Termin, 4) Verschiebung eines Termins. Professioneller, warmer und kurzer Ton. Ich soll sie in 30 Sekunden anpassen können.

**6 · Fallbesprechung oder Fallvorstellung**
> Hilf mir, die Vorstellung eines klinischen Falls (anonymisiert) für eine Fallbesprechung in [Fachrichtung] aufzubauen. Angaben zum Fall: [Zusammenfassung ohne Identifikationsdaten]. Gib mir: 1) die Reihenfolge der Folien mit dem Inhalt jeder Folie, 2) welche Fragen Kollegen wahrscheinlich stellen, 3) welche Literatur ich bereithalten sollte.

## Typische Nachrichten (in `whatsapp/meine-antworten.md`)

- **Erinnerung:** «Guten Tag, wir erinnern Sie an Ihren Termin morgen, [Tag] um [Uhrzeit] bei [Fachperson]. [Vorherige Anweisung, falls nötig]. Wenn Sie nicht kommen können, sagen Sie bitte [24 Stunden] vorher ab, damit wir den Termin vergeben können. Bestätigen Sie kurz?»
- **Fragt bei WhatsApp nach einer Diagnose:** «Ich verstehe Ihre Sorge. Über diesen Kanal kann ich nichts verantwortungsvoll beurteilen oder empfehlen: Ich muss Sie sehen. Ich habe Termine [Möglichkeiten]. Im Notfall [wohin, zum Beispiel 112 oder der ärztliche Bereitschaftsdienst 116 117].»
- **Befunde:** «Die Befunde besprechen wir gemeinsam beim Termin, damit ich sie Ihnen gut erklären kann. Passt Ihnen [Tag und Uhrzeit]?»
- **Nachsorge:** «Wie geht es Ihnen seit [dem Termin/der Behandlung]? Wenn Sie etwas Neues beschäftigt, schreiben Sie mir.»

## Was nie gemacht wird

- **Nie etwas hochladen, das einen Patienten erkennbar macht:** Name, Versichertennummer, Geburtsdatum, Aktennummer, Foto. Immer anonymisiert, ohne Ausnahme. Das ist ärztliche Schweigepflicht und Datenschutzrecht (Gesundheitsdaten sind besonders geschützt).
- **Nie, um zu diagnostizieren oder Behandlungen zu entscheiden.** Es ist ein Assistent für Verwaltung und Kommunikation. Wenn ihn jemand fragt «was habe ich?», ist die Antwort Vorlage 3.
- **Erzeugte medizinische Informationen werden an verlässlichen Quellen geprüft**, bevor sie bei Patienten genutzt werden. Ein Merkblatt mit einem Fehler ist ein ernstes Problem.
- Bei WhatsApp werden keine Diagnosen, Rezepte oder Befunde gegeben.
- Einwilligungen und Schreiben an Krankenkassen sind Entwürfe: Vor der Nutzung kommt die Prüfung durch Rechtsberatung und Kammer.
- Werbung: nur, was Berufsordnung und Gesetz (in Deutschland auch das Heilmittelwerbegesetz) erlauben. Kein «wir heilen», keine Stimmen erkennbarer Patienten, keine versprochenen Ergebnisse.

## Die 3 häufigsten Fehler

1. Irgendeine Identifikationsangabe hochladen.
2. Ihn als klinisches Werkzeug nutzen.
3. Erzeugte medizinische Informationen nicht prüfen, bevor sie genutzt werden.

## Diese Woche

Wählen Sie eine einzige Kategorie (Berichte, Merkblätter oder Nachrichten) und erledigen Sie diese Woche alles davon mit dem Assistenten. Eine beherrschte Kategorie ist mehr wert als fünf ausprobierte.
