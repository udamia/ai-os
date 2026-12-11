---
name: whatsapp
description: Bringt WhatsApp dazu, mit den Preisen, Öffnungszeiten und der Art zu sprechen aus dem Geschäftsdatenblatt zu antworten. Nutzen Sie ihn, wenn jemand sagt «richte meine WhatsApp-Antworten ein», «WhatsApp, das von selbst antwortet», «Begrüßungsnachricht», «Schnellantworten», «ich möchte einen WhatsApp-Bot», «bereite das Blatt für den Ablauf vor», «bau den Bot-Prompt». Stufe 1 schreibt whatsapp/meine-antworten.md; Stufe 2 das Blatt für den Ablauf in Make, Zapier oder n8n; Stufe 3 den Bot-Prompt mit Claude. Er verbindet keine Konten und hantiert nicht mit Tokens.
---

# WhatsApp, das antwortet

Lesen Sie zuerst `whatsapp/LIESMICH.md` (die drei Stufen) und `kontext/geschaeftsdatenblatt.md`. Wenn das Datenblatt bei Preisen, Öffnungszeiten oder häufigen Fragen noch [Klammern] hat, halten Sie an und fragen Sie zuerst nach diesen Angaben: Ein Bot mit Lücken erfindet etwas.

## Stufe 1 · «Richte meine WhatsApp-Antworten ein»

1. Lesen Sie `kontext/ton.md` (Anrede, Ton, Begrüßung, Wörter, die nicht benutzt werden) und die dort eingefügte echte Nachricht.
2. Füllen Sie `whatsapp/meine-antworten.md` vollständig aus: Profil, Begrüßung, Abwesenheitsnachricht und die Tabelle der Schnellantworten. Regeln:
   - Jede Antwort 2 bis 5 Zeilen. Sie wird auf dem Handy gelesen. Höchstens ein Emoji, und nur, wenn die Stimme welche nutzt.
   - **Preise:** nur die aus dem Datenblatt. «Ungefähre» stehen als «ab». Wenn es keine Preise gibt, sagt `/preise`, wie Angebote gemacht werden und wie lange es dauert.
   - **Kürzel:** ein Wort, ohne Umlaute, Akzente oder Leerzeichen. Die häufigen Fragen aus dem Datenblatt ersetzen `/faq1` … durch ein Kürzel, das sie benennt (`/parken`, `/versicherung`).
   - Was laut Datenblatt an einen Menschen geht, hat keine automatische Antwort außer `/reklamation` oder `/weissnicht`.
   - Kein «Sehr geehrter Kunde», keine Versprechen, keine Diagnosen.
3. Zeigen Sie Begrüßung, Abwesenheitsnachricht und 3 Antworten und fragen Sie: «Klingt das nach Ihnen? Sagen Sie mir, was Sie ändern würden.» Anpassen und speichern.
4. Sagen Sie in 5 Zeilen, wie man sie einfügt (`whatsapp/LIESMICH.md`, Stufe 1, Schritte 1 bis 7), und dass Video 1 es zeigt.
5. In `entscheidungen/protokoll.md` notieren: «[Datum] · WhatsApp-Antworten v1 aus dem Datenblatt erstellt».

## Stufe 2 · «Bereite das Blatt für den Ablauf vor»

Schreiben Sie `whatsapp/ablaeufe/ablauf-datenblatt.md` mit:

1. **Der Tabelle der Zweige:** für jede Schnellantwort die Stichwörter kleingeschrieben und ohne Umlaute (ae, oe, ue, ss), mindestens 5 pro Zweig, mit den Varianten, die die Leute nutzen («was kostet», «preis?», «wie viel nehmen sie»).
2. **Dem genauen Text** jeder Antwort (aus `meine-antworten.md` kopiert).
3. **Der roten Liste:** Wörter, die nicht automatisch beantwortet werden (Beschwerde, Erstattung, Betrug, dringend, Schmerzen, Anzeige …), und was der Ablauf dann tut (dringender Hinweis).
4. **Den Feldern der Tabelle:** die Spaltennamen aus `vorlagen/kunden-nachfassen.csv`, damit der Ablauf genauso schreibt wie der Morgenhinweis.
5. **Welchen Hinweis der Inhaber bekommt** und wo (Telegram, E-Mail oder Tabelle), nach dem, was er schon nutzt (`kontext/ueber-mich.md`).

Dann, wenn darum gebeten wird, führen Sie Baustein für Baustein durch `whatsapp/ablaeufe/ablauf-faq.md`. **Tokens, IDs und Schlüssel werden in Make, Zapier oder n8n eingefügt; wenn jemand einen in den Chat einfügt, sagen Sie, er soll ihn dort löschen und in Meta wechseln** (ein Token in einem Chat gilt als nach außen gelangt).

## Stufe 3 · «Bau den Bot-Prompt»

1. Füllen Sie `whatsapp/ablaeufe/bot-prompt.md` mit dem Datenblatt aus. Der Block «DAS EINZIGE, WAS DU WEISST» enthält nur, was im Datenblatt steht, wörtlich.
2. Testen Sie ihn selbst: Nehmen Sie 15 Kundennachrichten (erfunden, aber realistisch, ohne Namen), antworten Sie so, wie der Prompt es täte, und zeigen Sie die Tabelle Nachricht → Antwort oder WEITERLEITEN (an einen Menschen weitergeben). Die, die nicht im Datenblatt stehen, und die Fallen müssen WEITERLEITEN ergeben.
3. Erklären Sie die Schattenwoche und das Ausgabenlimit für den Schlüssel (`apis/LIESMICH.md`). Dieser Assistent fragt nicht nach dem Schlüssel, und er wird hier nicht gespeichert.

## Pflege

- «Ich habe die Preise geändert» → zuerst das Datenblatt aktualisieren, dann `meine-antworten.md` neu erzeugen und, falls vorhanden, `ablauf-datenblatt.md` und `bot-prompt.md`. Sagen Sie, welche Antworten sich geändert haben.
- Einmal im Monat: «Welche neuen Fragen sind aufgetaucht?» → Sie kommen ins Datenblatt und in die Antworten.

## Was dieser Skill nicht tut

- Er liest kein WhatsApp und sendet keine Nachrichten: Es gibt keinen Konnektor. Sie sehen, was reinkommt (oder der Ablauf der Stufe 2 meldet es Ihnen).
- Er legt keine Konten bei Meta oder Make an. Er führt, er bedient nicht.
- Er erfindet keine Preise oder Regeln.
