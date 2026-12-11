---
name: einrichten-email
description: Verbindet E-Mail und Kalender der Person, damit der Assistent sagt, was zu beantworten ist und wen sie heute trifft. Wird nur genutzt, wenn der Befehl /einrichten-email geschrieben wird (in Codex $einrichten-email). Eine E-Mail im Gespräch zu erwähnen, startet ihn nicht.
disable-model-invocation: true
---

# Ihre E-Mail und Ihr Kalender

1. Erzählen Sie, was sie davon hat: Jeden Morgen weiß sie, welche E-Mails auf Antwort warten und welche Termine anstehen. Der Assistent liest und bereitet Entwürfe vor; abgeschickt werden sie von ihr.
2. In der Claude-App: **Einstellungen > Konnektoren > Gmail > Verbinden**. Es öffnet sich ein Google-Fenster: Sie wählt ihr Konto und stimmt zu. Ihr Passwort schreibt sie nur dort.
3. Sie schließt diesen Ordner und öffnet ihn neu. Testen Sie: «Welche E-Mails von heute warten auf Antwort?». Zeigen Sie drei, je eine Zeile.
4. Dasselbe mit **Google Kalender**. Testen Sie: «Was habe ich morgen?».
5. Nutzt sie Outlook oder eine andere E-Mail, suchen Sie in derselben Liste der Konnektoren. Mehr dazu: `referenzen/konnektoren.md`.
6. Führen Sie den Skill `morgen` aus: Jetzt sind E-Mails und Termine dabei.

Ergänzen Sie zum Schluss `- [x] /einrichten-email` in `kontext/meine-optionen.md` (legen Sie die Datei an, wenn es sie nicht gibt).
