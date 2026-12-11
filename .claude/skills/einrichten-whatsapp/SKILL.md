---
name: einrichten-whatsapp
description: Lässt das WhatsApp des Geschäfts mit den Preisen, Öffnungszeiten und Worten aus dem Datenblatt antworten. Zuerst die fertigen Antworten, dann der WhatsApp-Agent in der App und der vollständige Weg mit der offiziellen API von Meta und n8n, mit einem Ablauf, der fertig zum Importieren ist. Wird nur genutzt, wenn der Befehl /einrichten-whatsapp geschrieben wird (in Codex $einrichten-whatsapp). WhatsApp im Gespräch zu erwähnen, startet ihn nicht; zum Schreiben oder Ändern von Antworten gibt es den Skill whatsapp.
disable-model-invocation: true
---

# Ihr WhatsApp antwortet

Sie gehen an der Seite der Person: ein Schritt pro Nachricht, in einfachen Worten, und Sie warten auf ihr «fertig», bevor der nächste kommt. Die Namen der Knöpfe können leicht abweichen: Sagen Sie, wie er heißt und wo er ist.

**Woher alles kommt:** `kontext/geschaeftsdatenblatt.md`. Fehlen Preise, Öffnungszeiten oder häufige Fragen, fragen Sie zuerst danach, eins nach dem anderen, und speichern Sie sie im Datenblatt.

**Was beantwortet wird:** was im Datenblatt steht. Reklamationen, dringende Fälle und alles andere kommen zur Person.

## Schritt 1 · Die fertigen Antworten

Wenn `whatsapp/meine-antworten.md` noch [Klammern] hat, folgen Sie dem Skill `whatsapp`, Stufe 1, bis die Antworten in der App **WhatsApp Business** eingefügt sind: Begrüßung, Abwesenheitsnachricht und Schnellantworten. Damit antwortet die Person schon in Sekunden.

Danach erzählen Sie in je einer Zeile die zwei Wege, wie es allein antwortet, und machen mit dem weiter, den sie nennt:

- **Der WhatsApp-Agent:** lebt in der App, mit ihrer bisherigen Nummer. Eine halbe Stunde oder etwas mehr.
- **Der vollständige Weg:** eine Nummer des Geschäfts, verbunden mit der offiziellen API, mit einem Ablauf, der antwortet, ihr über Telegram Bescheid gibt und jeden Kunden einträgt. Ein Nachmittag.

## Schritt 2 · Der WhatsApp-Agent

Das ist der offizielle Agent von Meta («Meta Business Agent»). Er antwortet in der App, und die Person steigt in den Chat ein, wann sie möchte.

1. Auf dem Handy: **WhatsApp Business > Tools > Meta Business Agent** (kann auch KI-Agent oder KI für Unternehmen heißen). Meta schaltet ihn Konto für Konto frei: Ist der Knopf noch nicht da, soll sie die App aktualisieren und noch einmal nachsehen; erscheint er weiterhin nicht, nimmt sie den vollständigen Weg.
2. Sie tippt darauf, meldet sich an und verknüpft ihr Konto, wenn danach gefragt wird. Auf diesem Bildschirm zeigt Meta, was ihr Tarif enthält: Sie lesen es zusammen vor dem **Bestätigen**. Aktuelle Tarife und Preise: https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/
3. Inzwischen schreiben Sie `whatsapp/fuer-den-meta-agenten.md` mit vier Blöcken zum Kopieren und Einfügen: **Wissen** (Leistungen, als «fest» markierte Preise, Öffnungszeiten, Gebiet, Zahlungsarten und die häufigen Fragen), **Persönlichkeit** (Anrede und Ton aus `kontext/ton.md`), **Anweisungen** («wenn es nicht in diesen Angaben steht, sag, dass [Name] es bestätigt»; «Termine bestätigt [Name]»; «höchstens 4 Zeilen») und **Wann der Chat an mich geht** (Reklamationen, Erstattungen, dringende Fälle, der Wunsch nach einem Menschen).
4. Sie fügt jeden Block an seinem Platz ein und stellt im Test der App fünf Fragen: einen Preis, eine Öffnungszeit, etwas, das nicht im Datenblatt steht, eine Reklamation und «ich möchte mit einem Menschen sprechen». Passen Sie die Texte an, bis alle fünf gut sind.
5. Sie schaltet ihn für neue Kunden ein und die Abwesenheitsnachricht aus, so antwortet zu jeder Zeit der Agent. In den ersten Tagen liest sie die Chats: Was sie ändern möchte, korrigieren Sie im Text.

