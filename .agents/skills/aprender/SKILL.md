---
name: aprender
description: Les leçons de la session. Elle parcourt la conversation à la recherche d'erreurs, de choses qui n'ont marché qu'après plusieurs essais et de corrections du responsable ; elle écrit chacune comme une leçon avec son signal (« tu es sur le point de faire X → arrête-toi »), les numérote et les enregistre dans memoria/lecciones.md en ajoutant, en renforçant une leçon existante ou en la remplaçant. Utilise-la quand quelqu'un dit « apprends », « qu'est-ce qu'on a appris ? », « sors les leçons », « que ça ne se reproduise pas », « note l'erreur », après quelque chose qui s'est mal passé et avant « range » (ordenar). C'est la version complète de lecciones-del-dia.
---

# Apprendre : chaque erreur ne se paie qu'une fois

Chaque erreur devient une leçon avec son avertissement : « quand tu es sur le point de faire ceci, lis d'abord ceci ». C'est un des trois mécanismes qui gardent le cerveau vivant (ranger, apprendre, élaguer : `memoria-y-skills`).

## AP1 · Chercher les candidates

Parcours la conversation et note :

- Une erreur de l'assistant : une donnée fausse, une règle pas appliquée, une commande qui a échoué pour une raison évitable.
- Une correction du responsable (« non, pas comme ça », « je te l'avais dit… »).
- Quelque chose qui n'a marché qu'après plusieurs essais.
- Une erreur du côté du responsable que l'assistant aurait pu éviter en prévenant ou en s'arrêtant.

**Ça ne compte que si un futur assistant ferait quelque chose de différent après l'avoir lue.** Ce qu'une règle écrite dit déjà, et qui n'a simplement pas été lu, n'est pas une nouvelle leçon : c'est une répétition de celle qui existe (AP3).

## AP2 · Écrire et montrer

Chaque candidate avec un numéro et quatre lignes :

```
L<n> · <sujet en quelques mots>
Ce qui s'est passé : <fait, avec la date>
Pourquoi : <la cause, pas le symptôme>
Comment l'éviter : <la règle>
Signal : <tu es sur le point de faire X → arrête-toi et Y>
Va dans : <nouvelle leçon | renforce L<m> | remplace L<m> | règle dans AGENTS.md | une Skill>
```

**Ce qui s'enregistre tout seul et ce qui se demande :**
- Les leçons qui rendent le système plus rapide (moins d'étapes pour le responsable, moins de questions répétées, moins de blocages) **s'enregistrent sans demander** et se montrent à la fin : « si l'une d'elles est fausse, dites-moi laquelle et je la retire ».
- Les leçons qui ajoutent une étape au responsable ou touchent une règle dure de `AGENTS.md` **se montrent d'abord** et ne s'écrivent que si le responsable confirme : « Lesquelles j'enregistre ? Aucune, c'est possible aussi. » Ce qui n'est pas confirmé ne s'écrit pas.

## AP3 · Chercher avant d'écrire

Cherche le sujet dans `memoria/lecciones.md`.

- **Il n'y en a pas de semblable → AJOUTER :** la leçon au format ci-dessous.
- **Il y en a une qui dit la même chose → RENFORCER :** ajoute le cas avec sa date et augmente le compteur de fois.
- **Il y en a une qui dit le contraire → REMPLACER :** l'ancienne est marquée « REMPLACÉE par L<n> le <date> ». On ne supprime rien.
- Si c'est la règle d'un processus, elle va aussi dans la Skill de ce processus, à l'étape où elle sert.

Format dans `memoria/lecciones.md` :

```
### L<n> · <sujet> · <date> · fois : 1
Signal : Si tu es sur le point de <X>, arrête-toi et <Y>.
Pourquoi : <ce qui s'est passé et quand>.
Comment : <l'action concrète>.
```

## AP4 · L'échelle

| Fois où il a fallu le dire | Ce qu'on fait |
|---|---|
| 1 | Leçon dans `memoria/lecciones.md` |
| 2 | `fois : 2` et **on propose une ligne pour `AGENTS.md`** (modifiée avec l'accord du responsable) |
| 3 | `fois : 3` et **on propose un garde-fou** : une vérification dans un script, une étape obligatoire dans la Skill, ou un rappel automatique. Une règle qu'il faut répéter trois fois ne se règle pas en l'écrivant mieux |

## AP5 · Plafond

`memoria/lecciones.md` ne dépasse pas une soixantaine de leçons vivantes. Quand on s'en approche, avant d'ajouter : les leçons qu'un script fait déjà respecter passent dans la section « Déjà automatiques » ; deux leçons de même cause se fusionnent ; celles qui ne se sont pas répétées en 90 jours passent dans « Historique ». C'est l'élagage qui s'en charge (`memoria-y-skills`), avec l'accord du responsable.

## AP6 · Clôture

```
🧠 Leçons <date>
Enregistrées : L<n> nouvelle · L<m> renforce L<k> (2e fois)
Non enregistrées : L<j>
À décider : <ligne proposée pour AGENTS.md ou garde-fou, s'il y en a>
```

Cette Skill ne fait pas la sauvegarde (commit) : c'est `ordenar` qui la fait. Si elles vont ensemble, d'abord `aprender` puis `ordenar`.

## Règles

- On n'accuse personne : la leçon sert à ce que le système ne recommence pas.
- Ni données de clients ni mots de passe dans une leçon.
- Des dates absolues (15/03/2026), jamais « hier ».
- Une leçon est un signal, pas un paragraphe : si elle ne tient pas en 4 lignes, il lui faut un garde-fou, pas plus de texte.
