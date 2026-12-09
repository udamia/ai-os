# Agent 07 · Factures à encaisser

Pour les artisans, les consultants et les petites entreprises · **Type :** Réveil · **Application et offre minimale :** Claude payant, avec Drive et Gmail

## Le profil

| | |
|---|---|
| Ce qu'il regarde | Le tableau des factures émises. |
| Jamais | il n'envoie rien ni ne touche à la banque ou à la facturation électronique. |
| Où il laisse le résultat | Les factures en retard, le total et les rappels. |
| Quand il demande votre accord | Avant d'envoyer, publier, créer ou modifier quoi que ce soit |

## La consigne (changez les [crochets])

```
Chaque jeudi à 9 h, ouvre le tableau [Factures émises] dans Google Drive (colonnes : client, e-mail, numéro, montant, date d'échéance, statut). Cherche les factures marquées « impayée » en retard d'au moins [7] jours. Pour chacune, prépare une relance de paiement en brouillon : une salutation avec son nom, le numéro, le montant et la date d'échéance, une phrase aimable et mon contact pour toute question. 5 lignes maximum, jamais sur un ton sec. N'écris pas de coordonnées bancaires : je les ajoute moi-même. Ne modifie pas le tableau et n'envoie rien. À la fin, donne-moi le total.
```

## Où le programmer

À heure fixe. Dans Claude : une tâche planifiée depuis la conversation ou dans Claude Code (Planifié > Nouvelle tâche, ou un nom similaire). Dans ChatGPT : une nouvelle conversation avec l'horaire écrit dans la consigne. Dans Gemini : les actions programmées ou Task. Voir `tareas-programadas/LEEME.md`.

**D'abord, un essai à la main :** collez la consigne dans une conversation et remplacez l'horaire par « maintenant » (ou « prends le dernier e-mail »). Si le résultat vous sert pendant une semaine, alors seulement programmez-le.

Vous obtiendrez : les factures en retard, le total à encaisser et une relance aimable pour chacune. Un client en a plusieurs ? Ajoutez : « Prépare une seule relance avec la liste de toutes. »