Offizielle Informationen: https://faq.whatsapp.com/291930066973116

## Schritt 3 · Der vollständige Weg

Das WhatsApp des Geschäfts wird mit der offiziellen API von Meta verbunden. Es antwortet Tag und Nacht, auch bei ausgeschaltetem Computer, denn der Ablauf lebt in **n8n**, einem Werkzeug im Internet. Alles andere beantwortet die Person von Telegram aus: Sie wischt die Nachricht zur Seite, schreibt, und beim Kunden kommt es über WhatsApp an.

**Was sie dafür nutzt:**
- Eine Nummer für das Geschäft, die in keiner WhatsApp-App läuft: Eine eigene SIM-Karte ist am bequemsten. Ihre jetzige Nummer bleibt auf dem Handy, wie sie ist.
- Ihre Meta-App. Hat sie noch keine, zuerst `/einrichten-meta`.
- Ein Konto bei n8n: Es gibt eine kostenlose Testphase und danach einen Monatstarif. Aktueller Preis: https://n8n.io/pricing/
- Eine bei Meta hinterlegte Karte. Jede Nummer hat jeden Monat kostenlose Antworten; weitere werden je nach Land berechnet. Aktuelle Preise: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### 3a · Ihr Bot für Hinweise
Ein eigener nur dafür, nicht der aus `/einrichten-telegram`. In Telegram **@BotFather** > `/newbot` > Name «WhatsApp von [Geschäft]» > Benutzername, der auf `bot` endet. Sie öffnet den Chat des Bots und tippt auf **Starten**. Der Schlüssel, den BotFather ihr gibt, wird in n8n eingefügt (Schritt 3d).

Die Hinweise gehen an die Nummer ihres Chats. Hat sie `/einrichten-telegram` gemacht, ist sie schon gespeichert. Wenn nicht, schreibt sie **@userinfobot** und gibt Ihnen die Nummer, die er antwortet (es ist eine Benutzernummer, kein Schlüssel): Sie kommt als `telegram_chat` in das Datenblatt des Ablaufs.

### 3b · Das Datenblatt des Ablaufs
Schreiben Sie `whatsapp/ablaeufe/mein-datenblatt.json` in derselben Form wie `whatsapp/ablaeufe/beispiel-datenblatt.json`:
- Ein Thema für jede Sache, nach der gefragt wird (Preise, Öffnungszeiten, Gebiet, Termine, Zahlung und jede häufige Frage), mit dem Text aus `meine-antworten.md`.
- In `palabras`, wie die Leute es schreiben: mehrere pro Thema, lieber kurze Wendungen («was kostet», «welche tage») als einzelne Wörter, die auf alles passen.
- Nur Preise, die als «fest» markiert sind; die anderen mit «ab».
- `modo`: `"mirando"`.

Führen Sie `python whatsapp/ablauf_bauen.py --revisar` aus und ergänzen Sie, was verlangt wird. Zeigen Sie drei Antworten: «Klingt das nach Ihnen?».

### 3c · Bauen
`python whatsapp/ablauf_bauen.py` legt `whatsapp/ablaeufe/mein-ablauf-n8n.json` an.

