---
name: profesion-recursos-humanos
description: Le quotidien de quelqu'un qui fait du recrutement ou des ressources humaines (cabinet, équipe RH, recruteur indépendant) avec son assistant. Fiche de poste et offre d'emploi, premier classement de CV anonymisés, guides d'entretien par compétences, l'annonce délicate, intégration à 30-60-90 jours, enquêtes internes transformées en thèmes, propositions aux entreprises, honoraires. Elle s'active avec empezar quand le métier est les ressources humaines. Les décisions sur les personnes, c'est un humain qui les prend.
---

# Ressources humaines et recrutement : plus de temps avec les personnes, moins avec la paperasse

L'assistant s'occupe de la partie mécanique : offres d'emploi, premier tri, guides d'entretien, annonces. **Règle non négociable : les données personnelles des candidats et des salariés s'anonymisent, et c'est vous qui prenez les décisions sur les personnes.**

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Pour qui vous travaillez (entreprises clientes, votre propre entreprise), quels profils vous cherchez le plus souvent.
- Comment vous facturez (par recrutement, % du salaire, forfait, à l'heure) et ce que comprend une mission.
- Votre processus (diffusion, tri, entretiens, liste finale, références) et sa durée.
- Quels outils vous utilisez (sites d'emploi, logiciel de recrutement, tableaux).
- Ce que la loi vous impose en recrutement (ce qu'on ne peut pas demander, le consentement pour les données, la durée de conservation des CV).

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Ouvrir un recrutement | Prompt 1 : fiche de poste et offre qui attire le bon profil |
| 80 CV arrivent | Prompt 2 : premier classement sur des CV anonymisés, avec critères pondérés et alerte sur les biais |
| Faire passer un entretien | Prompt 3 : guide par compétences, ce qu'il faut écouter, signaux d'alerte, ce qu'il ne faut pas demander |
| Annoncer quelque chose de délicat | Prompt 4 |
| Quelqu'un arrive | Prompt 5 : intégration à 30-60-90 jours |
| Enquête interne | Prompt 6 : 200 réponses ouvertes transformées en thèmes et en actions |
| Suivi des candidats | `clientes-privado/seguimiento.csv` par recrutement : étape, prochaine étape, date |
| Honoraires | `cobros.csv` par étape de la mission |

## Prompts prêts à l'emploi

**1 · Fiche de poste + offre d'emploi**
> Rédige deux pièces pour le recrutement de [poste] chez [entreprise : secteur, taille, culture en 2 lignes] : 1) la fiche de poste : mission, responsabilités, critères indispensables et souhaitables (vraiment séparés), 2) l'offre pour [site d'emploi / LinkedIn] : elle doit vendre le défi et la culture, pas une liste d'exigences. Ton [formel / chaleureux]. Aucun critère que la loi interdit (âge, sexe, situation de famille…).

Séparer honnêtement l'indispensable du souhaitable double la qualité des candidatures.

**2 · Premier classement des CV**
> Je joins [N] CV anonymisés (sans nom, âge, photo ni données personnelles) et le profil recherché : [critères pondérés]. Donne-moi : 1) un tableau avec candidat (par code), note par critère, note totale et ce qu'il faut vérifier en entretien, 2) un mini rapport sur les 5 premiers. Important : évalue seulement l'expérience et les compétences démontrées. Signale si l'un de mes critères peut introduire un biais.

Anonymiser n'est pas seulement une question légale : ça améliore l'évaluation. Le dernier mot sur les personnes est toujours humain.

**3 · Guide d'entretien par compétences**
> Donne-moi un guide d'entretien pour [poste], qui évalue : [compétences]. Pour chacune : 2 questions sur des comportements passés (situation, tâche, action, résultat), ce qu'il faut écouter dans une bonne réponse et ce qui est un signal d'alerte. Ajoute 3 questions techniques du poste et la liste des questions que je n'ai PAS le droit de poser en [pays].

**4 · L'annonce délicate**
> Rédige une annonce interne sur [situation, par exemple : un changement d'organisation de l'équipe]. Contexte réel : [ce qui se passe et pourquoi]. Ce que les gens craignent probablement : [inquiétudes]. Ton honnête, empathique, sans langue de bois. Structure : ce qui change, pourquoi, ce qui NE change PAS, les prochaines étapes et un canal pour les questions. Pas d'euphémismes : si c'est une mauvaise nouvelle, on la dit avec respect.

La section « ce qui ne change pas » est celle qui fait le plus baisser l'inquiétude.

**5 · Intégration à 30-60-90 jours**
> Donne-moi le plan d'intégration à 30-60-90 jours pour [poste], rattaché à [responsable]. Objectifs du poste sur la première année : [objectifs]. Pour chaque étape : ce qu'il doit apprendre, qui il doit rencontrer, quel petit livrable le prouve, et comment son responsable sait que ça va bien.

**6 · Enquête interne : des réponses ouvertes aux thèmes**
> Voici [N] réponses ouvertes de l'enquête interne (anonymisées) : [coller]. 1) Regroupe-les en thèmes avec leur fréquence, 2) cite 2 commentaires représentatifs par thème (mot pour mot), 3) sépare l'urgent de l'important, 4) propose une action concrète par thème.

**7 · Proposition à une entreprise**
> Avec ces notes du rendez-vous avec [entreprise] [coller], prépare la proposition pour le recrutement de [poste] : compréhension du profil et du contexte, le processus pas à pas avec les délais, ce que je garantis (remplacement sous [N] mois), ce dont j'ai besoin de sa part, honoraires [de la fiche] et conditions de paiement.

## Messages types

- **À un candidat qui avance :** « Bonjour [nom], merci pour votre temps. Nous aimerions passer à l'étape suivante : [ce que c'est]. Est-ce que [options] vous convient ? »
- **À un candidat qui n'avance pas (on répond toujours) :** « Bonjour [nom], merci pour votre participation. Pour ce recrutement, nous avançons avec des profils plus proches de [critère]. Avec votre accord, nous gardons votre CV pour de futurs recrutements. »
- **À l'entreprise, point hebdomadaire :** « Point sur le recrutement de [poste] : [N] candidatures, [N] entretiens, [N] dans la liste finale. Cette semaine : [la suite]. Ce dont j'ai besoin de votre part : [disponibilités pour les entretiens]. »
- **Honoraires :** « L'embauche de [poste] étant confirmée, voici la facture de [montant], payable au [date]. »

## Ce qui ne se fait jamais

- **Jamais de CV ni de données de salariés avec nom, âge, photo ou numéro d'identité** dans l'assistant. On anonymise d'abord, toujours. Le RGPD l'exige et, en plus, ça améliore l'évaluation.
- **L'assistant organise et suggère ; un humain décide pour les personnes.** Embaucher, évaluer et licencier demandent un jugement humain et un appui juridique.
- Aucune question ni aucun critère discriminatoire dans les offres et les entretiens.
- Les annonces sensibles : en brouillon, relues par le responsable (juridique, direction) avant de sortir.
- Chaque candidat reçoit une réponse, y compris ceux qui n'avancent pas.

## Cette semaine

Choisissez un processus complet (un recrutement ou une annonce) et faites toute la partie écrite avec l'assistant. Votre temps va aux conversations, pas aux documents.
