---
name: profesion-consultor
description: Le quotidien d'un consultant, d'un conseiller ou d'un mentor indépendant avec son assistant. Diagnostic initial, une proposition qui convainc (son problème avec ses mots), devis au projet ou au forfait, comptes rendus et suivi de chaque client, rapports qui ont du sens, préparation des rendez-vous, suivi des prospects, encaissements par étape et contenu qui montre votre jugement. Elle s'active avec empezar quand le métier est consultant ou conseiller.
---

# Conseil et accompagnement : vendre du jugement, pas des heures

Un consultant vit de trois documents : la proposition qui convainc, le rapport qui a du sens et le compte rendu qui garde les choses en ordre. Et d'une habitude : le suivi. L'assistant fait les trois documents et n'oublie pas le suivi.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Sur quoi vous conseillez, quel type de client (taille, secteur) et le résultat type que vous obtenez.
- Comment vous facturez (au projet, au mois, à l'heure, au résultat) et ce que comprend chaque formule.
- Votre méthode en 3 à 5 étapes (celle que vous répétez avec chaque client) : c'est votre « mécanisme avec un nom ».
- Vos modèles : proposition, rapport, compte rendu.
- Combien de propositions vous envoyez par mois et combien se concluent.

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Premier rendez-vous | Prompt 1 : le guide de questions du diagnostic |
| Proposition | Prompt 2 : le jour même du rendez-vous, avec son problème dans ses mots |
| Compte rendu de chaque réunion | `resumen-de-reunion` → `plantillas/acta-de-reunion.md`, avec qui fait quoi |
| Rapport mensuel ou final | Prompt 3 : le résumé en 3 phrases, ce qui a été fait, ce qui a été obtenu, la suite |
| Suivi des prospects | `clientes-privado/seguimiento.csv` : prospect, proposition envoyée, relance à 3 et 7 jours |
| Préparer un rendez-vous | Prompt 4 : derniers e-mails et compte rendu précédent → quoi apporter, quoi demander |
| Encaissements par étape | `cobros.csv` |
| Contenu | Prompt 5 : une idée par semaine qui montre votre jugement, sans donner toute la méthode |

## Prompts prêts à l'emploi

**1 · Le diagnostic initial**
> Prépare le guide de questions du premier rendez-vous avec un client potentiel du secteur [secteur] qui vient pour [problème apparent] : 12 questions dans l'ordre (situation actuelle en chiffres, ce qu'il a essayé, ce qui lui coûte, ce qui se passerait si rien ne change, qui décide, délai et budget), avec ce qu'il faut écouter dans chaque réponse. Et les 3 signes qu'il n'est pas un client pour moi.

**2 · La proposition qui convainc**
> Avec ces notes du rendez-vous [coller], prépare la proposition : 1) diagnostic de sa situation avec ses propres mots, 2) ce que nous allons obtenir (un résultat concret et mesurable), 3) comment : ma méthode en [N] étapes avec ce qui se passe à chacune, 4) livrables et délais, 5) ce dont j'ai besoin de sa part, 6) investissement [de la fiche ou entre crochets] et conditions de paiement, 7) prochaine étape avec une date. Une ou deux pages, professionnelle, sans remplissage.

Le « diagnostic avec ses propres mots », c'est ce qui convainc : le client sent qu'il a été écouté.

**3 · Un rapport qui a du sens**
> Données de la période [coller : ce qui a été fait, indicateurs, comparaison]. Prépare le rapport pour le client : 1) résumé en 3 phrases sans jargon, 2) ce qui a été fait, 3) les résultats obtenus et pourquoi, 4) ce que nous avons ajusté, 5) le plan de la période suivante, 6) ce dont j'ai besoin de sa part. Une page. Le client n'est pas technicien : chaque indicateur est expliqué ou retiré.

**4 · Préparer le rendez-vous**
> Demain, j'ai un rendez-vous avec [client]. Avec le compte rendu précédent [coller] et ces e-mails [coller], dis-moi en 10 lignes : ce qui est en attente de chaque côté, ce que je dois apporter, ce que je dois lui demander, quel sujet peut être délicat et comment je l'aborde, et les 3 questions pour ouvrir le rendez-vous.

**5 · Du contenu qui montre votre jugement**
> Sur [mon sujet], donne-moi 4 publications pour cette semaine : une erreur que je vois souvent chez [type de client] et comment je l'évite, un mini-cas (anonymisé) avec l'avant et l'après, une question que je pose toujours dans un diagnostic et pourquoi, et un avis argumenté sur [tendance]. 5 à 8 lignes chacune, l'accroche d'abord, sans vendre dans 3 des 4.

**6 · L'avocat du diable**
> Voici ma recommandation pour [client] : [coller]. Fais l'avocat du diable : 5 raisons pour lesquelles elle pourrait échouer, quelle information me manque pour être sûr, et ce que lui dirait un de mes concurrents. Sans complaisance.

## Messages types

- **Après le premier rendez-vous :** « Merci pour votre temps aujourd'hui. Comme convenu, je vous envoie la proposition le [date]. Si quelque chose vous vient d'ici là, écrivez-moi. »
- **Relance de la proposition (jour 3) :** « Bonjour [nom], avez-vous pu regarder la proposition ? S'il y a quelque chose à ajuster ou une question, nous pouvons en parler 15 minutes quand vous voulez. »
- **Relance (jour 7, la dernière) :** « Je vous écris une dernière fois à ce sujet pour ne pas vous importuner : si ce n'est pas le bon moment, je comprends et je reste disponible. Si c'est le bon moment, nous pouvons commencer quand vous voulez. »
- **Paiement d'étape :** « Nous avons terminé [étape]. Voici la facture de [X %] pour [montant], payable au [date]. »

## Ce qui ne se fait jamais

- **Les données des clients et leurs chiffres seulement dans `clientes-privado/`.** Dans le contenu, les cas sont anonymisés, et avec autorisation s'ils sont reconnaissables.
- **Ne jamais promettre dans une proposition un résultat que vous ne maîtrisez pas ;** promettez le travail et estimez le résultat avec des hypothèses.
- Les recommandations qui touchent à l'argent, aux impôts ou aux questions juridiques d'un client se vérifient avec le professionnel concerné.
- Confidentialité : ce que vous dit un client ne nourrit ni le contenu ni la proposition d'un autre client.
- L'assistant prépare ; la recommandation finale et la signature sont les vôtres.

## Cette semaine

Envoyez la proposition le jour même du rendez-vous, avec le prompt 2. La rapidité de réponse fait conclure plus d'affaires que le prix.
