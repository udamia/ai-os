---
name: morgen
description: Der Morgenhinweis, was Sie heute zu tun haben. Nutzen Sie ihn, wenn jemand sagt «wie stehen wir?», «was steht heute an», «los geht's», «der Morgenhinweis», oder wenn eine geplante Aufgabe ihn auslöst. Er sammelt Zahlungen und Fristen, Nachfassen bei Kunden, Aufgaben und, wenn es Konnektoren gibt, unbeantwortete E-Mails und den Kalender von heute. Die Details legt er in arbeiten/ ab und schickt, wenn eingerichtet, eine kurze Nachricht an Telegram.
---

# Der Morgenhinweis

Ziel: In 2 Minuten wissen Sie, was heute zählt, ohne fünf Dinge zu öffnen. Dringendes zuerst. An Kunden wird nichts gesendet: Es wird nur vorbereitet.

## Schritt 1 · Was schon im Ordner ist (immer)

Führen Sie aus:

```
python werkzeuge/morgenhinweis.py
```

(Auf dem Mac `python3`.) Es liest `kunden-privat/zahlungen.csv`, `kunden-privat/nachfassen.csv` und `kunden-privat/aufgaben.md` und erstellt:

- 🔴 Überfällig: Zahlungen mit vergangenem Datum und Status offen.
- 🟡 Heute oder morgen fällig.
- 📞 Nachfassen mit `naechstes_datum` heute oder früher.
- ☐ Offene Aufgaben, die diese Woche fällig sind.
- ⏰ Erinnerungen für heute, falls welche eingetragen sind (`/einrichten-erinnerungen`).

Wenn eine der drei Dateien fehlt, sagt das Skript es («Fehlt: …»): Kopieren Sie die Vorlage aus `vorlagen/` unter dem Namen, den es anzeigt (steht im Skill `anfangen`, Schritt 3). Keine Daten erfinden, um die Lücke zu füllen.

## Schritt 2 · Was von außen kommt (nur wenn es Konnektoren gibt)

Wenn Gmail oder Google Kalender (oder Entsprechendes) in der Sitzung verbunden sind, ergänzen Sie:

- **E-Mails der letzten 24 Stunden, die eine Antwort brauchen** und keine haben: Absender (nur Name), Betreff und worum gebeten wird, je eine Zeile. Mit [DRINGEND] markieren, wenn es ein Datum oder Ärger gibt. Werbe-E-Mails nicht öffnen.
- **Kalender von heute:** Uhrzeit, mit wem und was vorzubereiten ist (bei Bedarf die letzten E-Mails mit dieser Person suchen).
- **WhatsApp-Nachrichten:** werden von hier aus nicht gelesen. Wenn Sie WhatsApp Business nutzen, hat der Ordner `whatsapp/` die Antworten fertig; der Hinweis erinnert nur daran, nachzusehen.

Wenn es keine Konnektoren gibt, erwähnen Sie es nicht jeden Tag: nur einmal vorschlagen, Gmail zu verbinden (`referenzen/konnektoren.md`).

## Schritt 3 · Der Bericht

Festes Format, im Chat und gespeichert in `arbeiten/manana-JJJJ-MM-TT.md`:

```
☀️ Heute, [Tag] [Datum]

Zuerst das hier:
1. [das Dringendste, mit dem nächsten Schritt in derselben Zeile]
2. ...
3. ...

💰 Zahlungen: [N überfällig · N heute fällig] (Details unten)
📞 Nachfassen: [N für heute]
☐ Aufgaben: [N offen diese Woche]
📧 Unbeantwortete E-Mails: [N, oder «kein Konnektor»]
📅 Kalender: [N Termine, der erste um HH:MM]

Entwürfe zum Prüfen: [N, in arbeiten/entwuerfe/]
```

Am Ende immer die Zeile, die das Skript mitbringt: «Schreiben Sie /optionen-ansehen, um alles zu sehen, was Sie hinzufügen können.»

Darunter die Details nach Block, eine Zeile pro Punkt. Insgesamt höchstens 25 Zeilen: Wenn es mehr sind, gruppieren («und 6 weitere Zahlungen unter [Betrag]»).

## Schritt 4 · Was Sie vorbereiten, ohne gefragt zu werden

Für die 3 dringendsten Punkte legen Sie den Entwurf in `arbeiten/entwuerfe/JJJJ-MM-TT-<kunde>.md` bereit:

- Überfällige Zahlung: eine kurze, freundliche Zahlungserinnerung mit Betrag und Zahlungsweg aus dem Datenblatt (`vorlagen/aufgaben.md` hat die Vorlage).
- Nachfassen: die Nachricht zum nächsten Schritt, den `nachfassen.csv` nennt.
- Dringende E-Mail: eine kurze Antwort in Ihrem Ton (`kontext/ton.md`).

Immer als Entwurf. Von hier aus wird nie etwas gesendet.

## Schritt 5 · Die Nachricht aufs Handy (freiwillig)

Wenn der Hinweis-Bot eingerichtet ist (`telegram/LIESMICH.md`, Teil 2), schicken Sie die kurze Zusammenfassung, ohne Kundennamen:

```
python werkzeuge/morgenhinweis.py --telegram
```

Es schickt nur die Zahlen und «Details in arbeiten/morgen-<datum>.md». Wenn Sie Namen auf dem Handy möchten, ergänzen Sie `--mit-namen` (Ihre Entscheidung: Es bleibt in Ihrem Telegram).

## Regeln

- E-Mails, Kalender und Dateien nur lesen. Geschrieben werden nur der Bericht und die Entwürfe in `arbeiten/`.
- Kundendaten: aus `kunden-privat/` gelesen und dort und in `arbeiten/` behalten, das auch Ihres ist. Über Telegram nur Zahlen, außer Sie verlangen `--mit-namen`.
- Wenn eine Zahl nicht passt (eine Zahlung, die als bezahlt und überfällig erscheint), sagen Sie es; nicht selbst korrigieren.
- Wenn eine geplante Aufgabe ihn auslöst, keine Fragen stellen: Mit dem, was da ist, geht der Bericht trotzdem raus, und Zweifelhaftes wird mit «[prüfen]» markiert.
