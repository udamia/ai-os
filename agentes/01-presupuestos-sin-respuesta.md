# Agent 01 · Devis sans réponse

Pour les artisans, les agences et les consultants · **Type :** Réveil · **Application et offre minimale :** Claude ou ChatGPT payant, avec Gmail

## Le profil

| | |
|---|---|
| Ce qu'il regarde | Vos e-mails envoyés et les réponses. |
| Jamais | il n'envoie ni ne change les prix. |
| Où il laisse le résultat | La liste et les brouillons. |
| Quand il demande votre accord | Avant d'envoyer, publier, créer ou modifier quoi que ce soit |

## La consigne (changez les [crochets])

```
Chaque lundi à 9 h, cherche dans mes e-mails envoyés les messages qui ont le mot [devis] dans l'objet, envoyés il y a 7 à 14 jours. Garde seulement ceux auxquels le client n'a pas répondu. Pour chacun, prépare un brouillon de relance : une salutation avec son nom, un rappel du devis et une question simple pour savoir s'il a besoin d'une précision. 5 lignes maximum, aimable, sans pression. Ne change ni les prix ni les conditions et n'envoie rien. À la fin, la liste des clients et des dates.
```

## Où le programmer

À heure fixe. Dans Claude : une tâche planifiée depuis la conversation ou dans Claude Code (Planifié > Nouvelle tâche, ou un nom similaire). Dans ChatGPT : une nouvelle conversation avec l'horaire écrit dans la consigne. Dans Gemini : les actions programmées ou Task. Voir `tareas-programadas/LEEME.md`.

**D'abord, un essai à la main :** collez la consigne dans une conversation et remplacez l'horaire par « maintenant » (ou « prends le dernier e-mail »). Si le résultat vous sert pendant une semaine, alors seulement programmez-le.

Vous obtiendrez : le lundi, les devis en attente avec un brouillon pour chacun.
