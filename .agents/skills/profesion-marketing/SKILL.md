---
name: profesion-marketing
description: Le quotidien d'un community manager, d'un indépendant du marketing ou d'une petite agence avec son assistant. Calendrier de contenu par marque, la voix de chaque marque clonée, bilans des publicités et des publications, scripts de reels, propositions aux clients, rapports mensuels que le client comprend, veille des concurrents, validations et encaissements. Elle s'active avec empezar quand le métier est le marketing ou les réseaux sociaux.
---

# Marketing et réseaux sociaux : un mois de contenu en un après-midi, dans la voix de chaque marque

L'assistant est votre équipe créative de garde : calendriers, scripts, publicités et rapports. La différence entre un contenu générique et un contenu qui convertit, c'est de lui donner la voix de la marque et les données de ce qui a marché avant.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Combien de marques vous gérez et dans quels secteurs ; ce que vous faites pour chacune (contenu, publicité, les deux).
- Comment vous facturez (forfait mensuel par pack, par campagne, % du budget publicitaire) et ce que comprend chaque pack (contenus, reels, rapports, gestion des publicités).
- Votre processus de validation avec le client (quand, par quel canal, combien d'allers-retours).
- Les outils que vous utilisez (programmation, design, rapports).
- Un exemple de rapport mensuel et de proposition qui ont marché pour vous.

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Le calendrier du mois par marque | Prompt 1, le 25 du mois |
| La voix de chaque marque | Prompt 2, une fois par marque ; elle reste dans `referencias/voz-<marca>.md` |
| Contenus et scripts | `contenido-organico` (la barre) et `guiones-y-copys` ; `viralidad` pour le modèle du reel |
| Publicités | Prompt 3 : bilan de ce qui a tourné et 5 nouvelles avec l'ADN des gagnantes |
| Rapport mensuel | Prompt 4 : pour que le client comprenne et renouvelle |
| Proposition à un nouveau client | Prompt 5 |
| Concurrents | Prompt 6 : la place que personne n'occupe |
| Validations et encaissements | `seguimiento.csv` (contenu envoyé, validé), `cobros.csv` (forfait mensuel) |

## Prompts prêts à l'emploi

**1 · Le calendrier de contenu du mois**
> Prépare le calendrier de [mois] pour [marque] : secteur [secteur], public [description], objectif du mois [ventes / portée / communauté]. [N] contenus qui mélangent pédagogie (40 %), divertissement ou tendances (30 %), preuve sociale (15 %) et vente directe (15 %). Tableau : date, format (reel, carrousel, story, publication), l'accroche du contenu, l'appel à l'action. Chaque contenu part de quelque chose de réel sur la marque (une question fréquente, un travail, une saison).

Compte nouveau, plus de pédagogie ; public déjà chaud, plus de vente.

**2 · La voix de la marque, clonée**
> Voici la voix de [marque]. De vrais exemples de sa façon d'écrire : [coller 3 textes]. Liste d'abord les règles que tu repères (ton, vouvoiement ou tutoiement, longueur, mots qu'elle emploie, mots qu'elle n'emploie pas, émojis). Ensuite, réécris ces textes en gardant exactement cette voix : [coller]. Garde les règles pour pouvoir les réutiliser.

L'étape « liste d'abord les règles » rend l'imitation deux fois plus juste.

**3 · Bilan des publicités**
> Voici les textes et les indicateurs de mes [N] dernières publicités sur [plateforme] : [texte + portée, CTR, coût par résultat de chacune]. 1) Quels schémas vois-tu chez les gagnantes ? (accroche, longueur, angle, appel à l'action) 2) Qu'ont en commun les perdantes ? 3) Écris 5 nouvelles publicités à partir de l'ADN des gagnantes, avec des angles différents entre eux, sans prix.

Faites-le tous les 15 jours : c'est la réunion d'optimisation que personne n'a le temps de faire.

**4 · Un rapport mensuel que le client comprend**
> Données du mois de [marque] : [indicateurs principaux et comparaison avec le mois précédent]. Prépare le rapport : 1) le résumé en 3 phrases sans jargon, 2) ce qui a marché et pourquoi (avec le contenu), 3) ce qui n'a pas marché et ce que nous ajustons, 4) le plan du mois prochain, 5) ce dont j'ai besoin de la part du client. Le client n'est pas technicien : « portée », oui ; « CPM », expliqué ou retiré.

**5 · Des notes à la proposition**
> Notes du rendez-vous avec un client potentiel : [coller]. Prépare la proposition : 1) diagnostic avec ses propres mots, 2) plan de travail par mois, 3) livrables concrets (nombre de contenus, de reels, de rapports), 4) ce dont j'ai besoin de sa part (accès, validations sous 48 h, matériel), 5) investissement [de la fiche]. Une page, qui vend sans remplissage.

**6 · Veille des concurrents**
> Voici du matériel public des concurrents de [marque] : textes de leurs sites, publicités actives (de la Bibliothèque publicitaire de Meta) et dernières publications [coller]. Analyse : 1) la promesse centrale de chacun, 2) quels angles et quelles objections ils travaillent, 3) quelle place ils laissent libre que [marque, avec ce qui la distingue] peut occuper, 4) 5 idées de campagne pour cette place.

**7 · Des scripts de reels qui retiennent**
> Écris 5 scripts de reels de [durée] secondes pour [marque], public [description]. Chacun : une accroche dans les 2 premières secondes (image + phrase + texte à l'écran), un développement en 3 points filmables, une fin. Des accroches qui créent de la curiosité ou de l'identification, pas du clickbait creux. Sans prix.

## Messages types

- **Envoi des contenus à valider :** « Voici les contenus de la semaine prochaine : [lien]. Si vous me donnez votre accord avant [jour], ils sortent comme prévu. Les modifications toutes ensemble dans un seul message, s'il vous plaît. »
- **Client qui ne valide pas à temps :** « Pour que les contenus sortent le [jour], j'ai besoin de votre accord aujourd'hui. S'il n'arrive pas, je les décale à la semaine suivante et cette semaine nous publions [plan B]. »
- **Forfait mensuel :** « Voici la facture de [mois] pour [montant], payable au [date]. Le rapport du mois est en pièce jointe. »
- **Demande hors pack :** « Ça ne fait pas partie du pack de [N] contenus ; je peux le faire en supplément pour [montant] ou l'ajouter au mois prochain. Que préférez-vous ? »

## Ce qui ne se fait jamais

- **Jamais de contenu sans la voix de la marque ni sans les données de ce qui a marché :** sans ça, l'assistant donne des avis ; avec des données, il optimise.
- **Publier sans passage humain :** l'assistant fait 90 % ; vous ajoutez les 10 % finaux (la patte, le détail local).
- **Les règles des plateformes et de la publicité** de chaque pays : ne pas affirmer les attributs personnels du spectateur, pas de promesses de santé ou d'argent, pas de faux témoignages, pas de chiffres sans source. En France, une collaboration commerciale avec un influenceur doit être clairement signalée. `evaluar-landing` a la liste pour la publicité.
- Accès aux comptes des clients : avec votre propre utilisateur et des autorisations minimales ; jamais de mots de passe dans ce dossier ni dans la conversation.
- Résultats : rapportés tels qu'ils sont ; on n'enjolive pas les indicateurs.

## Cette semaine

Choisissez une marque et faites tout son contenu de la semaine avec l'assistant (calendrier, scripts, textes). Mesurez les heures par rapport à une semaine normale.
