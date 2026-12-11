---
name: einrichten-sicherung
description: Speichert eine private Kopie dieses Ordners auf GitHub und zeigt, wie man sie auf einen anderen Computer holt. Wird nur genutzt, wenn der Befehl /einrichten-sicherung geschrieben wird (in Codex $einrichten-sicherung).
disable-model-invocation: true
---

# Ihre Sicherungskopie

1. Sie erstellt ihr kostenloses Konto auf **github.com**, installiert **GitHub Desktop** (desktop.github.com) und meldet sich damit an.
2. Führen Sie `python werkzeuge/repo_pruefen.py` aus (auf dem Mac `python3`): Dort muss **ALLES IN ORDNUNG** stehen. Was gemeldet wird, bringen Sie mit ihr in Ordnung.
3. In GitHub Desktop: **File > Add local repository** > dieser Ordner. Heißt es, er sei noch kein Repository, tippt sie auf **create a repository** und bestätigt. War der Ordner schon mit einem anderen Repository verbunden (mit git heruntergeladen), entfernt sie unter **Repository > Repository settings > Remote** das eingetragene.
4. **Publish repository**, mit dem Häkchen bei **Keep this code private**.
5. Sie öffnet github.com und sieht ihren Ordner mit dem Schild **Private**.

Die Schlüssel und `kunden-privat/` bleiben bewusst nur auf ihrem Computer. Für eine Kopie auch der Kunden: einmal pro Woche den Ordner `kunden-privat` auf einen USB-Stick oder in die eigene Cloud kopieren.

Ab dann speichert `/aufraeumen` die Arbeit des Tages. Auf einem anderen Computer: GitHub Desktop > **File > Clone repository**.

Ergänzen Sie `- [x] /einrichten-sicherung` in `kontext/meine-optionen.md`.
