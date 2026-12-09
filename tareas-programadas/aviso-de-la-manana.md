# Tâche · L'alerte du matin

- **Quand :** du lundi au vendredi à 7 h 30 (ou une demi-heure avant de commencer).
- **Où elle marche le mieux :** l'application Claude sur votre ordinateur, en tâche planifiée sur ce dossier (elle a besoin du dossier, donc ce n'est pas une tâche dans le cloud). Si vous voulez qu'elle tourne avec l'ordinateur éteint, voir l'option 3.
- **Ce qu'elle ne fait jamais :** envoyer, supprimer ou payer. Elle laisse le rapport dans `trabajos/` et, si vous l'avez réglée, une courte alerte sur Telegram.

## Option 1 · L'essayer à la main (faites ceci d'abord)

Dans votre assistant, à l'intérieur du dossier :

```
On en est où ?
```

Il utilise la Skill `manana`. Si le résultat vous sert trois jours de suite, programmez-la.

## Option 2 · La faire tourner toute seule sur votre ordinateur (recommandé)

Dans l'application Claude : onglet **Code**, ouvrez ce dossier et, dans le menu **Planifié**, appuyez sur **Nouvelle tâche** > **Configurer manuellement** (ou un nom similaire). Dans les options avancées, choisissez de l'exécuter **seulement sur cet ordinateur** (ainsi, elle voit votre dossier). Collez cette consigne :

```
Du lundi au vendredi à 7 h 30, fais ceci : utilise la Skill manana. Lance python herramientas/aviso_manana.py (sur Mac, python3), ajoute les e-mails sans réponse et l'agenda du jour si j'ai les connecteurs, enregistre le rapport dans trabajos/ et laisse les 3 brouillons les plus urgents dans trabajos/borradores/. N'envoie rien, ne supprime rien et ne modifie pas l'agenda. Si le bot d'alertes est réglé, lance python herramientas/aviso_manana.py --telegram à la fin.
```

L'ordinateur doit être allumé (ou réveillé) à cette heure-là. Appuyez sur **Exécuter maintenant** la première fois et lisez le résultat.

## Option 3 · Avec l'ordinateur éteint (si votre offre le permet)

Les tâches planifiées dans le cloud de Claude Code (`/schedule` dans le terminal ou claude.ai/code/routines) tournent sans votre ordinateur, mais elles travaillent sur une copie de votre dépôt GitHub et ne voient pas `clientes-privado/` (il n'est pas envoyé en ligne). Elles sont utiles pour la partie e-mails et agenda avec les connecteurs, pas pour vos encaissements et vos suivis. Si vous voulez les deux avec l'ordinateur éteint, la solution est de laisser allumé un petit ordinateur ou d'utiliser l'option 2 sur un ordinateur toujours allumé.

## Option 4 · Seulement l'alerte, sans Claude

Si vous voulez seulement les chiffres des encaissements, des suivis et des tâches, vous n'avez pas besoin d'IA : le planificateur de tâches de votre système peut lancer `python herramientas/aviso_manana.py --telegram` chaque matin. Demandez à votre assistant de vous guider pour créer cette tâche sur votre ordinateur (Windows : le Planificateur de tâches ; Mac : une tâche « launchd » ou une automatisation avec Raccourcis). C'est en lecture seule et ça ne coûte rien.

## Avant de la laisser tourner seule

1. Lancez-la une fois à la main et vérifiez le résultat.
2. S'il manque quelque chose, ajoutez-le dans `clientes-privado/` (encaissements, suivi, tâches) : l'alerte ne montre que ce qui y est écrit.
3. La première semaine, lisez chaque résultat.
