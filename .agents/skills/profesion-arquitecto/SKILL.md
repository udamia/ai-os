---
name: profesion-arquitecto
description: Le quotidien d'un architecte, d'un studio ou d'une entreprise du bâtiment avec son assistant. Notices descriptives, métrés et devis par lot, règles d'urbanisme avec l'article cité, l'e-mail délicat de chantier (travaux supplémentaires, retards), du premier rendez-vous à la proposition d'honoraires, suivi de chantier, chaque projet transformé en contenu. Elle s'active avec empezar quand le métier est architecte ou bâtiment. La responsabilité technique est la vôtre.
---

# Architecture et bâtiment : moins de temps en notices et en e-mails de chantier, plus de temps à concevoir

L'assistant brille dans la partie que personne ne vous a appris à aimer : les notices, les devis, les règles d'urbanisme et la communication délicate de chantier. Vous lui donnez les données techniques et il vous rend le document prêt à peaufiner.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Ce que vous faites (conception, maîtrise d'œuvre, construction, rénovation, architecture intérieure) et à quelle échelle.
- Comment vous facturez (pourcentage des travaux, au m², par phase, à l'heure) et ce que comprend chaque phase.
- Les règles d'urbanisme de votre commune (le PLU, déposé dans `referencias/` pour que l'assistant cite les articles).
- Vos modèles : votre meilleure notice descriptive, votre structure de métré, votre proposition d'honoraires (anonymisés, dans `referencias/`).
- Les situations de chantier les plus difficiles à communiquer pour vous (travaux supplémentaires, retards, changements du client).

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Notice descriptive | Prompt 1, avec votre modèle comme référence |
| Métré et devis | Prompt 2 : la structure complète par lot avec les unités ; vous remplissez les quantités et les prix |
| Urbanisme | Prompt 3 : avec le numéro d'article et la page, pour vérifier en quelques secondes |
| L'e-mail délicat | Prompt 4 : professionnel, empathique et ferme, avec une version courte pour WhatsApp |
| Nouveau client | Prompt 5 : des notes du rendez-vous à la proposition avec « ce qui n'est pas inclus » |
| Suivi de chantier | Le compte rendu hebdomadaire au client : avancement, prochaines étapes, décisions qu'il doit prendre, en brouillon |
| Encaissements par phase | `cobros.csv` avec chaque situation de travaux ou chaque phase |
| Contenu | Prompt 6 : chaque projet terminé, un mois de publications (`contenido-organico`) |

## Prompts prêts à l'emploi

**1 · Notice descriptive professionnelle**
> Rédige la notice descriptive de [projet, par exemple : une maison individuelle de 180 m² sur deux niveaux]. Données techniques : [implantation, programme, système constructif, finitions, équipements, parti architectural]. Ton technique et professionnel mais clair, adapté à [la mairie / le client / un concours]. Structure : insertion dans le site, parti pris, matériaux, équipements. N'invente pas de données techniques : laisse [entre crochets] tout ce qui manque. Utilise cette notice à moi comme modèle de style : [coller]

**2 · Métré et devis par lot**
> Donne-moi la structure de métré et de devis par lot pour [type de travaux, par exemple : une extension de 60 m² avec salle de bains et cuisine]. Inclus tous les lots et postes habituels avec leur unité (m², m³, ml, unité, forfait). Laisse les quantités [entre crochets]. Un tableau par lot, avec sous-totaux et une ligne d'imprévus. À la fin : quels postes oublie-t-on souvent dans ce type de travaux ?

Cette dernière liste suffit à rentabiliser la journée.

**3 · Urbanisme avec l'article cité**
> Je joins le PLU de [commune]. Pour une parcelle de [dimensions] en zone [zonage], dis-moi : emprise au sol, hauteur maximale, reculs obligatoires, destinations autorisées et obligations de stationnement. Chaque réponse avec le numéro d'article et la page où il se trouve.

Citer l'article n'est pas négociable : ça vous permet de vérifier en quelques secondes et ça vous couvre face à la mairie.

**4 · L'e-mail délicat de chantier**
> Rédige un e-mail à [client / entreprise] sur [situation, par exemple : des travaux supplémentaires imprévus de renforcement de structure]. Contexte : [ce qui s'est passé, montants, délais]. Objectif : [ce que j'ai besoin d'obtenir]. Ton professionnel et empathique mais ferme : sans s'excuser à l'excès et sans laisser de doute sur les prochaines étapes. Donne-moi aussi une version courte pour WhatsApp.

**5 · Du rendez-vous à la proposition**
> Voici mes notes du rendez-vous avec un client potentiel : [coller]. Monte une proposition de mission : 1) ce dont le client a besoin, avec ses mots, 2) le périmètre par phases, 3) ce qui est inclus et ce qui ne l'est pas, 4) honoraires et conditions de paiement [de la fiche ou entre crochets]. Ton professionnel chaleureux, une page.

Le point « ce qui n'est pas inclus » vous évite 80 % des discussions futures.

**6 · Votre projet transformé en contenu**
> J'ai terminé ce projet : [courte description, difficultés, solutions, matériaux]. Donne-moi 3 publications Instagram : 1) l'histoire du projet (problème → solution), 2) un détail technique expliqué simplement, 3) l'avant après centré sur le client. Chacune avec une accroche, 5 à 8 lignes de texte et des hashtags du secteur. Sans prix.

**7 · Compte rendu de chantier hebdomadaire**
> Avec ces notes de la semaine [coller], prépare le compte rendu pour le client : avancement par lot (en %), ce qui a été fait, ce qui vient, les décisions que j'attends de lui avec une date limite, et les photos suggérées. Ton clair, sans jargon inutile, une page.

## Messages types

- **Nouvelle demande :** « Merci pour votre message. Pour vous orienter, j'ai besoin de savoir : [ce que vous voulez faire, où, la surface approximative, si vous avez des plans, le délai et le budget estimé]. Avec ça, nous pouvons organiser une visite ou un rendez-vous. »
- **Visite :** « Je confirme la visite du [jour] à [heure] au [adresse]. Si vous avez des plans ou des photos, envoyez-les-moi avant. »
- **Travaux supplémentaires (WhatsApp) :** « [nom], [situation] est apparue, ce n'était pas dans le devis. Ça représente [montant et jours]. Je vous envoie le détail par e-mail ; j'ai besoin de votre accord avant le [date] pour que le chantier ne s'arrête pas. »
- **Situation de travaux :** « Voici la situation de la phase [n] pour [montant], avec le détail de l'avancement. Elle est payable au [date]. »

## Ce qui ne se fait jamais

- **Ne le laissez pas inventer de données techniques :** donnez-lui les dimensions, les matériaux et le système constructif, ou demandez-lui de laisser des crochets.
- **N'utilisez jamais la réglementation dont il « se souvient » :** toujours le document en vigueur de votre commune déposé en fichier, et la référence vérifiée.
- Les calculs de structure et de fluides relèvent des professionnels concernés : l'assistant ne remplace pas une note de calcul et ne signe pas de plan.
- Les e-mails délicats se relisent deux fois avant d'être envoyés : l'assistant rédige, c'est vous qui donnez le ton final avec votre client.
- Pas de photos des projets de clients sur les réseaux sociaux sans leur autorisation.

## Cette semaine

Chaque document écrit du studio (notice, e-mail de chantier, proposition) commence avec l'assistant. Vous dessinez et vous décidez ; lui écrit le premier jet.
