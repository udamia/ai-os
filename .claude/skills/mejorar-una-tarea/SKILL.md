---
name: mejorar-una-tarea
description: Choisit la tâche de la semaine qui vaut la peine d'être retirée de vos épaules et la transforme en quelque chose que fait l'assistant (un modèle, une Skill, un rappel automatique), une à la fois, avec une semaine d'essai accompagné avant de la laisser tourner seule. Utilise-la quand quelqu'un dit « qu'est-ce que j'automatise maintenant ? », « je fais ça à la main toutes les semaines », « améliore cette tâche », « qu'est-ce que j'apprends à l'assistant cette semaine », le vendredi, ou quand aprender a signalé une leçon pour la troisième fois.
---

# Améliorer une tâche : la tâche de la semaine

Une par semaine, terminée. Pas un plan de dix choses : une tâche que, d'ici vendredi, vous ne faites plus vous-même. Au bout d'un mois comme ça, l'assistant devient vraiment utile, et vous commencez à voir tout seul lesquelles viennent ensuite.

## Quand

- Le vendredi après-midi, 20 minutes : on choisit la tâche de la semaine suivante.
- Quand une tâche vous « agace » en pleine semaine.
- Quand `aprender` a signalé la même leçon pour la troisième fois : ce n'est plus une leçon, c'est quelque chose à construire.

## Ce qu'elle lit avant de demander

`contexto/prioridades.md`, `contexto/sobre-mi.md` (ce qui coûte le plus), `decisiones/registro.md` (ce qui a déjà été construit ou écarté), `memoria/lecciones.md`, les Skills existantes et `trabajos/` des 14 derniers jours (c'est là qu'on voit ce qui a été demandé à la main plusieurs fois).

## 1 · Trouver la candidate : trois tiroirs

Au lieu de parler de « quoi automatiser », on passe la semaine en revue avec trois questions, dans cet ordre :

1. **Le tiroir des répétitions :** « Qu'avez-vous écrit ou expliqué à plus d'une personne cette semaine, presque avec les mêmes mots ? » (messages, devis, indications, le même « voici les informations »).
2. **Le tiroir des reports :** « Qu'est-ce qui ne s'est pas fait, ou s'est fait en retard, parce que vous n'avez pas eu le temps ? » (encaisser, répondre, demander un avis, mettre à jour le tableau).
3. **Le tiroir des frayeurs :** « Qu'est-ce qui vous a échappé ou s'est mal passé cette semaine ? » (un rendez-vous non confirmé, une échéance, un ancien prix).

Ce qui apparaît dans deux tiroirs est la candidate. Si ça apparaît dans les trois, il n'y a plus à discuter.

Résultat : jusqu'à 3 candidates, une ligne chacune, avec le tiroir où elles sont tombées. « Laquelle cette semaine ? »

## 2 · La fiche de consignes

Avant de construire quoi que ce soit, le responsable explique la tâche à l'assistant **comme il l'expliquerait à quelqu'un qui commence demain**, dans une fiche courte que l'assistant remplit avec ses réponses :

- **Commence quand :** ce qui la déclenche (un message arrive, c'est lundi, quelque chose arrive à échéance, un travail se termine).
- **A besoin de :** d'où viennent les données (la fiche, un tableau, un e-mail, ce qu'envoie le client).
- **Fait :** les étapes, comme vous les faites, y compris celles qui semblent évidentes.
- **Livre :** ce qui en sort et où ça va (un brouillon, une ligne dans le tableau, une alerte).
- **Ce que vous seul décidez :** le point où vous ne voulez pas que quelqu'un d'autre décide (approuver, signer, donner un prix hors liste).
- **Comment vous savez que ça s'est bien passé :** le détail que vous regardez pour le savoir.

Si le responsable n'arrive pas à remplir « Fait » en moins de 8 étapes claires, la tâche n'est pas encore prête à être déléguée : on la note « à regarder à tête reposée » et on choisit une autre candidate. Ce n'est pas un échec, c'est une information.

## 3 · Que devient la tâche ?

