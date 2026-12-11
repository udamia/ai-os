---
name: produkt-starten
description: Der übergeordnete Skill, um ein neues Produkt oder eine neue Leistung zu starten, vom Briefing bis zum ersten Verkauf, der sich wiederholt: Er baut die Checkliste mit 14 Teilen in einer status.md und ruft jeden untergeordneten Skill der Reihe nach auf, mit drei eigenen Haltepunkten (Start, Verkaufsstart, erster Verkauf, der sich wiederholt). Nutzen Sie ihn, wenn jemand sagt «starte X», «wir fangen ein neues Produkt an», «was fehlt X noch, bevor es rausgeht?», «die Checkliste für X», «wie läuft der Start?».
---

# Ein Produkt oder eine Leistung starten

Es ist ein übergeordneter Skill: **Er macht die Teile nicht, er bringt sie in Reihenfolge.** Jedes Teil macht sein untergeordneter Skill mit eigenen Haltepunkten. Dieser hier hält die Checkliste, weiß, was als Nächstes kommt und für wen, und hat drei eigene Haltepunkte: LP0 (Start), GO (Verkaufsstart) und W (der erste Verkauf, der sich wiederholt).

## Schritt 0 · Lesen, was es schon gibt

`arbeiten/<produkt>/` (es kann ein schon begonnener Start sein), `kontext/`, `entscheidungen/protokoll.md`, ähnliche Produkte, die Sie schon verkauft haben. Eine Zeile: was es gibt und bei welchem Teil es beginnt.

## Schritt 1 · 🛑 LP0 · Start (bis zu 3 Fragen mit Möglichkeiten)

- **Was es ist:** eine Leistung, ein physisches Produkt, ein digitale (Leitfaden, Kurs), ein Abo.
- **Marke:** die übliche oder eine neue.
- **Markt für den Anfang:** nur einer (Ihre Stadt, Ihr Land, eine andere Sprache). Nie «alle».
- **Modus:** Mindestfassung zum Testen (günstig, schnell) oder vollständige Fassung. Empfohlen: zuerst günstig testen.
- **Einstiegskosten** in Tagen und Geld, vorab gesagt.

## Schritt 2 · Die Checkliste in `status.md`

| # | Teil | Untergeordneter Skill | Erledigt, wenn |
|---|---|---|---|
| LP1 | Briefing, Potenzial und Format | `brief-blickwinkel-angebot` (P0 und die Prüfung mit 10 Fragen) | Briefing freigegeben; Urteil JA |
| LP2 | Recherche und Vorlage | `recherche-und-inhalt` Schritt 1, `viralitaet`, wenn es Video geben wird | 3 bis 5 Beispiele dessen, was verkauft, mit welchem Format und welchem Blickwinkel |
| LP3 | Name und Blickwinkel | `brief-blickwinkel-angebot` P1 | Entscheidung notiert |
| LP4 | Angebot und Preis | `brief-blickwinkel-angebot` P2 und 💲 | Angebot mit der Summe; Preis im Datenblatt |
| LP5 | Marke und soziale Netzwerke (wenn neu) | `organische-inhalte` (Bio, mindestens 3 Beiträge) | ein Profil, das nicht leer ist, wenn Leute ankommen |
| LP6 | Inhalt oder Umfang der Leistung | `recherche-und-inhalt` (Megaprompt) oder der schriftliche Umfang | was enthalten ist und was nicht, schriftlich |
| LP7 | Aussehen und Titelbild oder Hauptbild | `cover-und-mockups` | Stil freigegeben und Hauptstück |
| LP8 | Das Produkt | `ebook-von-null`, wenn es digital ist; bei einer Leistung der Ablauf und das Material | bereit zum Liefern oder Erbringen |
| LP9 | Boni, Mockups, «alles, was Sie bekommen» | `cover-und-mockups` | Bilder des Pakets |
| LP10 | Beweise von anderen und Verkaufsformat | standardmäßig eine einfache Seite; `quiz-funnel` oder `verkaufsvideo-und-kundenstimmen`, wenn die Branche es verlangt | echte Kundenstimmen oder der ehrliche Abschnitt ohne sie |
| LP11 | Verkaufsseite | `verkaufsseite` + `landingpage-bewerten` (BESTANDEN) | veröffentlicht und auf dem Handy geprüft |
| LP12 | Zahlung und Lieferung | Ihr Zahlungsanbieter oder Shop, die Kasse mit einem echten Kauf getestet | von Anfang bis Ende: bezahlen, bekommen, die E-Mail, die ankommt |
| LP13 | Kanal für Besucher | WhatsApp (`whatsapp`), soziale Netzwerke (`organische-inhalte`), Anzeigen (`skripte-und-texte` für die Stücke; der Inhaber lädt sie auf die Plattform) | mindestens ein Kanal läuft am Tag GO |
| LP14 | Auswertung und erster Verkauf, der sich wiederholt | `gewinn-und-kasse`, `kommentare-und-dms`, `support-postfach` | Ausgang W oder «nicht bestätigt» |

