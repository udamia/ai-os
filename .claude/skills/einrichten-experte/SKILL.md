---
name: einrichten-experte
description: Öffnet diesen selben Ordner in VS Code mit Claude Code, um mehrere Arbeiten gleichzeitig in Tabs zu führen. Wird nur genutzt, wenn der Befehl /einrichten-experte geschrieben wird (in Codex $einrichten-experte).
disable-model-invocation: true
---

# Expertenmodus

Derselbe Ordner, auf einem Bildschirm mit den Dateien links und mehreren Gesprächen gleichzeitig. Alles, was schon eingerichtet ist, bleibt gleich.

1. Sie installiert **Visual Studio Code**, kostenlos, von https://code.visualstudio.com
2. **File > Open Folder** > `mein-gehirn`. Sie bestätigt, dass sie dem Ordner vertraut.
3. Erweiterungen (das Symbol mit den kleinen Quadraten) > nach **Claude Code** suchen, der von Anthropic > **Install**. Mit ihrem Claude-Konto anmelden.
4. Den Chat öffnen: `Ctrl+Shift+P` (auf dem Mac `Cmd+Shift+P`) > **Claude Code: Open in New Tab**. «Wie stehen wir?» schreiben: Es antwortet derselbe Assistent.
5. **Mehrere Aufgaben gleichzeitig:** ein weiterer Tab mit demselben Befehl. Probieren Sie es aus: in einem ein Angebot, im anderen die Beiträge der Woche. Am besten bewährt sich eine Arbeit pro Tab, in verschiedenen Dateien.
6. **Sehen, was sich geändert hat:** Jede Änderung wird vorher und nachher gezeigt, mit Annehmen oder Ablehnen.
7. **Aufgaben mit Tag und Uhrzeit:** in der Claude-App unter **Code > Scheduled**, für diesen selben Ordner (`geplante-aufgaben/LIESMICH.md`).
8. **Ihm etwas Eigenes beibringen:** Skill `gedaechtnis-und-skills`, um eine ihrer Aufgaben in einen Befehl mit Schrägstrich zu verwandeln.

Offizielle Anleitung: https://code.claude.com/docs/en/vs-code

Ergänzen Sie `- [x] /einrichten-experte` in `kontext/meine-optionen.md`.
