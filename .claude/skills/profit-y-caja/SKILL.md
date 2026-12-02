---
name: profit-y-caja
description: Wie viel Geld der Tag, die Woche oder der Monat wirklich gebracht hat: echte kassierte Einnahmen minus echte bezahlte Ausgaben, nach Produkt oder Leistung und nach Kanal, mit aktuellem Kassenbuch des Geschäfts. Nutzen Sie ihn, wenn jemand sagt «wie stehen wir?», «wie viel haben wir diesen Monat verdient?», «der Gewinn von gestern», «aktualisiere das Kassenbuch», «diese Zahl stimmt nicht», «wie viel hat mir jede Leistung gebracht?», «wie viel Geld ist da?». Er schätzt nie: Wenn eine Zahl fehlt, sagt er es.
---

# Gewinn und Kassenbuch

**Gewinn = was wirklich hereinkam minus was wirklich hinausging.** Nie nach Durchschnitt, nie mit festem Wechselkurs, nie «ungefähr». Wenn eine Quelle nicht antwortet, kommt die Zahl mit dieser Quelle als offen markiert heraus, nicht mit einer Null oder einer erfundenen Zahl.

## Wo die Zahlen liegen

- **Das Kassenbuch:** `clientes-privado/caja.csv` (fecha, tipo, concepto, canal, producto_o_servicio, cliente, monto, moneda, forma_de_pago, comprobante, nota). `tipo` ist `ingreso` (Einnahme) oder `egreso` (Ausgabe). Wenn Sie eine Google-Tabelle nutzen, gleicher Aufbau, und der Assistent liest sie über den Konnektor.
- **Die Quellen:** der Zahlungsanbieter (Stripe, PayPal, Ihr Shop), die Bank, Bargeld, die Handkasse. Was Ihnen der Zahlungsanbieter als «netto» (nach seiner Gebühr) zeigt, ist das, was hereinkam. Erstattungen werden an dem Tag abgezogen, an dem sie gemacht werden.
- **Ausgaben:** Werbung (das Dashboard der Werbeplattform, Tag für Tag), Material, Lieferanten, Gebühren, Versand. Die **Fixkosten des Monats** (Miete, Löhne, Abos) werden nicht vom Tag abgezogen: Sie gehen ins Monatsergebnis.

## Bevor Sie eine Zahl nennen

1. **Welcher Tag und welcher Stichzeitpunkt.** «Wie stehen wir?» ist heute bis jetzt; «der von gestern» ist der abgeschlossene Tag. Wenn es nicht gesagt wird, heute.
2. **Nie eine frühere Zahl.** Bei jeder Frage die Quelle noch einmal ansehen. Nicht die aus dem Gespräch, nicht die aus dem Kassenbuch.
3. **Wenn es Fremdwährung gibt,** der echte Tageskurs aus der Quelle, die Sie immer nutzen (immer dieselbe, in der Zeile vermerkt). Ohne Kurs kommt die Zahl in der Originalwährung heraus, und das wird gesagt.

## P1 · Der Gewinn des Tages

```
💰 [Tag] [Datum] · Stand [Uhrzeit]

Kassierte Einnahmen: [Betrag] ([N] Verkäufe · nach Kanal: …)
Erstattungen: −[Betrag]
Ausgaben des Tages: −[Betrag] (Werbung [x] · Material [y] · Gebühren [z])
GEWINN DES TAGES: [Betrag] 🟢/🔴

Nach Produkt oder Leistung: [jedes mit Verkäufen, Einnahmen, direkter Ausgabe und Gewinn, auch wenn es 0 ist]
Offen: [Quelle, die nicht geantwortet hat, falls vorhanden]
```

- **Alle Produkte oder Leistungen, auch wenn sie bei 0 stehen.** Eins, das fehlt, ist ein Eingabefehler, keine Null.
- Wenn Sie in zwei Kreisläufen verkaufen (Inland und Ausland, zwei Shops, zwei Währungen), **jeder für sich und nie gemischt**; die Summe unten, in einer einzigen Währung mit genanntem Kurs.
- Verkäufe aus einer Anzeige werden nach dem zugeordnet, was Zahlungsanbieter oder Shop sagen (die Herkunft der Bestellung), nicht nach dem, was es «scheint».

