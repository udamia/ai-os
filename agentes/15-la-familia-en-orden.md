# Agent 15 · La famille en ordre

**Type :** Réveil · **Application et offre minimale :** Claude ou Gemini payant, avec Gmail et Agenda

## Le profil

| | |
|---|---|
| Ce qu'il regarde | Seulement les e-mails des expéditeurs que vous choisissez. |
| Jamais | il ne répond ni ne lit d'autres e-mails. |
| Où il laisse le résultat | Un résumé et, après votre oui, les événements dans l'agenda. |
| Quand il demande votre accord | Avant d'envoyer, publier, créer ou modifier quoi que ce soit |

## La consigne (changez les [crochets])

```
Chaque dimanche à 18 h, lis les e-mails de la semaine venus seulement de ces expéditeurs : [l'école], [le syndic de copropriété], [le club]. N'ouvre pas les autres e-mails. Écris-moi un résumé de la semaine qui vient : ce qui se passe, ce que nous devons faire ou signer et les échéances, par date. Si quelque chose n'est que dans une pièce jointe, dis-le-moi. Ensuite, propose les événements pour l'agenda et attends mon oui avant de les créer. Ne réponds à personne.
```

## Où le programmer

À heure fixe. Dans Claude : une tâche planifiée depuis la conversation ou dans Claude Code (Planifié > Nouvelle tâche, ou un nom similaire). Dans ChatGPT : une nouvelle conversation avec l'horaire écrit dans la consigne. Dans Gemini : les actions programmées ou Task. Voir `tareas-programadas/LEEME.md`.

**D'abord, un essai à la main :** collez la consigne dans une conversation et remplacez l'horaire par « maintenant » (ou « prends le dernier e-mail »). Si le résultat vous sert pendant une semaine, alors seulement programmez-le.
