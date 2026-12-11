---
name: einrichten-erinnerungen
description: Trägt die Erinnerungen an Zahlungen, Anrufe und Fristen ein, damit sie im Morgenhinweis oder im Kalender des Handys erscheinen. Wird nur genutzt, wenn der Befehl /einrichten-erinnerungen geschrieben wird (in Codex $einrichten-erinnerungen).
disable-model-invocation: true
---

# Ihre Erinnerungen

1. Fragen Sie eins nach dem anderen: «Welche Zahlungen haben Sie jeden Monat, und an welchem Tag?», «Wen müssen Sie in diesen Tagen anrufen?», «Was läuft dieses Jahr ab? (Versicherung, TÜV, Vertrag, Steuern)». Stehen sie schon im Ordner, zeigen Sie sie, statt zu fragen.
2. Tragen Sie jede ein (auf dem Mac `python3`):
   ```
   python werkzeuge/erinnerungen.py agregar "Miete zahlen" 2026-03-10 --repite mes --antes 2
   python werkzeuge/erinnerungen.py agregar "Marta anrufen" 2026-03-12 --hora 15:00
   ```
   Sie liegen in `kunden-privat/erinnerungen.csv`, das nur ihr gehört und sich mit Excel öffnen lässt.
3. Zeigen Sie die Liste (`python werkzeuge/erinnerungen.py todos`) und führen Sie `python werkzeuge/morgenhinweis.py` aus: Dort sieht sie sie so wie jeden Morgen.
4. Wie sie ankommen:
   - **Jeden Morgen, mit dem Hinweis:** `geplante-aufgaben/morgenhinweis.md` richtet es automatisch ein. Mit `/einrichten-telegram` kommt er aufs Handy.
   - **Zu einer genauen Uhrzeit:** Ist Google Kalender verbunden (`/einrichten-email`), erstellen Sie mit ihrem OK den Termin mit Benachrichtigung. Das Handy meldet sich auch bei ausgeschaltetem Computer.

Ab diesem Tag genügt ein Satz: «Erinnere mich am 10. an die Miete», «ist schon bezahlt».
