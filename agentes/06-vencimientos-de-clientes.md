# Agent 06 · Échéances des clients

Pour les experts-comptables, les consultants et les agences qui ont des clients réguliers · **Type :** Réveil · **Application et offre minimale :** Claude payant, avec Drive et Gmail

## Le profil

| | |
|---|---|
| Ce qu'il regarde | Le tableau des échéances. |
| Jamais | il ne modifie le tableau ni n'envoie. |
| Où il laisse le résultat | La liste de la semaine et les rappels. |
| Quand il demande votre accord | Avant d'envoyer, publier, créer ou modifier quoi que ce soit |

## La consigne (changez les [crochets])

```
Chaque vendredi à 10 h, ouvre le tableau [Échéances des clients] dans Google Drive (colonnes : client, e-mail, ce qui arrive à échéance, date). Fais-moi la liste, par date, des échéances de la semaine prochaine. Pour chaque client, prépare un rappel en brouillon : une salutation avec son nom, ce qui arrive à échéance et quand, ce dont j'ai besoin et [pour quand], et un remerciement. 5 lignes maximum. Si une date n'est pas claire, dis-le-moi et saute ce rappel. Ne modifie pas le tableau et n'envoie rien.
```

## Où le programmer

À heure fixe. Dans Claude : une tâche planifiée depuis la conversation ou dans Claude Code (Planifié > Nouvelle tâche, ou un nom similaire). Dans ChatGPT : une nouvelle conversation avec l'horaire écrit dans la consigne. Dans Gemini : les actions programmées ou Task. Voir `tareas-programadas/LEEME.md`.

**D'abord, un essai à la main :** collez la consigne dans une conversation et remplacez l'horaire par « maintenant » (ou « prends le dernier e-mail »). Si le résultat vous sert pendant une semaine, alors seulement programmez-le.

Vous obtiendrez : le vendredi, la semaine prochaine d'un coup d'œil et les rappels prêts. Il ne remplace pas votre calendrier fiscal et social : il l'accompagne.
