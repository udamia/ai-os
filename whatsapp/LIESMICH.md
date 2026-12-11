# Ein WhatsApp, das mit Ihren Preisen, Ihren Öffnungszeiten und Ihrer Art zu sprechen antwortet

Um es mit Ihrem Assistenten an der Seite zu machen, einen Schritt nach dem anderen, schreiben Sie `/einrichten-whatsapp`: Der Ablauf ist dabei, fertig zum Importieren.

Drei Stufen. Beginnen Sie mit Stufe 1: Sie dauert eine halbe Stunde und erledigt 80 % der wiederholten Nachrichten. Stufe 2 und 3 sind für den Fall, dass die Menge es verlangt.

| Stufe | Was sie tut | Was sie braucht | Wie lange es dauert |
|---|---|---|---|
| **1 · Fertige Antworten** | WhatsApp Business begrüßt von selbst, sagt, wenn Sie nicht da sind, und Sie antworten mit Kürzeln (`/preise`, `/termin`), die Ihr Assistent aus Ihrem Geschäftsdatenblatt geschrieben hat | Die App **WhatsApp Business** (kostenlos) und Ihr vollständiges Geschäftsdatenblatt | 30 Minuten |
| **2 · Echte Automatisierung** | Ein Ablauf, der jede Nachricht empfängt und nur die häufigen Fragen selbst beantwortet, den Rest an Sie weitergibt und den Kunden in Ihrer Tabelle einträgt | Die **offizielle WhatsApp-API** (Meta) und ein Werkzeug ohne Programmieren (Make, Zapier oder n8n) | Ein Nachmittag, plus die Freigabe durch Meta |
| **3 · Der, der mitdenkt** | Der Ablauf der Stufe 2, aber Claude schreibt die Antworten mit Ihrem Geschäftsdatenblatt, in Grenzen, die Sie setzen | Alles aus Stufe 2 plus ein Claude-API-Schlüssel (`apis/`) | Noch ein Nachmittag |

**Ihre feste Regel, auf allen drei Stufen:** Der Bot beantwortet nur, was in `kontext/geschaeftsdatenblatt.md` steht. Preise, Beschwerden, Notfälle und alles, was dort nicht steht, gehen an einen Menschen. Er erfindet nie etwas, verspricht nie etwas und fragt nie nach Kartendaten.

---

## Stufe 1 · Fertige Antworten (heute)

### Was der Assistent für Sie vorbereitet

Bitten Sie ihn: **«Richte meine WhatsApp-Antworten ein»** (Skill `whatsapp`). Er legt `whatsapp/meine-antworten.md` an, in Ihrem Ton und mit Ihren Daten:

- die **Begrüßungsnachricht** (sie geht nur beim ersten Mal raus, wenn jemand schreibt),
- die **Abwesenheitsnachricht** (außerhalb Ihrer Zeiten),
- zwischen **10 und 20 Schnellantworten** mit ihrem Kürzel: `/preise`, `/zeiten`, `/standort`, `/termin`, `/zahlung`, `/angebot`, `/danke`, `/nachfassen` und die für Ihre häufigen Fragen,
- die **Antwort für das, was er nicht weiß** («Ich bestätige Ihnen das gleich»), und
- den **Profiltext** (Beschreibung, Öffnungszeiten, Adresse, Webseite).

Sie können die Kürzel in deutsche Wörter umbenennen (`/preise`, `/zeiten`, `/termin` …): Sie sind nur für Sie zum Tippen im Chat.

### So fügen Sie sie in WhatsApp Business ein

Die Menüs unterscheiden sich etwas zwischen Android und iPhone; wenn ein Name nicht passt, suchen Sie den ähnlichsten.

1. **Installieren Sie WhatsApp Business** (eine eigene App; Sie können sie mit Ihrer jetzigen Nummer oder einer neuen nutzen). Beim Öffnen füllen Sie das Profil mit dem Text aus `meine-antworten.md` aus.
2. Tippen Sie auf die **drei Punkte** (Android) oder **Einstellungen** (iPhone) > **Business-Tools**.
3. **Begrüßungsnachricht:** «Begrüßungsnachricht senden» einschalten, den Text einfügen, «Alle» oder «Neue Kontakte» wählen.
4. **Abwesenheitsnachricht:** «Abwesenheitsnachricht senden» einschalten, den Text einfügen und **Eigener Zeitplan** mit den Zeiten aus Ihrem Geschäftsdatenblatt wählen.
5. **Schnellantworten:** auf **+** tippen, den Text einfügen, das Kürzel festlegen (ohne Schrägstrich: `preise`) und speichern. Für jede wiederholen. Im Chat tippen Sie `/`, und sie erscheinen.
6. **Labels** (freiwillig, sehr nützlich): Legen Sie «Neu», «Angebot geschickt», «Zu kassieren», «Kunde» an. Sie spiegeln `kunden-privat/nachfassen.csv`.
7. **Katalog** (wenn Sie Produkte oder Leistungen mit festem Preis verkaufen): **Business-Tools > Katalog**. Nur das eintragen, was laut Geschäftsdatenblatt «fest» ist.

