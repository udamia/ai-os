---
name: configurar-experto
description: Ouvre ce même dossier dans VS Code avec Claude Code, pour mener plusieurs travaux à la fois dans des onglets. S'utilise uniquement quand on tape la commande /configurar-experto (dans Codex, $configurar-experto).
disable-model-invocation: true
---

# Mode expert

Le même dossier, sur un écran avec les fichiers à gauche et plusieurs conversations à la fois. Tout ce qu'elle a déjà préparé reste pareil.

1. Qu'elle installe **Visual Studio Code**, gratuit, depuis https://code.visualstudio.com
2. **File > Open Folder** > `mi-cerebro`. Qu'elle confirme qu'elle fait confiance au dossier.
3. Extensions (l'icône avec les petits carrés) > chercher **Claude Code**, celle d'Anthropic > **Install**. Se connecter avec son compte Claude.
4. Ouvrir la conversation : `Ctrl+Shift+P` (sur Mac, `Cmd+Shift+P`) > **Claude Code: Open in New Tab**. Taper « On en est où ? » : c'est son même assistant qui répond.
5. **Plusieurs tâches à la fois :** un autre onglet avec la même commande. Essaie : dans l'un, un devis ; dans l'autre, les publications de la semaine. L'habitude qui marche le mieux, c'est un travail par onglet, dans des fichiers différents.
6. **Voir ce qui a changé :** chaque modification s'affiche avant et après, avec accepter ou refuser.
7. **Tâches avec jour et heure :** depuis l'application Claude, dans **Code > Scheduled**, sur ce même dossier (`tareas-programadas/LEEME.md`).
8. **Lui apprendre quelque chose à elle :** Skill `memoria-y-skills`, pour transformer une de ses tâches en commande avec barre oblique.

Guide officiel : https://code.claude.com/docs/en/vs-code

Ajoute `- [x] /configurar-experto` dans `contexto/mis-opciones.md`.