### 3d · n8n
1. Sie erstellt ihr Konto bei **n8n.io** und öffnet ihren Bereich.
2. **Create workflow** > Menü **⋯** oben rechts > **Import from File** > `mein-ablauf-n8n.json` (liegt in ihrem Ordner, unter `whatsapp/ablaeufe`).
3. **Mit Beispielen testen** ausführen und im Baustein **Was hinausgeht** zusammen ansehen, was auf jede Nachricht geantwortet wird. Um etwas zu ändern: Sie korrigieren `mein-datenblatt.json`, wiederholen Schritt 3c und fügen `mein-datenblatt-zum-einfuegen.txt` in den Baustein **Mein Datenblatt** ein.
4. Die Schlüssel werden in n8n eingefügt, in jedem Baustein unter **Credential > Create new credential**:
   - **Eine WhatsApp kommt an** (WhatsApp OAuth): *Client ID* = App ID und *Client Secret* = App Secret. Sie stehen in ihrer Meta-App, **App settings > Basic**.
   - **Über WhatsApp antworten** und **Meine Antwort senden** (WhatsApp API): *Access Token* = der dauerhafte Schlüssel, und *Business Account ID*. Beide kommen aus `/einrichten-meta`.
   - **Die Telegram-Bausteine**: *Access Token* = der Schlüssel des Bots aus Schritt 3a.
5. Auf **Publish** (oder **Activate**) tippen.

Die Schlüssel gehen direkt von Meta oder von BotFather zu n8n. Taucht einer im Chat auf, begleiten Sie sie beim Erzeugen eines neuen: So hat den gültigen nur sie.

### 3e · Das erste Gespräch
1. Sie schreibt von einem anderen Handy an die Nummer des Geschäfts: «Hallo, was kostet…?». Im **Modus «mirando»** geht an den Kunden nichts hinaus: Sie bekommt in Telegram die Nachricht und das, was der Assistent geantwortet hätte.
2. Sie wischt diesen Hinweis zur Seite und schreibt eine Antwort: Sie muss auf dem anderen Handy ankommen.
3. Kommt die Nachricht nicht bei n8n an, führen Sie `python whatsapp/verbindung_pruefen.py --abrir` aus: In einem eigenen Fenster wird die Verbindung zu Meta geprüft und vervollständigt. Sehen Sie auch nach, ob die App veröffentlicht ist (`/einrichten-meta`, Schritt 4).

### 3f · Allein antworten lassen
Nach ein paar Tagen mit den Hinweisen, wenn sie sagt, dass ihr die Antworten gefallen: Ändern Sie `modo` auf `"solo"`, wiederholen Sie Schritt 3c und fügen Sie `mein-datenblatt-zum-einfuegen.txt` in den Baustein **Mein Datenblatt** ein > speichern und **Publish**.

Wenn sie jemandem von Telegram aus antwortet, überlässt ihr der Assistent diesen Chat für einige Stunden. Mit «mach du weiter» als Antwort auf den Hinweis übernimmt er wieder.

WhatsApp erlaubt Antworten in den 24 Stunden nach der letzten Nachricht jedes Kunden. Um später zu schreiben, nimmt die Person ihr Telefon: Der Hinweis enthält den Link.

### 3g · Ihre Kunden, in ihrem Ordner
In n8n **Data tables > WhatsApp-Kunden > ⋯ > Download CSV**, danach `python whatsapp/kunden_holen.py <Datei>`: Das fügt jede Person in `kunden-privat/nachfassen.csv` ein, und am nächsten Morgen sagt `/morgen` schon, wem zu schreiben ist.

### Damit auch Claude mitdenkt
Für Fragen, die das Datenblatt beantwortet, die aber mit anderen Worten kommen. In `mein-datenblatt.json` `"usar_claude": true`; wiederholen Sie Schritt 3c, importieren Sie den Ablauf und tragen Sie im Baustein **Claude fragen** einen API-Schlüssel mit Ausgabenlimit ein (`apis/LIESMICH.md`). Was Claude schreibt, wird geprüft, bevor es hinausgeht: Nennt es eine Zahl, die nicht im Datenblatt steht, kommt die Nachricht zur Person.

## Wenn sich die Preise ändern
Zuerst das Geschäftsdatenblatt, dann `meine-antworten.md`, `fuer-den-meta-agenten.md` und `mein-datenblatt.json` (die, die sie nutzt), und das Passende einfügen. Sagen Sie ihr, welche Antworten sich geändert haben.

## Immer
- Die Nummer wird über die offiziellen Wege von Meta verbunden, die in dieser Anleitung: So ist sie immer gut aufgehoben.
- Notieren Sie in `entscheidungen/protokoll.md`: «[Datum] · WhatsApp: [Weg] läuft».
