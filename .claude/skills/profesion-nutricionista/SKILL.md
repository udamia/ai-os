---
name: profesion-nutricionista
description: Le quotidien d'un diététicien-nutritionniste avec son assistant, pour l'administratif et la communication. Plans et listes de courses à partir de VOS consignes, fiches d'information, recettes adaptées, suivi entre les rendez-vous, agenda, honoraires, contenu pour les réseaux avec avertissement. Elle s'active avec empezar quand le métier est nutritionniste ou diététicien. L'assistant ne prescrit jamais seul ni plans ni quantités.
---

# Nutrition : plus de temps avec le patient, moins de temps à faire des tableaux

Ce qui vous prend le plus de temps, c'est de mettre au propre ce que vous avez décidé en consultation : le plan, la liste de courses, les recettes, les fiches. L'assistant le fait avec vos consignes. **Les consignes sont les vôtres ; lui les organise et les explique.**

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Format (au cabinet, en ligne), durée de la consultation et fréquence des suivis.
- Tarifs de la première consultation et des suivis, forfaits mensuels si vous en avez, moyens de paiement.
- Vos formats : comment vous remettez le plan aujourd'hui (PDF, photo, application), quelle structure il a.
- Ce que vous expliquez toujours (portions, hydratation, lire les étiquettes, manger au restaurant).
- Les demandes auxquelles on ne répond pas par message (changer le plan sans rendez-vous, compléments alimentaires, régimes à la mode).

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Le plan mis au propre | Prompt 1 : vos consignes de la consultation → un plan organisé, la liste de courses et 3 menus d'exemple, dans votre format |
| Recettes adaptées | Prompt 2 : la recette que veut le patient, adaptée à ce que vous avez prescrit |
| Fiches d'information | Prompt 3 : une fiche par sujet, en langage simple |
| Suivi entre les rendez-vous | Un message à 7 jours : comment ça va, ce qui a été difficile, sans changer le plan |
| Rendez-vous et honoraires | Rappels et encaissements, `whatsapp/mis-respuestas.md` et `cobros.csv` |
| Réseaux sociaux | `contenido-organico` avec un avertissement sur chaque contenu santé |
| Demandes de changement de plan sur WhatsApp | Le modèle qui oriente vers un rendez-vous |

## Prompts prêts à l'emploi

**1 · Le plan mis au propre**
> Voici mes consignes de la consultation (sans données du patient) : [objectif, calories ou portions par groupe d'aliments, restrictions, préférences, horaires, budget]. Donne-moi : 1) le plan de la semaine dans mon format [coller le modèle], 2) la liste de courses regroupée par rayon du supermarché, 3) trois journées de menus d'exemple avec des préparations simples. Ne change ni les quantités ni les groupes d'aliments : suis exactement ce que j'ai prescrit. Langage clair, sans jargon.

**2 · Recette adaptée**
> Le patient veut manger [plat]. Adapte-le à mes consignes : [restrictions, portions, mode de cuisson]. Ingrédients avec les quantités, étapes courtes, temps, et où il se place dans le plan. N'ajoute pas de compléments et ne change pas le plan.

**3 · Fiches d'information**
> Explique [sujet, par exemple : comment lire une étiquette alimentaire / quoi manger au restaurant / l'hydratation] pour un patient adulte sans formation en nutrition. Une fiche : l'idée principale, 5 conseils pratiques, une erreur fréquente, et « demandez à votre diététicien si… ». Ton encourageant, sans culpabiliser, sans interdits absolus.

**4 · Suivi**
> Rédige le message de suivi à 7 jours pour un patient qui a commencé [type de plan] : demande comment ça va, ce qui a été difficile, ce qui a été facile, et rappelle le prochain rendez-vous. Rien du plan ne change par message. 5 lignes, chaleureux.

**5 · Expliquer pourquoi**
> Explique à un patient pourquoi j'ai prescrit [changement, par exemple : plus de protéines au petit-déjeuner / arrêter les boissons sucrées], avec une comparaison de la vie courante, en 6 lignes, sans lui faire peur et sans promettre de résultats.

## Messages types

- **Rappel :** « Bonjour [nom], nous avons votre rendez-vous de suivi demain, [jour] à [heure]. Si vous pouvez, apportez [votre carnet alimentaire / votre poids / vos questions notées]. Pouvez-vous confirmer ? »
- **Demande de changement de plan par message :** « Bonne question. Les changements de plan se font en consultation, pour que je puisse bien les ajuster avec vos données. J'ai des rendez-vous [options]. En attendant, continuez ce que nous avons convenu. »
- **Question sur un complément ou un régime à la mode :** « Parlons-en au prochain rendez-vous, car il faut l'évaluer pour votre cas. D'ici là, n'ajoutez rien de nouveau. »
- **Suivi :** « Comment se passe votre première semaine ? Dites-moi ce qui a été difficile et ce qui est venu facilement. »

## Ce qui ne se fait jamais

- **Jamais de données identifiantes de patients** dans l'assistant ni dans ce dossier en dehors de `clientes-privado/`. Ce sont des données de santé, protégées par le RGPD.
- **L'assistant ne prescrit jamais seul de plan, de quantités, de compléments ni de restrictions :** il organise et explique ce que vous avez prescrit. Si on lui demande un plan sans vos consignes, il répond que c'est le professionnel qui le prescrit en consultation.
- Un plan ne se change ni sur WhatsApp ni par le bot : ça passe par le rendez-vous.
- Publicité et réseaux sociaux : pas de « perdez X kilos en Y jours », pas de photos avant après sans consentement, pas de résultats promis. Chaque contenu santé porte son avertissement (« ceci ne remplace pas une consultation »).
- Ce que disent la loi et les règles de votre profession sur la publicité et l'exercice passe en premier.

## Cette semaine

Mettez au propre les plans de la semaine avec le prompt 1 (avec vos consignes). Mesurez le temps passé par rapport à la semaine dernière.
