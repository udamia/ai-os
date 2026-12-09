---
name: entrevistame
description: Une conversation guidée pour sortir de votre tête ce qui n'est pas encore écrit (une idée, un plan, une façon de faire que vous seul connaissez, une décision difficile) et le laisser rangé dans un fichier. Utilise-la quand quelqu'un dit « interviewe-moi », « pose-moi des questions sur X », « aide-moi à réfléchir à X », « je veux mettre cette idée sur papier », « complétons ce qui manque sur mon activité ». Ce qui est confirmé va dans contexto/ ou decisiones/ ; le reste reste dans le fichier de la conversation.
---

# Interviewe-moi : la conversation avec quelqu'un qui prend des notes

Pour ce que vous avez en tête et pas dans un fichier. L'assistant fait l'intervieweur et le preneur de notes à la fois : il pose des questions courtes, de temps en temps il reformule ce qu'il a compris, et à la fin il vous laisse une fiche rangée avec ce qui est clair, ce qui reste à décider et ce qu'il faut aller chercher.

## Trois types de conversation

| Type | Pour quoi faire | Comment ça se termine |
|---|---|---|
| **Coucher une idée** | Une nouvelle prestation, une promotion, un changement dans votre façon de travailler | Une fiche avec l'idée écrite au propre et les prochaines étapes |
| **Construire un plan** | Quelque chose avec des dates et des parties (déménager la boutique, une saison, un lancement) | Un plan semaine par semaine, avec qui fait quoi |
| **Compléter le contexte** | Ce que l'assistant ne sait pas encore de votre activité ou de vous | Les pages de `contexto/` mises à jour |

Si on ne sait pas lequel, c'est la première question.

## Avant la première question

1. Lis `AGENTS.md` et ce qui, dans `contexto/`, touche au sujet. Ce qui est déjà écrit ne se redemande pas ; si besoin, on le confirme en une ligne (« J'ai noté que vous ouvrez de 9 h à 18 h : c'est toujours le cas ? »).
2. Ouvre la fiche de conversation dans `trabajos/charlas/AAAA-MM-JJ-<tema>.md` (s'il y en a déjà une sur le même sujet, demande s'il faut la continuer). En haut : sujet, type de conversation, date, et les trois sections vides ci-dessous.
3. Une ligne pour le responsable : où est la fiche et comment va se passer la conversation (« des questions courtes, toutes les trois je résume ce que j'ai compris, arrêtez quand vous voulez »).

## Comment se passe la conversation

- **Une question, courte.** Si la réponse demande un exemple, donnes-en un de son métier, présenté comme un exemple.
- **Du général au détail :** d'abord pour quoi et pour qui ; ensuite comment ; à la fin combien et quand.
- **Toutes les trois réponses, l'écho :** l'assistant reformule en deux ou trois lignes ce qu'il a compris (« donc : X, Y, et Z reste ouvert ») et l'écrit dans la fiche. Si l'écho est faux, le responsable le corrige tout de suite et la fiche est corrigée. Ainsi, les malentendus ne s'accumulent pas.
- **Avant de changer de sujet et avant de s'arrêter, la fiche est toujours écrite.** Si l'écriture échoue, dis-le et corrige avant de continuer.
- **Ce qu'on ne sait pas ne s'invente pas :** ça va dans « À chercher », avec qui peut le savoir (l'expert-comptable, un fournisseur, vérifier un tableau).
- **Ce que l'assistant propose est marqué comme proposition.** Ce que dit le responsable va avec ses mots quand la formulation compte (un prix, une phrase qu'il utilise, un nom).
- **Les décisions se séparent des idées :** « on va faire comme ça » est une décision ; « on pourrait » est une idée.
- Quand le sujet est épuisé ou que le responsable dit « on s'arrête », on s'arrête. Une dernière question, seulement si elle n'a pas été abordée : « Qu'est-ce qui vous inquiète là-dedans et que je ne vous ai pas demandé ? ».

## La fiche

```
# <Sujet> · conversation du <date> · type : <coucher une idée / construire un plan / compléter le contexte>
État : en cours | en pause | terminée

## Ce qui est clair
- <fait ou décision, avec les mots du responsable si ça compte>

## Ce qui reste à décider
- <option A / option B, quelle information il faut pour décider>

## À chercher
- <quoi> → <qui ou où>

## Propositions de l'assistant (non confirmées)
- <idée>

## La conversation, dans l'ordre
- <heure> · <sujet de la question> · <ce qu'il a dit, en une ligne>
```

Si une réponse plus tardive change une réponse précédente, on ne supprime pas la précédente : on ajoute « (changé : voir <heure>) ».

## À la clôture ou à la pause

1. Relis la fiche en cherchant des contradictions (deux choses qui ne peuvent pas être vraies en même temps). On les marque dans « Ce qui reste à décider » ; l'assistant ne choisit pas à la place du responsable.
2. **Conversation de contexte :** ce qui est dans « Ce qui est clair » va dans la page de `contexto/` qui correspond, sans écraser ce dont on n'a pas parlé, avec la date. Les décisions vont dans `decisiones/registro.md`. Le reste reste dans la fiche.
3. **Idée ou plan :** la fiche est le résultat. S'il en est sorti une tâche répétitive à déléguer, propose `mejorar-una-tarea` ; s'il en est sorti un nouveau produit ou une nouvelle prestation, `lanzar-producto`. Elles ne se lancent pas toutes seules.
4. Termine en 5 lignes : où est la fiche, ce qui est allé dans `contexto/` ou `decisiones/`, ce qui reste à décider, ce qu'il faut chercher et où reprendre.

## Ce qu'elle ne fait pas

- Elle n'envoie rien, ne change pas les règles de `AGENTS.md` sans accord, et ne demande ni ne garde de mots de passe ou de données de clients.
- Elle ne transforme pas sa propre proposition en donnée de l'activité : seul ce que le responsable a confirmé arrive dans `contexto/`.
