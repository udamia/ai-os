---
name: comentarios-y-dms
description: Les commentaires et messages privés de vos réseaux sociaux (Instagram, Facebook, Google) et de vos publicités, avec une réponse à temps et sans risque. Ce qui se répond automatiquement avec un modèle, ce qui se masque, ce qui se supprime, ce qui devient une réclamation et ce qui va à une personne, avec les textes prêts par sujet. Utilise-la quand quelqu'un dit « il y a des commentaires ? », « réponds aux commentaires », « qu'est-ce que je réponds à ce message privé ? », « fais les réponses types », « quelqu'un a commenté ça sur la pub », « un troll ».
---

# Commentaires et messages privés

Objectif : aucune question d'un client potentiel sans réponse, rien de négatif et sans fondement qui reste visible, et aucun client avec un vrai problème qui se perd dans un commentaire.

**Comment on les lit :** depuis l'application de chaque réseau (Instagram, Facebook, Business Suite, la fiche d'établissement Google). Si vous avez un connecteur qui les rapporte, c'est mieux ; sinon, collez-les dans la conversation sans le nom de la personne qui les a écrits et l'assistant vous donne la réponse prête. C'est vous qui publiez les réponses, ou l'assistant le fait par un connecteur avec votre accord, une par une.

## Étape 1 · Les réponses types (une fois)

« Fais mes réponses types » → `trabajos/respuestas-tipo.md` avec un texte par sujet, dans le registre de la fiche, en deux versions (commentaire public, message privé) :

| Sujet | Action | Ce qu'elle dit |
|---|---|---|
| Prix | Répondre | Jamais le chiffre en public : « Je vous l'envoie en privé », « Appuyez sur le bouton de la publicité » ou « Écrivez-nous sur WhatsApp ». En privé, celui de la fiche |
| Infos (ce qui est inclus, pour qui, comment ça marche) | Répondre | La réponse de la fiche, en 2 lignes |
| Horaires, adresse, comment payer | Répondre | D'après la fiche |
| « Est-ce que ça marche pour [mon cas] ? » | Répondre | Oui ou non honnête + « écrivez-nous et on regarde » |
| « C'est numérique / ça arrive chez moi ? » | Répondre | Comment ça arrive, dit comme une évidence ; jamais un « nous n'envoyons pas » sec |
| Positif ou neutre sans question | Répondre | « Merci beaucoup ! 🙌 ». Mieux que de l'ignorer |
| « J'ai acheté et je ne l'ai pas reçu / je n'arrive pas à me connecter » | Répondre + passer au support | « Regardez vos e-mails, y compris les spams. Sinon, écrivez-nous en privé. » Ne jamais demander l'e-mail en public. À côté, on règle le problème (`casilla-de-soporte`) et ensuite on peut supprimer le commentaire |
| Réclamation, remboursement, colère justifiée | **À une personne** | On ne répond pas automatiquement et on ne supprime pas sans regarder. Va vers `reclamos-y-devoluciones` |
| Accusation d'arnaque, insulte, troll, critique sans question ni fondement | Supprimer ou masquer | Pas de réponse. Masquer plutôt que supprimer en cas de doute (c'est réversible et la personne ne s'en aperçoit pas) |
| Spam, quelqu'un d'autre qui vend | Masquer | |
| Concurrents qui demandent | Rien | |

## Étape 2 · Chaque passage (un ou deux par jour)

1. Rapporte ce qui est nouveau depuis le dernier passage. Sur les publicités payantes, regarde d'abord celles qui dépensent le plus : c'est là qu'arrive le plus de monde.
2. Chaque commentaire avec son sujet du tableau et l'action. Les « infos évidentes » et les « positifs » se répondent pendant le passage sans demander ; les négatifs sans fondement se masquent pendant le passage ; **un client avec un vrai problème, ou tout ce qui est douteux, vous est montré avec la réponse proposée et attend l'accord, un par un.**
3. **Rythme humain :** jamais une rafale de 20 réponses identiques en une minute ; les réseaux le traitent comme du spam. Variez le texte et laissez quelques secondes entre les réponses.
4. Dans le rapport, une ligne par action : « K# répondu · prix » · « K# masqué · troll » · « K# au support ».

## Étape 3 · Les messages privés

- Les plateformes ne permettent de répondre que dans une fenêtre (24 heures chez Meta) : **ceux qui expirent avant le prochain passage vont en haut**.
- En privé, le prix de la fiche, le lien de la page et le numéro WhatsApp, c'est bon. Saluez sans prénom si vous ne le connaissez pas.
- Un message privé avec une réclamation ou un remboursement va vers `reclamos-y-devoluciones` ; un problème d'accès, vers `casilla-de-soporte`.
- Ne jamais demander de données de carte ni de mots de passe en message privé, et ne jamais en donner.

## Étape 4 · L'échantillon de la semaine

Chaque vendredi : 10 réponses de la semaine, avec leur sujet et leur texte, pour que le responsable dise si le jugement était le bon. Ce qu'il corrige va dans `trabajos/respuestas-tipo.md`.

## Règles

- [ ] En public, jamais de liens vers des tiers ni de prix (sauf si la fiche dit oui).
- [ ] Ne jamais demander l'e-mail ou des données personnelles en public.
- [ ] Un seul registre (celui de la fiche).
- [ ] Infos évidentes et positifs : automatique. Tout le reste, un par un avec accord.
- [ ] Masquer plutôt que supprimer en cas de doute. Un client avec un vrai problème ne se supprime jamais avant que ce soit réglé.
- [ ] Ne jamais discuter en public. Jamais de données de clients dans une réponse.
- [ ] Ne jamais supprimer une publication qui tourne en publicité : ses commentaires et son historique se perdent.
- [ ] Tout par l'application ou un connecteur officiel ; pas de programmes qui se font passer pour vous.
