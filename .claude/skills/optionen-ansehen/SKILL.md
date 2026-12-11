---
name: optionen-ansehen
description: Zeigt alles, was man diesem Zweitgehirn hinzufügen kann, in einfachen Karten mit ihrem Befehl, und markiert mit ✅, was die Person schon nutzt. Nutzen Sie ihn, wenn jemand «/optionen-ansehen», «Optionen ansehen», «das Menü» oder «was kann ich damit noch machen» schreibt. Auch wenn jemand eine Einrichtung ohne Schrägstrich verlangt («richte WhatsApp ein», «einrichten-instagram»), um den genauen Befehl zu nennen.
---

# Optionen ansehen

1. Führen Sie `python werkzeuge/optionen.py` aus (auf dem Mac `python3`).
2. Zeigen Sie die Karten vollständig und in dieser Reihenfolge, mit ihren Emojis und mit dem ✅, wo es steht. Die Befehle mit dem Schrägstrich davor.
3. Schließen Sie mit einer einzigen Zeile: «Sie finden sie auch in der Datei `optionen.html` in Ihrem Ordner: Sie öffnet sich per Doppelklick.»

Die Karten bleiben sichtbar, und die Person entscheidet, wann sie eine nutzt. Fragen Sie nicht, welche sie möchte, und schlagen Sie nicht vor anzufangen. Hat keine ein ✅, zeigen Sie sie einfach, ohne es zu erwähnen.

Wenn Python nicht da ist, lesen Sie die Liste `FICHAS` in `werkzeuge/optionen.py` und zeigen Sie sie trotzdem.

Wenn eine Einrichtung endet, ohne eine Spur zu hinterlassen, die das Programm sehen kann (E-Mail, Agenten, Assistenten, Handy, Sicherung, Produkt, Meta, Experte), ergänzt der Skill, der sie erledigt hat, eine Zeile in `kontext/meine-optionen.md`: `- [x] /einrichten-email`.

In Codex schreibt man die Befehle mit `$`: `$einrichten-whatsapp`.

Wenn jemand eine Einrichtung ohne Schrägstrich verlangt, starten Sie sie nicht von sich aus: Sagen Sie in einem Satz, was zu schreiben ist, zum Beispiel: «Schreiben Sie `/einrichten-whatsapp`, dann machen wir es zusammen, Schritt für Schritt». Diese Befehle gibt es alle, auch wenn Sie sie nicht unter Ihren Skills sehen.
