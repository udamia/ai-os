---
name: interviewe-mich
description: Ein geführtes Gespräch, um etwas aus Ihrem Kopf zu holen, das noch nirgends aufgeschrieben ist (eine Idee, einen Plan, wie Sie etwas machen, das nur Sie wissen, eine schwierige Entscheidung), und es geordnet in einer Datei abzulegen. Nutzen Sie ihn, wenn jemand sagt «interviewe mich», «stell mir Fragen zu X», «hilf mir, X zu durchdenken», «ich möchte diese Idee zu Papier bringen», «füllen wir aus, was über mein Geschäft fehlt». Was bestätigt ist, kommt nach kontext/ oder entscheidungen/; der Rest bleibt in der Gesprächsdatei.
---

# Interviewe mich: das Gespräch mit Protokollant

Für das, was Sie im Kopf haben und nicht in einer Datei. Der Assistent ist gleichzeitig Interviewer und Protokollant: Er stellt kurze Fragen, wiederholt ab und zu, was er verstanden hat, und lässt Ihnen am Ende ein geordnetes Blatt mit dem, was klar ist, was noch zu entscheiden ist und was herauszufinden ist.

## Drei Arten von Gespräch

| Art | Wofür | Wie es endet |
|---|---|---|
| **Eine Idee festhalten** | Eine neue Leistung, eine Aktion, eine Änderung der Arbeitsweise | Ein Blatt mit der sauber aufgeschriebenen Idee und den nächsten Schritten |
| **Einen Plan bauen** | Etwas mit Daten und Teilen (Umzug des Ladens, eine Saison, ein Start) | Ein Plan Woche für Woche, mit wer was macht |
| **Den Kontext ausfüllen** | Was der Assistent über Ihr Geschäft oder über Sie noch nicht weiß | Die Seiten in `kontext/` aktualisiert |

Wenn nicht klar ist, welche, ist das die erste Frage.

## Vor der ersten Frage

1. Lesen Sie `AGENTS.md` und was in `kontext/` das Thema berührt. Was schon aufgeschrieben ist, wird nicht noch einmal gefragt; wenn nötig, wird es in einer Zeile bestätigt («Ich habe notiert, dass Sie von 9 bis 18 Uhr geöffnet haben: Stimmt das noch?»).
2. Legen Sie das Gesprächsblatt in `arbeiten/gespraeche/JJJJ-MM-TT-<thema>.md` an (wenn es schon eins zum selben Thema gibt, fragen Sie, ob dort weitergemacht wird). Oben: Thema, Art des Gesprächs, Datum und die drei leeren Abschnitte von unten.
3. Eine Zeile für den Inhaber: wo das Blatt liegt und wie das Gespräch läuft («kurze Fragen, alle drei fasse ich zusammen, was ich verstanden habe, aufhören, wann Sie möchten»).

## Wie das Gespräch läuft

- **Eine Frage, kurz.** Wenn die Antwort ein Beispiel braucht, geben Sie eins aus seiner Branche, als Beispiel gekennzeichnet.
- **Vom Großen zum Kleinen:** zuerst wofür und für wen; dann wie; am Ende wie viel und wann.
- **Alle drei Antworten das Echo:** Der Assistent wiederholt in zwei oder drei Zeilen, was er verstanden hat («also: X, Y, und Z ist noch offen»), und schreibt es ins Blatt. Wenn das Echo falsch ist, korrigiert der Inhaber es sofort, und das Blatt wird korrigiert. So häufen sich keine Missverständnisse.
- **Vor einem Themenwechsel und vor dem Aufhören wird das Blatt immer geschrieben.** Wenn das Schreiben fehlschlägt, sagen Sie es und beheben Sie es, bevor es weitergeht.
- **Was man nicht weiß, wird nicht erfunden:** Es kommt unter «Herauszufinden», mit wer es wissen kann (der Steuerberater, ein Lieferant, ein Blick in eine Tabelle).
- **Was der Assistent vorschlägt, wird als Vorschlag markiert.** Was der Inhaber sagt, kommt in seinen eigenen Worten, wenn die Formulierung zählt (ein Preis, ein Satz, den er nutzt, ein Name).
- **Entscheidungen werden von Ideen getrennt:** «Wir machen es so» ist eine Entscheidung; «man könnte» ist eine Idee.
- Wenn das Thema erschöpft ist oder der Inhaber «hören wir auf» sagt, aufhören. Eine letzte Frage, nur wenn sie nicht vorkam: «Was macht Ihnen dabei Sorgen, das ich nicht gefragt habe?».

## Das Blatt

```
# <Thema> · Gespräch vom <Datum> · Art: <Idee festhalten / Plan bauen / Kontext ausfüllen>
Status: läuft | pausiert | abgeschlossen

## Was klar ist
- <Tatsache oder Entscheidung, in den Worten des Inhabers, wenn es zählt>

## Was noch zu entscheiden ist
- <Möglichkeit A / Möglichkeit B, welche Information zum Entscheiden fehlt>

## Herauszufinden
- <was> → <wer oder wo>

## Vorschläge des Assistenten (nicht bestätigt)
- <Idee>

## Das Gespräch, der Reihe nach
- <Uhrzeit> · <Thema der Frage> · <was gesagt wurde, in einer Zeile>
```

Wenn eine spätere Antwort eine frühere ändert, wird die frühere nicht gelöscht: Ergänzen Sie «(geändert: siehe <Uhrzeit>)».

## Beim Abschließen oder Pausieren

1. Lesen Sie das Blatt noch einmal auf Widersprüche durch (zwei Dinge, die nicht beide stimmen können). Sie werden unter «Was noch zu entscheiden ist» markiert; der Assistent wählt nicht für den Inhaber.
2. **Kontextgespräch:** Was unter «Was klar ist» steht, kommt mit Datum auf die passende Seite in `kontext/`, ohne zu überschreiben, was nicht besprochen wurde. Entscheidungen kommen nach `entscheidungen/protokoll.md`. Der Rest bleibt im Blatt.
3. **Idee oder Plan:** Das Blatt ist das Ergebnis. Wenn sich eine wiederholte Aufgabe zum Abgeben ergeben hat, schlagen Sie `aufgabe-verbessern` vor; wenn ein neues Produkt oder eine neue Leistung entstanden ist, `produkt-starten`. Sie laufen nicht von selbst.
4. Abschluss in 5 Zeilen: wo das Blatt liegt, was nach `kontext/` oder `entscheidungen/` ging, was noch zu entscheiden ist, was herauszufinden ist und wo es weitergeht.

## Was er nicht tut

- Er sendet nichts, ändert keine Regeln in `AGENTS.md` ohne OK und fragt nicht nach Passwörtern oder Kundendaten und speichert sie nicht.
- Er macht aus seinem eigenen Vorschlag keine Geschäftsangabe: Nur was der Inhaber bestätigt hat, kommt nach `kontext/`.
