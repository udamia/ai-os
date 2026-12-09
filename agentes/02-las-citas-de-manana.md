# Agent 02 · Les rendez-vous de demain

Pour les cabinets, les agences immobilières et les artisans qui se déplacent · **Type :** Réveil · **Application et offre minimale :** Claude ou ChatGPT payant, avec Gmail et Agenda

## Le profil

| | |
|---|---|
| Ce qu'il regarde | L'agenda de demain et les e-mails avec ces personnes. |
| Jamais | il n'envoie rien ni ne modifie l'agenda. |
| Où il laisse le résultat | L'agenda et les confirmations. |
| Quand il demande votre accord | Avant d'envoyer, publier, créer ou modifier quoi que ce soit |

## La consigne (changez les [crochets])

```
Du lundi au vendredi à 17 h, regarde mes rendez-vous du jour ouvré suivant (le vendredi, ceux du lundi). Pour chaque rendez-vous avec un client : 1) prépare une confirmation en brouillon, courte et aimable, avec le jour, l'heure et [l'adresse ou le lien de la visio] ; 2) cherche les derniers e-mails avec cette personne et dis-moi en 2 lignes ce que je dois préparer. S'il manque le nom ou l'e-mail, dis-le-moi. N'envoie rien et ne modifie pas l'agenda.
```

## Où le programmer

À heure fixe. Dans Claude : une tâche planifiée depuis la conversation ou dans Claude Code (Planifié > Nouvelle tâche, ou un nom similaire). Dans ChatGPT : une nouvelle conversation avec l'horaire écrit dans la consigne. Dans Gemini : les actions programmées ou Task. Voir `tareas-programadas/LEEME.md`.

**D'abord, un essai à la main :** collez la consigne dans une conversation et remplacez l'horaire par « maintenant » (ou « prends le dernier e-mail »). Si le résultat vous sert pendant une semaine, alors seulement programmez-le.

Vous obtiendrez : à 17 h, l'agenda de demain avec ce que vous devez préparer et les confirmations prêtes.
