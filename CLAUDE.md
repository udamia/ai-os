@AGENTS.md

## Jen pro Claude Code

- Skilly jsou v `.claude/skills/` a subagenti v `.claude/agents/`. Tytéž Skilly jsou zkopírované v `.agents/skills/` pro Codex: když nějaký změníš, spusť `python herramientas/sincronizar_skills.py`, aby zůstaly stejné.
- Pokud `contexto/ficha-del-negocio.md` obsahuje [hranaté závorky], začni s `/empezar`.
- První týdny pracuj v režimu Manual nebo Plan: zeptej se mě, než upravíš soubory nebo spustíš příkazy.
- Před commitem spusť `herramientas/revisar_repo.py` v Pythonu (na Macu `python3`) a ukaž mi výsledek. Pokud Python chybí, řekni mi to a proveď mě instalací z python.org.
- Cokoli má běžet podle plánu: nejdřív zkouška ručně, potom naplánovaný úkol (`tareas-programadas/LEEME.md`). Nikdy to nenechávej běžet samo, dokud si nepřečtu první běh.
