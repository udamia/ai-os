---
name: einrichten-meta
description: Erstellt mit der Person ihre eigene Meta-App, die WhatsApp und Instagram mit diesem Zweitgehirn verbindet, mit Berechtigungen, Schlüsseln und Test. Wird nur genutzt, wenn der Befehl /einrichten-meta geschrieben wird (in Codex $einrichten-meta). Meta im Gespräch zu erwähnen, startet ihn nicht.
disable-model-invocation: true
---

# Ihre Meta-App

Sie ist ein eigener Ausweis auf den Namen ihres Geschäfts, damit ihre Werkzeuge mit WhatsApp und Instagram sprechen. Man erstellt sie einmal, und sie gilt für beide. Das Erstellen ist kostenlos.

**So arbeiten Sie:** ein Schritt pro Nachricht. Sie nennen die Adresse, den Namen des Knopfes und was zu sehen ist, wenn es geklappt hat. Erklären Sie jeden Knopf in einfachen Worten, einen nach dem anderen. Zeigt der Bildschirm etwas anderes, erzählt sie, was dort steht, oder schickt einen Screenshot, auf dem keine Schlüssel zu sehen sind.

Fragen Sie nur eine Sache: «Möchten Sie sie für WhatsApp, für Instagram oder für beide?» und machen Sie nur, was dazugehört. Der Stand kommt in `kontext/meine-meta-app.md`: Name der App, App ID, Kennungen und erledigte Schritte. Schlüssel gehören nicht dorthin.

## Schritt 1 · Ihr Entwicklerkonto
1. https://developers.facebook.com > **Get Started** (oder **My Apps**, wenn es schon eines gibt), mit ihrem üblichen Facebook.
2. Sie nimmt die Bedingungen an, bestätigt ihr Telefon und wählt eine beliebige Rolle.

## Schritt 2 · Ihr Geschäft bei Meta
https://business.facebook.com > **Konto erstellen**: Name des Geschäfts, ihr Name und ihre E-Mail. Schaltet sie schon Anzeigen oder betreut sie eine Seite, gibt es das Konto wahrscheinlich schon: Dann wird dieses genommen.

## Schritt 3 · Die App
1. https://developers.facebook.com/apps > **Create app**. Name («Assistent von [Geschäft]») und E-Mail.
2. Wofür sie genutzt wird (**Use cases**): **Connect with customers through WhatsApp** und, wenn sie Instagram möchte, der Eintrag für Instagram (Inhalte veröffentlichen und Nachrichten). Ist der zweite grau, wird er später unter **Use cases > Add use case** hinzugefügt; fehlt er, erstellt man eine zweite App mit **Other > Business** und fügt dort das Produkt **Instagram** hinzu.
3. Sie wählt ihr Geschäft (Schritt 2) > **Create app**.
4. Notieren Sie die **App ID** in `kontext/meine-meta-app.md`.

## Schritt 4 · Veröffentlichen
Um Nachrichten ihrer Kunden zu erhalten, muss die App veröffentlicht sein. Meta möchte eine Seite mit ihrer Datenschutzerklärung, ihren Bedingungen und einem Symbol.
1. Erstellen Sie `arbeiten/landing/datenschutz.html` aus `landing/datenschutz.html` und den Angaben des Datenblatts. Zeigen Sie die Seite und veröffentlichen Sie sie wie die Verkaufsseite (`landing/veroeffentlichen.md`).
2. **App settings > Basic:** **Privacy Policy URL** und **User data deletion** mit dieser Adresse; **Terms of Service URL**, dieselbe mit `#terminos` am Ende; **App icon**, ein Quadrat von 1024 × 1024 mit ihrem Logo; **Category**, die ihrer Branche. **Save changes**.
3. Menü **Publish > Go live**. Möchte Meta das Geschäft verifizieren, sagt dieselbe Seite, welche Dokumente dazukommen; während der Prüfung lässt sich alles mit der Testnummer ausprobieren.

## Schritt 5 · WhatsApp
1. In der App: **WhatsApp > API Setup**. Meta erstellt eine Testnummer. Ihr Handy bei **To** eintragen und auf **Send message** tippen: Sie bekommt eine Nachricht.
2. Ihre Nummer: **Add phone number**, mit einer, die SMS oder Anrufe empfängt und in keiner WhatsApp-App läuft. Name des Geschäfts und der Code, der ankommt.
3. Notieren Sie in `kontext/meine-meta-app.md` die **Phone number ID** und die **WhatsApp Business Account ID** (kann auch **Messaging account ID** heißen).
4. Die Karte: https://business.facebook.com/latest/billing_hub > das WhatsApp-Konto > Zahlungsart hinzufügen. Aktuelle Preise: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. Der dauerhafte Schlüssel: https://business.facebook.com/settings > **Systembenutzer > Hinzufügen** (Rolle Administrator) > **Assets zuweisen**: ihre App, ihr WhatsApp-Konto und, falls getrennt aufgeführt, ihr Messaging-Konto, mit voller Kontrolle > **Token generieren** mit den Berechtigungen `business_management`, `whatsapp_business_messaging` und `whatsapp_business_management` und Ablauf **Nie**. Sie kopiert ihn und fügt ihn direkt in n8n ein (`/einrichten-whatsapp`, Schritt 3d).
6. Führen Sie `python whatsapp/verbindung_pruefen.py --abrir` aus: In einem eigenen Fenster wird ihre Nummer aktiviert (sie wählt eine 6-stellige PIN), geprüft, ob alles verbunden ist, und ergänzt, was fehlt.

## Schritt 6 · Instagram
1. In der App: **Instagram > API setup with Instagram login**. In Teil 1 müssen die Berechtigungen zum Veröffentlichen von Inhalten stehen (`instagram_business_content_publish`).
2. **Add account**: Sie meldet sich mit ihrem professionellen Instagram an und stimmt zu. Das Konto muss öffentlich sein.
3. **Generate token**: Mit diesem Schlüssel geht es bei `/einrichten-instagram` weiter, Schritt 3.

## Schritt 7 · Nachrichten von Instagram und Messenger
Sie werden unter **Meta Business Suite > Postfach > Automatisierungen** eingerichtet: Antwort auf die erste Nachricht und häufige Fragen, mit den Texten aus `whatsapp/meine-antworten.md`. Offizielle Anleitung: https://www.facebook.com/business/help/318238182723007

## Am Ende
Zeigen Sie in drei Zeilen, was verbunden ist. Ergänzen Sie `- [x] /einrichten-meta` in `kontext/meine-optionen.md` und notieren Sie in `entscheidungen/protokoll.md`: «[Datum] · Meta-App erstellt».

Offizielle Anleitungen: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
