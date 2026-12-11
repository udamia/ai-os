---
name: einrichten-instagram
description: Verbindet das professionelle Instagram-Konto über die offizielle API von Meta und veröffentlicht Fotos, Karussells und Reels, nachdem gezeigt wurde, wie sie aussehen, samt Wochenkalender. Zeigt auch den Weg ohne Verbindung, mit der Meta Business Suite. Wird nur genutzt, wenn der Befehl /einrichten-instagram geschrieben wird (in Codex $einrichten-instagram). Instagram im Gespräch zu erwähnen, startet ihn nicht.
disable-model-invocation: true
---

# Ihr Instagram, mit Ihrem Assistenten

Am Ende sagt die Person «Veröffentliche das Foto der heutigen Arbeit», sieht, wie es aussieht, und mit ihrem Ja erscheint es auf ihrem Konto.

**So arbeiten Sie:** ein Schritt pro Nachricht, Sie warten auf ihr «fertig». Beginnen Sie mit `python instagram/veroeffentlichen.py --revisar` (auf dem Mac `python3`): Ist das Konto schon verbunden, gehen Sie direkt zu «Veröffentlichen».

Erzählen Sie jeden Weg in einer Zeile und machen Sie mit dem weiter, den sie nennt:
- **Mit der Meta Business Suite:** Sie bereiten den Beitrag vor, und sie lädt ihn hoch oder plant ihn mit Tag und Uhrzeit. Ein paar Minuten.
- **Verbunden:** Sie bereiten ihn vor, zeigen ihn und veröffentlichen ihn mit ihrem Ja. Eine halbe Stunde oder etwas mehr, nur einmal.

## Mit der Meta Business Suite

1. Am Computer öffnet sie https://business.facebook.com mit dem Facebook- oder Instagram-Konto ihres Geschäfts.
2. Sie legen Fotos und Text in `arbeiten/instagram/` ab, fertig zum Kopieren (Skill `organische-inhalte`).
3. **Planer > Beitrag erstellen**: Sie wählt Instagram, lädt die Fotos hoch, fügt den Text ein und wählt **Veröffentlichen** oder **Planen** mit Tag und Uhrzeit.

## Verbunden

### Schritt 1 · Ihr Konto
In Instagram: **Einstellungen > Kontotyp und Tools > Zu professionellem Konto wechseln** (Unternehmen oder Creator, kostenlos). Und das Konto soll **öffentlich** sein.

### Schritt 2 · Ihre Meta-App
Hat sie noch keine, folgen Sie `/einrichten-meta` mit dem Instagram-Teil und kommen Sie zurück. Um auf dem eigenen Konto zu veröffentlichen, reicht diese App, ohne die Prüfung durch Meta.

### Schritt 3 · Der Schlüssel
1. Unter https://developers.facebook.com/apps ihre App > **Instagram > API setup with Instagram login** > **Generate token** neben ihrem Konto > anmelden > Berechtigungen annehmen > Schlüssel kopieren.
2. Führen Sie `python instagram/veroeffentlichen.py --abrir-llave` aus: Es öffnet sich ein Fenster, sie fügt ihn ein und drückt Enter. Er bleibt auf ihrem Computer gespeichert, nur für sie. Danach erneuert er sich bei jeder Veröffentlichung von allein; vergehen zwei Monate ohne Veröffentlichung, erzeugt sie mit diesem Schritt einen neuen.
3. `python instagram/veroeffentlichen.py --revisar` zeigt den Namen ihres Kontos.

Taucht der Schlüssel im Chat auf, erzeugt sie einen neuen: So hat den gültigen nur sie.

## Veröffentlichen (immer in dieser Reihenfolge)

1. Schreiben Sie den Text mit dem Skill `organische-inhalte`, im Ton des Datenblatts, und speichern Sie ihn in `arbeiten/instagram/text.txt`.
2. Die Fotos: zuerst ihre eigenen. Hochformat 1080 × 1350 oder quadratisch 1080 × 1080. Wurde ein Bild oder Video mit KI erstellt, ergänzen Sie `--ia`: Instagram zeigt das im Beitrag an.
3. `python instagram/veroeffentlichen.py preparar <Foto oder Fotos oder Video> --texto arbeiten/instagram/text.txt`. Die Vorschau öffnet sich.
4. Fragen Sie: «Soll ich es so veröffentlichen?». Ändert sich etwas, korrigieren Sie und bereiten es neu vor.
5. **Nur mit einem Ja zu dieser Vorschau:** `python instagram/veroeffentlichen.py publicar "<Ordner>" --ok <Code>`. Ein Ja gilt für diesen einen Beitrag. Hat sich danach etwas geändert, bittet das Programm, ihn noch einmal anzusehen.
6. Geben Sie ihr den Link. Beim ersten Mal öffnet sie ihr Profil auf einem anderen Handy und sieht den Beitrag dort.

Für das erste Mal schickt `ensayar "<Ordner>"` alles an Instagram und hält kurz vor dem Veröffentlichen an.

## Der Wochenkalender

«Bereite die Inhalte der Woche vor»: Der Skill `organische-inhalte` füllt `vorlagen/wocheninhalte.md` in `arbeiten/inhalte/` aus. Jeden Tag kann der Morgenhinweis den Beitrag des Tages mitbringen: Sie zeigen ihn, und mit ihrem Ja erscheint er. Was veröffentlicht wurde, steht in `arbeiten/instagram/protokoll.csv`.

## Nachrichten und Kommentare

Die Antworten bereitet der Skill `kommentare-und-dms` vor. Damit Instagram und Messenger eine erste Nachricht allein beantworten: **Meta Business Suite > Postfach > Automatisierungen** (offizielle Anleitung: https://www.facebook.com/business/help/318238182723007).

Offizielle Anleitung zum Veröffentlichen: https://developers.facebook.com/documentation/instagram-platform/content-publishing
