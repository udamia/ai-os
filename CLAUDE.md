@AGENTS.md

## Nur für Claude Code

- Die Skills liegen in `.claude/skills/` und die Subagenten in `.claude/agents/`. Dieselben Skills sind für Codex in `.agents/skills/` kopiert: Wenn Sie einen ändern, führen Sie `python werkzeuge/skills_abgleichen.py` aus, damit sie gleich bleiben.
- Wenn `kontext/geschaeftsdatenblatt.md` noch [Klammern] hat, beginnen Sie mit `/anfangen`.
- In den ersten Wochen im Modus Manuell oder Plan arbeiten: Fragen Sie mich, bevor Sie Dateien bearbeiten oder Befehle ausführen.
- Vor einem Commit `werkzeuge/repo_pruefen.py` mit Python ausführen (auf dem Mac `python3`) und mir das Ergebnis zeigen. Wenn Python fehlt, sagen Sie es mir und führen Sie mich durch die Installation von python.org.
- Alles, was nach Zeitplan laufen soll: zuerst ein Test von Hand, dann eine geplante Aufgabe (`geplante-aufgaben/LIESMICH.md`). Nie allein laufen lassen, bevor ich den ersten Durchlauf gelesen habe.
