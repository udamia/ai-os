---
name: configurar-copia
description: Enregistre une copie privée de ce dossier sur GitHub et montre comment la récupérer sur un autre ordinateur. S'utilise uniquement quand on tape la commande /configurar-copia (dans Codex, $configurar-copia).
disable-model-invocation: true
---

# Votre copie de sauvegarde

1. Qu'elle crée son compte gratuit sur **github.com**, installe **GitHub Desktop** (desktop.github.com) et se connecte avec ce compte.
2. Lance `python herramientas/revisar_repo.py` (sur Mac, `python3`) : il doit dire **TOUT EST BON **. Ce qu'il signale, règle-le avec elle.
3. Dans GitHub Desktop : **File > Add local repository** > ce dossier. S'il dit que ce n'est pas encore un dépôt, qu'elle touche **create a repository** et confirme. Si le dossier était déjà relié à un autre dépôt (téléchargé avec git), dans **Repository > Repository settings > Remote**, qu'elle retire celui qui figure.
4. **Publish repository**, avec la case **Keep this code private** cochée.
5. Qu'elle aille sur github.com et voie son dossier avec l'étiquette **Private**.

Les clés et `clientes-privado/` restent uniquement sur son ordinateur, c'est voulu. Pour avoir aussi une copie de ses clients : une fois par semaine, copier le dossier `clientes-privado` sur une clé USB ou dans son cloud personnel.

Ensuite, `/ordenar` enregistre le travail du jour. Sur un autre ordinateur : GitHub Desktop > **File > Clone repository**.

Ajoute `- [x] /configurar-copia` dans `contexto/mis-opciones.md`.
