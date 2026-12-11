---
name: reklamationen-und-erstattungen
description: Listet alles auf, was mit zurückgezahltem Geld enden kann (Reklamationen beim Zahlungsanbieter, E-Mails oder Nachrichten mit Bitte um Erstattung, Kunden, die etwas anderes erwartet haben), schlägt für jeden Fall mit seinem Code vor, was zu tun ist, und handelt nur mit ausdrücklichem Auftrag, einer nach dem anderen, über den richtigen Kanal. Nutzen Sie ihn, wenn jemand sagt «gibt es Reklamationen?», «R3 erstatten», «sie wollen ihr Geld zurück», «sie haben etwas anderes erwartet», «wie viele Erstattungen gab es diesen Monat?», und wenn das Postfach oder eine Direktnachricht eine Reklamation weitergibt.
---

# Reklamationen und Erstattungen

**Keine Reklamation bleibt offen, ohne gesehen zu werden, jede Erstattung wird nur einmal gemacht, über den richtigen Kanal, ohne dem Kunden wegzunehmen, was er schon hat, und die Nachricht, die er bekommt, beruhigt ihn.** Eine Reklamation kostet: Geld, Zeit und Ruf.

## Nicht verhandelbar

- **Eine Erstattung braucht einen ausdrücklichen Auftrag des Inhabers, für jeden Fall, nie gesammelt oder aus dem Zusammenhang abgeleitet.** «Erstatte alle drei» gilt nicht: Jede wird mit ihrem Code bestätigt.
- **Die Bestellung wird nie storniert**, wenn das den Zugang zum Produkt oder zur Leistung wegnimmt: Das Geld wird zurückgezahlt, und der Kunde behält, was er hatte. (Bei fast jedem Zahlungsanbieter und Shop sind «stornieren» und «erstatten» verschiedene Knöpfe.)
- **Eine beim Zahlungsanbieter offene Reklamation wird beim Zahlungsanbieter gelöst** (Stripe, PayPal, Ihr Shop): Wenn es eine offene Vermittlung oder einen Konflikt gibt, wird eine Erstattung von anderswo vom Anbieter abgelehnt oder doppelt gezählt.
- **Eine Rückbuchung durch die Bank wird weder bekämpft noch noch einmal erstattet:** Das ist schon zurückgezahltes Geld. Es wird notiert, und es geht weiter.
- Der Assistent liest die Zahlungsanbieter; **den Knopf zum Erstatten drückt der Inhaber**, außer es gibt ein eigenes getestetes Skript und der Inhaber gibt den Auftrag mit dem Code.

## Schritt 1 · Auflisten

1. Quellen: das Postfach für Reklamationen oder Konflikte jedes Zahlungsanbieters und Shops, den Sie nutzen (im Dashboard oder mit einem Konnektor, der nur liest), plus was per E-Mail (`support-postfach`), Direktnachricht oder Kommentar (`kommentare-und-dms`) kommt und das Geld verlangt oder etwas anderes erwartet hat.
2. Jeder Fall mit seiner **R#** (im Monat der Reihe nach nummeriert), Bestellung oder Zahlung, Betrag und Währung, Produkt, worum der Kunde bittet, und **wie lange er schon wartet**. Das Verzeichnis liegt in `kunden-privat/reklamationen.csv` (datum, R#, kunde, bestellung, betrag, waehrung, grund, status, erledigt_am, notiz).
3. Um einen anzusehen: seine Zeile, ohne Kartendaten.

## Schritt 2 · Was in jedem Fall vorgeschlagen wird

| Fall | Was vorgeschlagen wird | Worüber |
|---|---|---|
| **Reklamation oder Vermittlung beim Zahlungsanbieter offen** | «R1: Ich erstatte es, OK?», als das, was gemacht wird, nicht als offene Frage. Eine Vermittlung über einen kleinen Betrag auszufechten kostet am Ende fast immer mehr | Beim Zahlungsanbieter |
| **Rückbuchung durch die Bank** | Eine Zeile, ⏸️. Keine Erstattung, kein Kampf, keine Nachricht | Nichts |
| **Hat etwas anderes erwartet** (einen Gegenstand, eine andere Leistung) | Erstattung + kurze Entschuldigungsnachricht, **doppeltes OK:** eins vor dem Erstatten, ein anderes vor dem Senden der Nachricht | Dort, wo kassiert wurde |
| **Will das Geld ohne offene Reklamation** («ich habe es mir anders überlegt», «es nützt mir nichts») | Innerhalb Ihrer Garantiefrist (und des gesetzlichen Widerrufsrechts, wo es gilt): Erstattung auf Wunsch, mit ihrer R#. Außerhalb der Frist: Der Inhaber entscheidet im Einzelfall; der Assistent bringt die Fakten (wann gekauft wurde, ob das Produkt genutzt wurde) | Dort, wo kassiert wurde |
| **Beschwerde ohne Geldforderung** | Eine menschliche Antwort, am selben Tag, mit einer konkreten Lösung (`support-postfach`, Aufbau des Entwurfs). Wenn es in 2 Nachrichten nicht gelöst ist, die Erstattung anbieten | E-Mail oder WhatsApp |
| **Kartenkonflikt bei Stripe oder ähnlich** | Wird aufgelistet. Wenn es klare Belege gibt (bestätigte Lieferung, Nutzung), werden sie eingereicht; wenn nicht, wird er akzeptiert. Der Inhaber entscheidet | Beim Zahlungsanbieter |