**Reihenfolge und Parallelarbeit:** LP1 bis LP4 nacheinander (ohne Blickwinkel und Angebot gibt es nichts zu produzieren). LP13 beginnt, wenn es einen Blickwinkel und ein Hauptbild gibt: Die Stücke für Besucher werden produziert, während Produkt und Seite entstehen. LP5 vor LP11. LP11 und LP12 zusammen, beide vor GO.

Jedes Teil: 🟢 erledigt und geprüft · 🟡 wartet auf den Inhaber · 🔴 blockiert · ⚪ nicht begonnen · ⏸️ absichtlich pausiert.

## Schritt 3 · 🛑 GO · Verkaufsstart (mit Auftrag)

All das in 🟢, bevor ein einziger Euro ausgegeben wird, um Menschen herzubringen:

- [ ] LP11: Seite geprüft (BESTANDEN) und veröffentlicht.
- [ ] LP12: ein echter Testkauf oder Testauftrag von Anfang bis Ende; die Bestätigungs-E-Mail oder -Nachricht kommt richtig an.
- [ ] LP13: der Kanal bereit (WhatsApp-Antworten, 3 Beiträge oder die Anzeigen geschrieben und geprüft).
- [ ] Was Seite, Anzeige und Kasse versprechen, steckt im Produkt.
- [ ] `kunden-privat/` mit den Dateien für Nachfassen und Zahlungen bereit.

Mit GO wird der Kanal eingeschaltet. Eine Zeile in `entscheidungen/protokoll.md`.

## Schritt 4 · Auswertung

Jeden Tag, 10 Minuten (Skill `morgen` + `gewinn-und-kasse`): wie viele angekommen sind, wie viele gefragt haben, wie viele gekauft haben, was es gekostet hat, sie herzubringen. Nach Kanal und, wenn es Anzeigen gibt, nach Anzeige (Ausgaben, Verkäufe, Kosten pro Verkauf). **Zahlen aus der Quelle, nie aus dem Gedächtnis.**

- Wenn Leute ankommen und nicht fragen: die Seite.
- Wenn sie fragen und nicht kaufen: das Angebot oder der Preis.
- Wenn sie kaufen und sich beschweren: das Produkt oder die Erwartung, die die Seite geweckt hat.
- Wenn niemand ankommt: der Kanal.

Es wird nur eine Sache auf einmal geändert.

## Schritt 5 · 🛑 W · Der erste Verkauf, der sich wiederholt

Kriterium: **4 oder mehr Verkäufe aus demselben Kanal oder derselben Anzeige, mit Kosten pro Verkauf unter der Marge, die jeder Verkauf lässt** (`brief-blickwinkel-angebot`, echte Rechnung). Das heißt, dass etwas funktioniert.

Mit W:
1. Die Vorlage wird gespeichert: welche Anzeige oder Nachricht, welcher Blickwinkel, welches Publikum, welche Seite. Das ist Ihr Gewinner und das, was weiterentwickelt wird.
2. Schritt für Schritt wachsen: mehr Budget für das, was funktioniert (20 % alle 2 oder 3 Tage, solange es weiter gewinnt), nie drei Dinge auf einmal ändern.
3. Erst danach der zweite Markt oder der zweite Kanal.

## Schritt 6 · Wenn es sich noch nicht bestätigt hat

Mit der Tabelle nach Kanal und dem Gelernten abschließen. **Nächster Schritt, einer von dreien, der Inhaber entscheidet:** ein anderer Blickwinkel (`brief-blickwinkel-angebot` Schritt 3, offene Blickwinkel) · ein anderes Verkaufsformat · pausieren. Was pausiert ist, bleibt pausiert. Wann es «nicht bestätigt» heißt: wenn die Gesamtausgaben das Doppelte der Marge eines Verkaufs übersteigen, ohne Verkäufe, oder nach 7 Tagen ohne Signal.

## Die Übersicht («wie läuft X?»)

```
📦 [Produkt] · Start ([Datum])
🟢 LP1 bis LP4 · Briefing, Vorlage, Blickwinkel und Angebot
🟡 LP7 Titelbild · wartet auf Ihr OK zu Variante B
⚪ LP8 Produkt · beginnt mit dem Titelbild
🟡 LP13 Kanal · WhatsApp-Antworten fertig, 2 von 3 Beiträgen
Als Nächstes: Ihr OK zum Titelbild
```