📹 **Video 1 · «Ihre WhatsApp-Antworten in 10 Minuten»** (60 s): eine Bildschirmaufnahme vom Handy beim Einfügen von Begrüßung, Abwesenheitsnachricht und drei Schnellantworten. *[Platzhalter]*

### Was Sie mit dem machen, was reinkommt

Jeden Morgen (Skill `morgen`) schauen Sie in WhatsApp: Was Sie mit einem Kürzel beantwortet haben, ist erledigt; wer nach einem Angebot fragt, kommt in `nachfassen.csv` («trag [Name] ein, hat nach einem Angebot für X gefragt»); eine Beschwerde wird von Hand beantwortet, ruhig, am selben Tag (`vorlagen/bewertungen.md` hat den Ton).

---

## Stufe 2 · Echte Automatisierung, ohne Programmieren

### Bevor Sie anfangen: was die offizielle API ist und was sie kostet

- Die App WhatsApp Business **verbindet sich mit nichts außerhalb.** Damit ein Ablauf Nachrichten lesen und beantworten kann, brauchen Sie die **WhatsApp Business Platform** (die API von Meta, auch Cloud API genannt). Sie wird kostenlos auf **developers.facebook.com** mit Ihrem Meta-Konto und einer Telefonnummer aktiviert, die **nicht** in WhatsApp genutzt wird (oder Sie übertragen Ihre jetzige und verlieren für diese Nummer die Handy-App).
- **Kosten (geprüft auf der offiziellen Preisseite von Meta am 30.11.2026):** Nachrichten, die der Kunde Ihnen schickt, sind kostenlos. Innerhalb von 24 Stunden nach seiner letzten Nachricht sind Ihre Antworten «Service»-Nachrichten: Jede Nummer hat **1.000 kostenlose Service-Nachrichten pro Monat**; ab dem **1. Oktober 2026** werden die über dieser Grenze berechnet. Nachrichten, die Sie beginnen (Erinnerungen, Aktionen), werden immer berechnet, pro Nachricht, je nach Land; sie brauchen eine von Meta **freigegebene Vorlage** und eine hinterlegte Karte. Für ein kleines Geschäft, das nur antwortet, bleibt es fast immer im kostenlosen Bereich. Prüfen Sie den Tarif Ihres Landes im Abschnitt «Rate cards» dieser Seite, bevor Sie entscheiden.
- **Nutzen Sie keine** «inoffiziellen» Verbindungen per QR-Code, die versprechen, die API zu umgehen: Meta sperrt Nummern dafür.
- **Datenschutz:** Wer Kundennachrichten über Make, Zapier oder n8n leitet, gibt Daten an diese Dienste weiter. In der EU brauchen Sie dafür in der Regel einen Auftragsverarbeitungsvertrag mit dem Anbieter und einen Hinweis in Ihrer Datenschutzerklärung. Lassen Sie es im Zweifel prüfen.

### Die drei Werkzeuge ohne Programmieren

| Werkzeug | Vorteile | Nachteile | Für wen |
|---|---|---|---|
| **Make** | Hat das Modul WhatsApp Business Cloud fertig; visuell; kostenloses Abo zum Ausprobieren | Sie zahlen pro Vorgang, wenn es wächst | Die meisten: Hier anfangen |
| **Zapier** | Am schnellsten eingerichtet; Tausende Apps | Am teuersten, wenn es wächst; WhatsApp geht über «Webhooks» in bezahlten Abos | Wenn Sie es schon nutzen |
| **n8n** | Am günstigsten bei viel Menge; kann auf einem eigenen Server laufen (auch in der EU) | Braucht etwas mehr Geschick; der WhatsApp-Baustein ist offiziell | Wenn jemand es Ihnen installiert oder Sie schon n8n Cloud bezahlen |

Eine andere, noch einfachere Möglichkeit: eine **Plattform mit gemeinsamem Posteingang** (es gibt mehrere; suchen Sie «WhatsApp Posteingang für kleine Unternehmen» in Ihrem Land). Sie geben Ihnen die verbundene Nummer, automatische Antworten und Labels gegen eine Monatsgebühr, ohne Make anzufassen. Sie verlieren Flexibilität und zahlen jeden Monat, bauen aber nichts.

### Der Ablauf, den Sie bauen (in allen dreien gleich)

Er steht Schritt für Schritt in `ablaeufe/ablauf-faq.md`. Kurz gesagt:

