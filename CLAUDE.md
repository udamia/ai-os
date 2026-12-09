@AGENTS.md

## Seulement pour Claude Code

- Les Skills sont dans `.claude/skills/` et les sous-agents dans `.claude/agents/`. Les mêmes Skills sont copiées dans `.agents/skills/` pour Codex : si tu en modifies une, lance `python herramientas/sincronizar_skills.py` pour qu'elles restent identiques.
- Si `contexto/ficha-del-negocio.md` contient des [crochets], commence par `/empezar`.
- Pendant les premières semaines, travaille en mode Manuel ou Plan : demande-moi avant de modifier des fichiers ou de lancer des commandes.
- Avant un commit, lance `herramientas/revisar_repo.py` avec Python (sur Mac, `python3`) et montre-moi le résultat. S'il manque Python, dis-le-moi et guide-moi pour l'installer depuis python.org.
- Tout ce qui doit tourner à heure fixe : d'abord un essai à la main, ensuite une tâche programmée (`tareas-programadas/LEEME.md`). Ne le laisse jamais tourner seul avant que j'aie lu le premier passage.
