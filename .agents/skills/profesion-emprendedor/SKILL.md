---
name: profesion-emprendedor
description: Le quotidien de quelqu'un qui a sa propre activité et fait tout (ventes, administratif, service client, contenu) avec son assistant. Une proposition commerciale qui convainc, un business plan sans remplissage, étude de marché et des concurrents, présentations qui vendent, tableau de trésorerie et de marges, contenu de marque par séries, service client sur WhatsApp, encaissements. Elle s'active avec empezar quand le métier est entrepreneur ou petite entreprise. Toute l'équipe que vous ne pouvez pas encore payer, dans un seul outil.
---

# Entrepreneur : toute l'équipe que vous ne pouvez pas encore payer

Quand vous avez votre propre activité, vous êtes les ventes, le marketing, l'administratif et le service client, le même jour. L'assistant ne remplace pas une équipe, mais il vous retire la partie qui vous mange les heures : propositions, recherches, tableaux, contenu et réponses.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Ce que vous vendez, à qui, depuis quand et comment les clients arrivent aujourd'hui.
- Vos chiffres de base : prix, coût, ventes mensuelles approximatives, marge (si vous ne la connaissez pas, on la construit la première semaine).
- Les 3 tâches que vous détestez le plus faire.
- Les outils que vous utilisez déjà (WhatsApp Business, une boutique en ligne, Excel, les réseaux sociaux).
- Votre objectif pour les 3 prochains mois, en chiffre.
- Votre statut (micro-entreprise, EI, société), pour que l'assistant n'oublie pas ce que ça implique (TVA ou franchise, cotisations URSSAF).

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| « Envoyez-moi quelque chose par écrit » | Prompt 1 : la proposition le jour même |
| Ramener l'idée sur terre | Prompt 2 : business plan avec avocat du diable |
| Avant de lancer ou de fixer un prix | Prompt 3 : marché et concurrents (`brief-angulo-oferta`) |
| Présenter | Prompt 4 |
| Les chiffres | Prompt 5 : trésorerie, coûts et marges dans un tableau ; `profit-y-caja` |
| Contenu | Prompt 6 : un mois par session (`contenido-organico`) |
| WhatsApp | `whatsapp/mis-respuestas.md`, niveau 1 dès aujourd'hui |
| Encaissements et suivi | `cobros.csv`, `seguimiento.csv`, le point du matin |
| Lancer quelque chose de nouveau | `lanzar-producto` (la liste de 14 pièces) |

## Prompts prêts à l'emploi

**1 · La proposition commerciale qui convainc**
> Prépare une proposition commerciale pour [client] qui a besoin de [besoin]. Mon activité : [ce que vous faites, ce qui vous distingue, prix de la fiche]. Structure : 1) son problème avec ses propres mots, 2) la solution par étapes, 3) ce qui est inclus et ce qui ne l'est pas, 4) investissement et moyens de paiement, 5) une prochaine étape concrète avec une date. Une page, ton professionnel chaleureux.

Envoyez-la le jour même du rendez-vous : la rapidité de réponse fait conclure plus d'affaires que le prix.

**2 · Un business plan sans remplissage**
> Aide-moi à construire le plan de [idée ou activité]. Contexte : [marché, client cible, moyens actuels]. Prépare : 1) la proposition de valeur en une phrase, 2) le client idéal et comment l'atteindre, 3) le modèle de revenus avec des hypothèses prudentes [je remplis les chiffres], 4) les 5 risques principaux et comment les réduire, 5) le plan des 90 premiers jours. À la fin, fais l'avocat du diable : pourquoi ça pourrait échouer ?

Mieux vaut l'entendre de l'assistant aujourd'hui que du marché dans six mois.

**3 · Étude de marché et des concurrents**
> Je vais lancer [produit ou prestation] pour [public]. Voici ce que j'ai rassemblé sur mes concurrents : prix, textes de leurs sites et avis clients [coller]. Analyse : 1) comment chacun se positionne et à quel prix, 2) de quoi les gens se plaignent dans les avis (c'est là que sont les occasions), 3) où il y a une place pour me démarquer, 4) quel prix et quel angle je devrais tester en premier.

Les avis négatifs de vos concurrents sont votre meilleure étude de marché.

**4 · Des présentations qui vendent**
> Prépare la structure d'une présentation [pour des investisseurs / de proposition à un gros client] de [N] diapositives. Mon activité : [résumé]. Pour chaque diapositive : titre, idée principale en une phrase et quoi montrer (un chiffre, une image ou un exemple). Elle doit raconter une histoire : problème → solution → preuves → proposition. Ensuite, le texte à dire pour chacune.

**5 · Tableaux et chiffres de l'activité**
> J'ai besoin d'un tableau simple pour suivre [la trésorerie / les coûts et marges / les ventes] de mon activité : [courte description]. Explique-moi : 1) les colonnes exactes et les formules prêtes à coller dans Excel ou Sheets, 2) comment le mettre à jour en 10 minutes par semaine, 3) les 3 alertes à regarder chaque mois.

Commencez par les marges : c'est le tableau qui vous fait gagner le plus d'argent (ou qui vous évite d'en perdre).

**6 · Le contenu de votre marque, par séries**
> Mon activité : [ce que vous vendez, à qui, votre histoire en 3 lignes]. Donne-moi : 1) les 5 piliers de contenu de ma marque, 2) 12 idées de publications (3 par semaine) qui mélangent valeur, histoire et vente, 3) les textes complets des 4 premières, en imitant mon ton : [coller un exemple de votre façon d'écrire].

Un mois de contenu par session. Lancez-le le 25 de chaque mois.

## Messages types

Ceux de `whatsapp/mis-respuestas.md` pour votre secteur. Et trois que tout entrepreneur envoie :

- **Relance de proposition :** « Bonjour [nom], avez-vous pu regarder la proposition ? S'il y a quelque chose à ajuster, nous pouvons en parler 10 minutes. »
- **Paiement :** « Petit rappel pour le paiement de [prestation] d'un montant de [montant]. Moyens : [fiche]. Merci ! »
- **Demander un avis :** `plantillas/resenas.md`.

## Ce qui ne se fait jamais

- **Lui demander « des idées pour mon activité » sans contexte :** sans vos données ni vos chiffres, il donne des conseils génériques. Avec la fiche complète, il donne un avis sur votre activité.
- **Croire ses chiffres sans les vérifier :** les projections se valident avec la réalité et avec votre expert-comptable.
- Les décisions fiscales, juridiques et financières : avec le professionnel concerné. L'assistant prépare la matière.
- **Vouloir tout automatiser le premier jour :** maîtrisez une chose par semaine (`mejorar-una-tarea`). En deux mois, vous avez tout le système.
- Jamais de prix ni de promesses qui ne sont pas dans la fiche. Jamais de fausse urgence dans ce que vous vendez.

## Cette semaine

Choisissez les 3 tâches que vous détestez le plus (la proposition, la publication, le tableau) et confiez-les à l'assistant avec ces prompts. Votre temps va à vendre et à servir vos clients.
