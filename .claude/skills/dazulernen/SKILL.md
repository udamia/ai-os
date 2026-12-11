---
name: dazulernen
description: Die Lehren der Sitzung. Er geht das Gespräch nach Fehlern durch, nach Dingen, die erst nach mehreren Versuchen klappten, und nach Korrekturen des Inhabers; er schreibt jede als Lehre mit ihrem Signal («Sie sind dabei, X zu tun → halt»), nummeriert sie und speichert sie in gedaechtnis/lektionen.md, indem er ergänzt, eine bestehende verstärkt oder sie ersetzt. Nutzen Sie ihn, wenn jemand sagt «lerne», «was haben wir gelernt?», «zieh die Lehren raus», «das soll nicht wieder passieren», «schreib den Fehler auf», nachdem etwas schiefging und vor dem Aufräumen (aufraeumen). Er ist die vollständige Fassung von lektionen-des-tages.
---

# Lernen: Jeder Fehler wird nur einmal bezahlt

Jeder Fehler wird zu einer Lehre mit ihrer Warnung: «Wenn Sie gerade das tun wollen, lesen Sie zuerst das». Es ist einer der drei Mechanismen, die das Gehirn lebendig halten (aufräumen, lernen, ausdünnen: `gedaechtnis-und-skills`).

## AP1 · Kandidaten finden

Gehen Sie das Gespräch durch und notieren Sie:

- Einen Fehler des Assistenten: eine falsche Angabe, eine Regel, die nicht angewendet wurde, ein Befehl, der aus einem vermeidbaren Grund fehlschlug.
- Eine Korrektur des Inhabers («nein, so nicht», «das habe ich dir doch gesagt …»).
- Etwas, das erst nach mehreren Versuchen klappte.
- Einen Fehler auf der Seite des Inhabers, den der Assistent mit einer Warnung oder einem Halt hätte verhindern können.

**Es zählt nur, wenn ein künftiger Assistent nach dem Lesen etwas anders machen würde.** Etwas, das eine schriftliche Regel schon sagt und das einfach nicht gelesen wurde, ist keine neue Lehre: Es ist eine Wiederholung der bestehenden (AP3).

## AP2 · Schreiben und zeigen

Jeder Kandidat mit Nummer und vier Zeilen:

```
L<n> · <Thema in wenigen Worten>
Was passiert ist: <Tatsache, mit Datum>
Warum: <die Ursache, nicht das Symptom>
Wie man es vermeidet: <die Regel>
Signal: <Sie sind dabei, X zu tun → halten Sie an und Y>
Geht nach: <neue Lehre | verstärkt L<m> | ersetzt L<m> | Regel in AGENTS.md | ein Skill>
```

**Was von selbst gespeichert wird und was gefragt wird:**
- Lehren, die das System schneller machen (weniger Schritte für den Inhaber, weniger wiederholte Fragen, weniger Blockaden), **werden ohne Frage gespeichert** und am Ende gezeigt: «Wenn eine davon falsch ist, sagen Sie mir welche, und ich nehme sie raus.»
- Lehren, die dem Inhaber einen Schritt hinzufügen oder eine feste Regel in `AGENTS.md` berühren, **werden zuerst gezeigt** und nur geschrieben, wenn der Inhaber bestätigt: «Welche soll ich speichern? Keine ist auch in Ordnung.» Was nicht bestätigt wird, wird nicht geschrieben.

## AP3 · Suchen vor dem Schreiben

Durchsuchen Sie `gedaechtnis/lektionen.md` nach dem Thema.

- **Es gibt keine ähnliche → ERGÄNZEN:** die Lehre im Format unten.
- **Es gibt eine, die dasselbe sagt → VERSTÄRKEN:** den Fall mit Datum ergänzen und den Zähler «Mal» erhöhen.
- **Es gibt eine, die das Gegenteil sagt → ERSETZEN:** Die alte wird mit «ERSETZT durch L<n> am <Datum>» markiert. Nichts wird gelöscht.
- Wenn es die Regel eines Ablaufs ist, kommt sie auch in den Skill dieses Ablaufs, bei dem Schritt, wo sie gebraucht wird.

Format in `gedaechtnis/lektionen.md`:

```
### L<n> · <Thema> · <Datum> · Mal: 1
Signal: Wenn Sie gerade <X> tun wollen, halten Sie an und <Y>.
Warum: <was passiert ist und wann>.
Wie: <die konkrete Handlung>.
```

## AP4 · Die Leiter

| Wie oft es gesagt werden musste | Was gemacht wird |
|---|---|
| 1 | Lehre in `gedaechtnis/lektionen.md` |
| 2 | `Mal: 2` und **eine Zeile für `AGENTS.md` wird vorgeschlagen** (mit OK des Inhabers bearbeitet) |
| 3 | `Mal: 3` und **eine Schutzregel wird vorgeschlagen**: eine Prüfung in einem Skript, ein Pflichtschritt im Skill oder eine automatische Erinnerung. Eine Regel, die dreimal wiederholt werden muss, wird nicht durch besseres Schreiben gelöst |

## AP5 · Obergrenze

`gedaechtnis/lektionen.md` hat nicht mehr als etwa 60 lebende Lehren. Wenn es knapp wird, vor dem Ergänzen: Lehren, die ein Skript schon durchsetzt, kommen in den Abschnitt «Schon automatisch»; zwei mit derselben Ursache werden zusammengefasst; die, die sich in 90 Tagen nicht wiederholt haben, kommen in den «Verlauf». Das macht das Ausdünnen (`gedaechtnis-und-skills`), mit OK des Inhabers.

## AP6 · Abschluss

```
🧠 Lehren <Datum>
Gespeichert: L<n> neu · L<m> verstärkt L<k> (2. Mal)
Nicht gespeichert: L<j>
Zu entscheiden: <vorgeschlagene Zeile für AGENTS.md oder Schutzregel, falls vorhanden>
```

Dieser Skill macht nicht die Sicherung (Commit): Das macht `aufraeumen`. Wenn beides zusammen kommt, zuerst `dazulernen` und dann `aufraeumen`.

## Regeln

- Niemand wird beschuldigt: Die Lehre ist dafür da, dass das System es nicht wiederholt.
- Keine Kundendaten oder Passwörter in einer Lehre.
- Absolute Daten (15.03.2026), nie «gestern».
- Eine Lehre ist ein Signal, kein Absatz: Wenn sie nicht in 4 Zeilen passt, braucht es eine Schutzregel, nicht mehr Text.