1. **Auslöser:** Eine Nachricht kommt bei der Nummer an (Webhook der WhatsApp Cloud API).
2. **Filter:** Wenn es ein bekannter Kunde mit offenem Gespräch ist, geht es weiter; wenn jemand zum ersten Mal schreibt, geht die Begrüßung raus.
3. **Einordnen:** Passt die Frage zu einer der häufigen? (über Stichwörter: «Preis», «Öffnungszeiten», «wo», «Termin», «Zahlung»). Wenn ja, antwortet er mit dem Text aus `meine-antworten.md`.
4. **Wenn nicht:** Er antwortet «Ich bestätige Ihnen das gleich» und **benachrichtigt Sie** (Telegram, E-Mail oder eine Zeile in Ihrer Tabelle) mit der Nachricht des Kunden.
5. **Eintragen:** Jedes neue Gespräch fügt eine Zeile in Ihre Nachfass-Tabelle ein (Google Sheets oder die CSV).
6. **Nie:** kassieren, Fristen versprechen, Preise nennen, die nicht im Geschäftsdatenblatt stehen, Beschwerden beantworten.

📹 **Video 2 · «Der Ablauf in Make, von Anfang bis Ende»** (60 s, beschleunigt): das Szenario anlegen, der WhatsApp-Webhook, der Stichwortfilter, die Antwort und die Benachrichtigung. *[Platzhalter]*

### Worum Sie den Assistenten bitten

- «Bereite das Blatt für den WhatsApp-Ablauf vor» → `ablaeufe/ablauf-datenblatt.md` mit den Stichwörtern jeder häufigen Frage, dem Text jeder Antwort und der Regel zur Weitergabe, aus Ihrem Geschäftsdatenblatt.
- «Führe mich durch die Aktivierung der WhatsApp-API» → Er führt Sie Schritt für Schritt durch developers.facebook.com, **ohne dass Sie einen Token in den Chat einfügen**: Tokens gehören nach Make/n8n, nie in diesen Ordner.

---

## Stufe 3 · Der, der mitdenkt (Antworten, die Claude schreibt)

Wie Stufe 2, aber in Schritt 3 geht die Nachricht des Kunden statt über Stichwörter über die API an Claude, mit dem **Bot-Prompt** (`ablaeufe/bot-prompt.md`), der Ihr Geschäftsdatenblatt und die festen Regeln enthält. Claude gibt die Antwort zurück oder das Wort `WEITERLEITEN` (weitergeben), und der Ablauf handelt danach.

- API-Schlüssel: mit Ausgabenlimit erstellen und **in Make/n8n** speichern, nicht in diesem Ordner (`apis/LIESMICH.md` erklärt, wie man ihn erstellt und ein Limit setzt).
- Kosten: Eine kurze Antwort kostet einen Bruchteil eines Cents. Bei 300 Nachrichten im Monat kaum mehr als ein Kaffee.
- **Zuerst im Schattenmodus:** eine Woche, in der Claude die Antwort schreibt, der Ablauf sie aber **an Sie** statt an den Kunden schickt. Sie lesen 20 oder 30, korrigieren den Prompt und lassen ihn erst dann antworten.
- Was der Bot nie tut, auch wenn der Kunde darauf besteht: Preise außerhalb des Geschäftsdatenblatts nennen, Termine bestätigen (das machen Sie oder Ihr Kalender), über Gesundheit, Geld oder Rechtsthemen sprechen, über «das schauen wir uns beim Termin an» hinaus.

📹 **Video 3 · «Eine Woche im Schattenmodus und dann allein»** (45 s): wie man liest, was der Bot geantwortet hätte, und wie man den Prompt korrigiert. *[Platzhalter]*

---

## Fragen, die immer kommen

- **Verliere ich mein privates WhatsApp?** Nein. WhatsApp Business kann auf demselben Handy mit einer anderen Nummer laufen oder mit Ihrer jetzigen Nummer (und Ihr privates wechselt auf eine andere). Für die API (Stufe 2) ist eine Nummer nur fürs Geschäft besser.
- **Was, wenn der Kunde etwas Seltsames schreibt?** Der Bot sagt «Ich bestätige Ihnen das gleich» und benachrichtigt Sie. Lieber eine kurze, wahre Antwort als eine erfundene.
- **Kann ich Aktionen verschicken?** Ja, mit von Meta freigegebenen Vorlagen und gegen Bezahlung pro Nachricht, nur an Menschen, die zugestimmt haben, sie zu bekommen. Machen Sie es vorsichtig: Blockierungen senken die Qualitätsbewertung der Nummer.
- **Und die Kundendaten?** Sie bleiben in WhatsApp und in Ihrer Tabelle. Kopieren Sie sie nicht in diesen Ordner außerhalb von `kunden-privat/`.
