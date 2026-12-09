# Agent 13 · Les échéances de la maison

**Type :** Réveil · **Application et offre minimale :** Claude payant, avec Drive et Agenda

## Le profil

| | |
|---|---|
| Ce qu'il regarde | Le tableau des échéances et votre agenda. |
| Jamais | il ne paie ni ne se connecte à des sites, banque comprise. |
| Où il laisse le résultat | La liste et, après votre oui, les rappels. |
| Quand il demande votre accord | Avant d'envoyer, publier, créer ou modifier quoi que ce soit |

## La consigne (changez les [crochets])

```
Chaque lundi à 9 h, ouvre le tableau [Échéances de la maison] dans Google Drive (colonnes : quoi, date d'échéance, remarques). Fais-moi la liste, par date, des échéances des 30 prochains jours et de ce que je dois faire pour chacune. Pour celles qui n'ont pas de rappel dans mon agenda, propose-en un [7] jours avant et attends mon oui avant de le créer. Ne paie rien et ne te connecte à aucun site.
```

## Où le programmer

À heure fixe. Dans Claude : une tâche planifiée depuis la conversation ou dans Claude Code (Planifié > Nouvelle tâche, ou un nom similaire). Dans ChatGPT : une nouvelle conversation avec l'horaire écrit dans la consigne. Dans Gemini : les actions programmées ou Task. Voir `tareas-programadas/LEEME.md`.

**D'abord, un essai à la main :** collez la consigne dans une conversation et remplacez l'horaire par « maintenant » (ou « prends le dernier e-mail »). Si le résultat vous sert pendant une semaine, alors seulement programmez-le.

Dans le tableau, ni numéros de pièce d'identité, ni codes, ni mots de passe.