Avec la fiche remplie, une des trois, dans cet ordre :

| Verdict | Quand | Ce qui se passe |
|---|---|---|
| **La supprimer** | Personne ne remarque si elle n'est plus faite, ou elle se fait « parce qu'on a toujours fait comme ça » | On arrête de la faire. On le note dans `decisiones/registro.md`. C'est le meilleur résultat possible |
| **La raccourcir** | Elle est nécessaire, mais la moitié des étapes consiste à copier, chercher ou mettre au propre | L'assistant prend ces étapes ; le responsable garde la décision. C'est le cas le plus fréquent |
| **La garder** | C'est votre jugement pur, ou c'est ce que le client apprécie chez vous en personne | On n'y touche pas. On le note pour ne pas la reproposer |

## 4 · Combien il en fait seul : trois vitesses

Pour ce qu'on « raccourcit », l'assistant commence à la vitesse la plus basse et ne monte que lorsqu'une semaine s'est passée sans accroc.

| Vitesse | Comment ça marche | Passe à la suivante quand |
|---|---|---|
| **Avec vous à côté** | Vous le demandez à chaque fois et vous regardez chaque résultat | Cinq passages de suite sans rien corriger |
| **Vous laisse le brouillon** | Il le fait sans qu'on le demande (ou avec une tâche programmée) et vous laisse le résultat à approuver | Deux semaines où vous avez presque tout approuvé sans changement |
| **Ne signale que l'inhabituel** | Il le fait et l'enregistre ; il ne vous montre que ce qui sort de l'ordinaire | Jamais pour ce qui envoie, encaisse, publie ou supprime : ça reste toujours avec votre accord |

Ce qui touche à l'argent, aux clients ou à quelque chose de public ne dépasse pas la deuxième vitesse. Point.

## 5 · Le plus petit qui marche

Construis le minimum qui règle la fiche, dans cet ordre, et arrête-toi au premier qui suffit :

1. **Un modèle** dans `plantillas/` que l'assistant remplit quand vous le demandez.
2. **Une Skill** avec les étapes de la fiche (`memoria-y-skills`, section 4), pour que n'importe quelle session le fasse de la même façon.
3. **Un rappel ou une tâche programmée** (`tareas-programadas/`), seulement quand la Skill a marché à la main pendant une semaine.
4. **Un petit script** dans `herramientas/` si la partie copier et mettre au propre est toujours la même.

En haut du fichier créé va une ligne : « Semaine d'essai : à partir du [date]. Lancer à la main et lire chaque résultat jusqu'au [date + 7] ». Jusqu'à cette date, on ne programme pas et on ne monte pas de vitesse.

## 6 · Le vendredi suivant

Avant de choisir la tâche suivante, on mesure celle de la semaine passée avec la dernière ligne de la fiche (« comment vous savez que ça s'est bien passé ») et un chiffre simple : combien de fois elle a tourné, combien de fois il a fallu corriger, combien de temps elle vous a rendu. Trois résultats possibles : elle monte d'une vitesse, elle reste à la même une semaine de plus, ou elle retourne à la fiche parce qu'il manquait quelque chose.

## Ce qu'elle laisse à chaque fois

- Une entrée dans `decisiones/registro.md` : la tâche, le verdict, la vitesse et les dates de la semaine d'essai.
- Ce qui a été construit (modèle, Skill, tâche ou script), avec sa ligne de semaine d'essai.
- Un bilan de 6 lignes : quelle tâche, quel tiroir, ce qui a été construit, comment on mesure, quand on fait le point.

## Règles

- Une tâche par semaine. La deuxième attend le vendredi suivant.
- Supprimer avant de raccourcir ; raccourcir avant de construire quelque chose de nouveau.
- Rien de ce qui envoie, encaisse, publie ou supprime ne dépasse « vous laisse le brouillon ».
- Si la fiche de consignes ne peut pas s'écrire, la tâche ne se délègue pas encore.
- On ne touche qu'à `decisiones/registro.md` et à ce qui se construit.
