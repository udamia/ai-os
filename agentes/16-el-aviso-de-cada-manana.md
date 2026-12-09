# Agent 16 · L'alerte de chaque matin

Pour tous les professionnels et toutes les activités · **Type :** Réveil · **Application et offre minimale :** Claude Code (l'application Claude, onglet Code) sur votre dossier ; Gmail et Agenda en option

## Le profil

| | |
|---|---|
| Ce qu'il regarde | Vos encaissements et échéances, vos suivis de clients et vos tâches (dans `clientes-privado/`) ; s'il y a des connecteurs, les e-mails sans réponse et l'agenda du jour. |
| Jamais | il n'envoie, ne supprime ni ne modifie l'agenda. |
| Où il laisse le résultat | `trabajos/manana-<fecha>.md`, les brouillons dans `trabajos/borradores/`, et une courte alerte sur Telegram si vous l'avez réglée. |
| Quand il demande votre accord | Avant d'envoyer le moindre brouillon. |

## La consigne (elle est prête : c'est la Skill `manana`)

```
Du lundi au vendredi à 7 h 30, fais ceci : utilise la Skill manana. Lance python herramientas/aviso_manana.py (sur Mac, python3), ajoute les e-mails sans réponse et l'agenda du jour si j'ai les connecteurs, enregistre le rapport dans trabajos/ et laisse les 3 brouillons les plus urgents dans trabajos/borradores/. N'envoie rien, ne supprime rien et ne modifie pas l'agenda. Si le bot d'alertes est réglé, lance python herramientas/aviso_manana.py --telegram à la fin.
```

## Où le programmer

Dans l'application Claude, onglet **Code**, avec votre dossier ouvert : **Planifié > Nouvelle tâche > Configurer manuellement** (ou un nom similaire), et dans les options avancées, **seulement sur cet ordinateur** (il a besoin de votre dossier). Le pas à pas et les autres solutions (sans Claude, dans le cloud) sont dans `tareas-programadas/aviso-de-la-manana.md`.

**D'abord, un essai à la main :** tapez « On en est où ? ». Si le résultat vous sert pendant trois jours, alors seulement programmez-le.

Vous obtiendrez : à 7 h 30, les premières choses à faire aujourd'hui, en 10 lignes, avec les brouillons prêts.