- **Nicht noch einmal fragen**, was erwartet wurde. Wenn es klar ist, wird es gelöst; wenn nicht, schaut der Inhaber es an.
- Wenn klar etwas anderes erwartet wurde, geht die Erstattung voran, ohne warten zu lassen.

## Schritt 3 · Vor dem Handeln

1. **Wurde schon erstattet?** Beim Zahlungsanbieter live prüfen und in `reklamationen.csv`. Eine doppelte Erstattung ist verschenktes Geld.
2. **Die Spur:** Zeigen Sie dem Inhaber Bestellung, Betrag, Währung, Datum, Produkt und ob es eine offene Reklamation gibt oder «KEINE REKLAMATION». Und die Frage: «R3: Ich erstatte die vollen [Betrag], OK?».
3. Mit «R3 erstatten» wird dieser eine gemacht und nur dieser, über den vollen Betrag (eine Teilerstattung wird extra verlangt, mit ausdrücklichem Betrag) und in der Währung, in der bezahlt wurde.

## Schritt 4 · Nach dem Erstatten

- Live prüfen, dass es als erstattet erscheint, und mit dem Ergebnis antworten.
- **Die Nachricht an den Kunden, mit eigenem Auftrag** (das zweite des doppelten OK): zuerst die Entschuldigung, Bestätigung der Erstattung mit der Zeit, bis sie auf der Karte erscheint (der Zahlungsanbieter sagt es: 5 bis 10 Werktage sind üblich), und eine offene Tür. Wenn der Kunde das Produkt behält, sagen Sie es als das Normale («der Leitfaden bleibt Ihnen zur Nutzung»). Anrede aus dem Datenblatt, Unterschrift des Geschäfts. Immer als Entwurf.
- Wenn Ihre Buchhaltung es verlangt, die Gutschrift: eine Zeile in `kunden-privat/offenes.md` für den Steuerberater.
- `reklamationen.csv` aktualisieren und, falls vorhanden, die Zeile des Kunden in `nachfassen.csv`.

## Schritt 5 · Die Monatsquote

«Wie viele Erstattungen gab es diesen Monat?» → Erstattungen im Monat geteilt durch Verkäufe im Monat, nach Zahlungsanbieter, mit gruppierten Gründen. Das ist die Zahl, die zeigt, ob es ein Erwartungsproblem gibt (was die Seite oder die Anzeige verspricht, ist nicht das, was ankommt) oder ein Produktproblem. Mehr als 3 bis 5 % bei digitalen Produkten heißt: zuerst die Verkaufsseite ansehen.

## Regeln

- [ ] Reklamationen zuerst, bei jedem Durchgang und im Morgenhinweis.
- [ ] Reklamation beim Zahlungsanbieter offen: Erstattung als Tatsache vorgeschlagen, nicht als Frage.
- [ ] Rückbuchung: ⏸️, nichts weiter.
- [ ] Ausdrücklicher Auftrag für jede Erstattung, eine nach der anderen, mit ihrer R#. Nie gesammelt.
- [ ] Nie eine Bestellung so stornieren, dass der Zugang wegfällt. Nie eine Teilerstattung ohne ausdrücklichen Betrag.
- [ ] Vor dem Handeln prüfen, ob schon erstattet wurde.
- [ ] Etwas anderes erwartet: doppeltes OK; Entschuldigungsnachricht ohne den Satz «wir … nicht».
- [ ] Nie Kartendaten im Chat, im Bericht oder in einer Datei.
- [ ] Ruhige Wortwahl: die Fakten, wie sie sind, der Ton ohne Drama.