## P2 · Das Kassenbuch aktualisieren

- Eine Zeile pro echter Bewegung. Der Assistent schlägt sie aus den Quellen vor; Sie bestätigen, und er schreibt sie. Er trägt nie etwas «nach Augenmaß» ein.
- Eine Ausgabe ohne Beleg wird trotzdem eingetragen, mit `comprobante` = «sin» (ohne), und kommt auf die Liste für den Steuerberater.
- Ein abgeschlossener Tag wird nicht neu geschrieben: Wenn eine Erstattung oder Ausgabe spät kommt, **geht sie als Zeile mit heutigem Datum und der Notiz «gehört zu [Tag]» hinein**. So bleibt die Spur.

## P3 · Die Woche und der Monat

```
📊 [Monat]
Kassierte Einnahmen · Erstattungen · Direkte Ausgaben · BETRIEBLICHER GEWINN
Fixkosten des Monats (nach Kategorie) · ERGEBNIS DES MONATS
Nach Produkt oder Leistung: Tabelle
Nach Kanal: Tabelle
Was am meisten gebracht hat · Was am wenigsten · Was sich gegenüber dem Vormonat geändert hat
```

- Vor dem Monatsabschluss: Sicherstellen, dass alle Ausgaben da sind (Abos, Bankgebühren, gezahlte Steuern). Die Liste der Abos steht in `contexto/ficha-del-negocio.md` oder in `clientes-privado/suscripciones.md`.
- Wenn Sie Geld aus eigener Tasche hineingegeben haben, geht es getrennt als «Einlage», nicht als Einnahme.

## P4 · «Wie viel Geld ist da?» (festes Format)

```
SUMME: [Summe von allem]
Verfügbar (heute): Bank [x] · beim Zahlungsanbieter schon freigegeben [y] · bar [z]
Zu kassieren: beim Zahlungsanbieter noch nicht freigegeben [a] · Kunden, die schulden [b] (aus clientes-privado/cobros.csv)
Diese Woche zu zahlen: [c]
```

## P5 · Eine Zahl, die nicht stimmt

1. Woher jede Fassung kommt (welche Quelle, welcher Stichzeitpunkt).
2. Die Quelle noch einmal live ansehen.
3. Die üblichen Ursachen: brutto gegen netto (der Zahlungsanbieter nimmt seine Gebühr), der Tag des Werbekontos gegen Ihren Tag (Zeitzonen), ein doppelt gezählter Verkauf (Shop und Zahlungsanbieter sind dieselbe Zahlung), eine Erstattung, die schon abgezogen war.
4. Antwort in drei Zeilen: die Zahl, woher sie kommt und warum sie abweicht.

## P6 · Abgleich (einmal im Monat, 20 Minuten)

Jede Quelle gegen das Kassenbuch: Zahlungsanbieter, Bank, Bargeld, Werbe-Dashboard. Eine Tabelle Quelle für Quelle, Differenz und Ursache. Was sich nicht erklären lässt, wird so gesagt.

## Regeln

- Gewinn = echte Einnahmen minus echte Ausgaben. Nichts geschätzt.
- Nie dieselbe Zahlung doppelt zählen (Shop und Zahlungsanbieter).
- Kreisläufe und Währungen getrennt; die Summe mit genanntem Kurs.
- Alle Produkte, auch wenn sie bei 0 stehen.
- Ohne Quelle «keine Daten», nie null.
- Dieser Skill liest und aktualisiert das Kassenbuch. Er fasst keine Zahlungsanbieter an, bewegt kein Geld und bezahlt nichts.
- Kundendaten nur in `clientes-privado/`. Geschäftszahlen gehen nicht per Telegram oder E-Mail raus, außer Sie bitten darum.
