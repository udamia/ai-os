---
name: einrichten-handy
description: Verbindet die Claude-App auf dem Handy mit diesem Ordner, um Arbeiten vom Telefon aus zu verfolgen und zu vergeben. Wird nur genutzt, wenn der Befehl /einrichten-handy geschrieben wird (in Codex $einrichten-handy).
disable-model-invocation: true
---

# Ihr Assistent, in der Handy-App

1. Sie installiert die App **Claude** (iPhone oder Android) und meldet sich mit demselben Konto an wie am Computer.
2. Am Computer, mit diesem Ordner geöffnet, schreibt sie `/remote-control`. Es erscheint ein QR-Code oder ein Link: Den öffnet sie mit dem Handy.
3. In der App, Reiter **Code**, sieht sie dieses selbe Gespräch. Von dort aus fragt sie: «Wie stehen wir?».
4. Sie schickt das Foto einer Rechnung: Eingetragen wird sie vom Subagenten `rechnungsordner`.

Lassen Sie Ihren Computer an: Von dort aus arbeitet Ihr Assistent. Offizielle Anleitung: https://code.claude.com/docs/en/remote-control

Wer lieber chattet wie mit einem Menschen, nimmt `/einrichten-telegram`.

Ergänzen Sie `- [x] /einrichten-handy` in `kontext/meine-optionen.md`.
