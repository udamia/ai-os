---
name: profesion-docente
description: Le quotidien d'un enseignant, d'un professeur particulier, d'un formateur ou d'une école privée avec son assistant. Préparer des séances complètes, un exercice en trois niveaux, expliquer de trois façons la notion qui ne passe jamais, corriger avec une grille (c'est vous qui notez), communiquer avec les familles, supports pédagogiques, concevoir une formation entière, agenda et encaissements des cours particuliers. Elle s'active avec empezar quand le métier est enseignant ou formateur.
---

# Enseignement et formation : préparez en quelques minutes ce qui vous mangeait le dimanche

L'assistant est un aide pédagogique infatigable : il prépare, adapte les exercices par niveau, trouve des comparaisons, fabrique des supports et corrige avec votre grille. **Vous apportez le jugement pédagogique et la connaissance de votre groupe ; lui apporte les heures.**

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Ce que vous enseignez, à qui (âge ou niveau), où (école, collège, lycée, cours particuliers, entreprise, en ligne).
- Si vous faites payer des cours : prix à la séance ou au mois, forfaits, politique pour les cours manqués.
- Votre programme ou les notions de la période (déposés dans `referencias/`).
- Les vraies caractéristiques de votre groupe (taille, niveau, ce qui leur coûte) : c'est ce qui fait la différence.
- Vos modèles : fiche de préparation, grille d'évaluation, bilan aux familles.

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| La séance de la semaine | Prompt 1 : complète, avec activités, durées et un plus pour ceux qui finissent avant |
| Classes hétérogènes | Prompt 2 : un exercice en 3 versions qui ont l'air d'être le même |
| La notion qui ne passe jamais | Prompt 3 : trois explications différentes à partir du point exact de confusion |
| La pile de copies | Prompt 4 : analyse par grille et retour personnalisé ; c'est vous qui décidez de la note |
| Familles | Prompt 5 : bilans et mots écrits avec tact, 5 modèles pour les situations fréquentes |
| Supports | Prompt 6 : fiches de révision, questionnaires, mots mêlés, avec le corrigé sur une feuille à part |
| Une formation | Prompt 7 : programme, déroulé de chaque séance, livret, évaluation |
| Cours particuliers | Agenda, rappels et paiements mensuels dans `whatsapp/mis-respuestas.md` et `cobros.csv` |

## Prompts prêts à l'emploi

**1 · La séance complète**
> Prépare [une séance ou une séquence de N séances] de [matière] sur [notion] pour [niveau/âge], de [durée] minutes. Structure : 1) une ouverture qui fait le lien avec leur vie de tous les jours (5 min), 2) un développement avec 2 activités participatives, 3) une conclusion qui vérifie la compréhension, 4) une activité en plus pour ceux qui finissent avant. Mon groupe : [taille, niveau réel, ce qui leur coûte].

Le détail « ce qui coûte à ce groupe » transforme une préparation générique en une préparation pour votre classe.

**2 · Un exercice, trois niveaux**
> Voici mon exercice : [coller]. Fais 3 versions pour le même objectif : 1) avec plus d'étayage (indices, étapes intermédiaires, un exemple résolu), 2) la version standard améliorée, 3) une version défi. Les trois doivent avoir l'air d'être la même activité au premier coup d'œil, pour qu'aucun élève ne soit étiqueté.

**3 · La notion qui ne passe jamais, de 3 façons**
> Explique [notion] à des élèves de [âge] ans de 3 façons : 1) avec une comparaison tirée de leur vie de tous les jours, 2) avec un exemple visuel ou historique qui se raconte comme une histoire, 3) comme un petit jeu à faire en classe sans matériel. Ce qu'ils ont le plus de mal à comprendre, c'est : [le point exact de confusion].

**4 · Corriger avec une grille et un retour humain**
> Voici ma grille : [coller]. Je te donne des copies d'élèves (sans noms). Pour chacune : 1) évaluation par critère, 2) deux points forts concrets, 3) une piste d'amélioration réalisable, sur un ton encourageant et personnel. C'est moi qui décide de la note finale : toi, tu me donnes l'analyse.

**5 · Communiquer avec les familles**
> Rédige [un bilan / un mot à la famille] sur un élève qui [situation, par exemple : participe davantage mais a du mal à rendre ses devoirs]. Ton chaleureux, concret et constructif : le positif d'abord, le point à travailler avec des exemples, et comment ils peuvent aider à la maison avec 2 gestes simples. Sans jargon pédagogique.

**6 · L'usine à supports**
> Crée une fiche de révision sur [notion] pour [niveau] : 1) un résumé en langage simple (une page), 2) 10 questions qui vont de la compréhension à l'analyse, 3) des mots croisés ou des mots mêlés avec les 10 notions clés, 4) le corrigé sur une feuille à part.

**7 · La formation complète (formateurs)**
> Conçois une formation sur [sujet] pour [public], d'une durée de [durée totale, par exemple : 3 séances de 2 heures]. Prépare : 1) un programme par modules avec les objectifs, 2) le déroulé de chaque séance avec activités et durées, 3) la structure du livret du participant, 4) le plan des diapositives, 5) une évaluation finale et un questionnaire de satisfaction.

## Messages types (cours particuliers et écoles privées)

- **Demande :** « Bonjour ! Je donne des cours de [matière] pour [niveau], [format]. Un cours de [durée] coûte [prix] ; le forfait de [N] coûte [prix]. Pour qui serait-ce et sur quoi faut-il travailler ? »
- **Rappel :** « Petit rappel du cours de demain, [jour] à [heure]. Si vous ne pouvez pas, prévenez-moi [24 h] avant pour le déplacer sans frais. »
- **Paiement mensuel :** « Bonjour, voici le récapitulatif de [mois] : [N] cours pour [montant]. Moyens de paiement : [fiche]. Merci ! »
- **Petit bilan à la famille :** « [Prénom] avance très bien sur [notion]. Cette semaine, nous avons travaillé [quoi]. À la maison, ça aide de [un geste]. Pour toute question, écrivez-moi. »

## Ce qui ne se fait jamais

- **Jamais de copies ni de données d'élèves avec leur nom** dans l'assistant : toujours sans données personnelles. Les mineurs ont une protection renforcée (RGPD).
- **La note est la vôtre :** l'assistant analyse ; vous notez. Le jugement pédagogique ne se délègue pas.
- Ce qui est généré se relit avant de l'emmener en classe : la justesse des notions et l'adéquation à votre programme et à votre groupe sont votre responsabilité.
- Communication avec les familles : en brouillon, relue, et par le canal que prévoit l'établissement.
- Publicité des cours : pas de promesses (« réussite assurée »), pas de témoignages d'élèves mineurs.

## Cette semaine

Préparez toutes les séances de la semaine avec l'assistant en une seule session d'une heure. Le temps gagné est à vous, pas à la photocopieuse.
