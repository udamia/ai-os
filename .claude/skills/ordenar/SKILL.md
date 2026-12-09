---
name: ordenar
description: La clôture d'une session. Elle range à sa place seulement ce qui est nouveau dans cette conversation (leçons, décisions, contexte, état d'un long travail), en cherchant d'abord pour mettre à jour au lieu de dupliquer, lance la vérification du dépôt et sauvegarde sur GitHub avec un seul commit. Utilise-la quand quelqu'un dit « range », « enregistre le travail du jour », « ferme la session », « que rien ne se perde », « fais une sauvegarde », et à la fin d'un long travail. S'il n'y a rien de nouveau, elle le dit et ne touche à rien.
---

# Ranger : ce qui est nouveau ne reste pas dans la conversation

À la clôture, ce qui a été décidé, appris ou avancé va dans son fichier et se sauvegarde. C'est le premier des trois mécanismes du cerveau (ranger, apprendre, élaguer).

## O1 · Ce qui a été nouveau

Parcours la conversation et liste seulement ce qui a laissé une information nouvelle :

| Ce que c'était | Où ça va |
|---|---|
| Une correction, une règle ou une préférence du responsable | `memoria/lecciones.md` (avec la Skill `aprender`) ou une ligne dans `AGENTS.md` si c'est permanent (avec son accord) |
| Une donnée de l'activité (prix, horaires, conditions, nouvel outil) | `contexto/ficha-del-negocio.md` ou la page de `contexto/` qui correspond |
| Une décision | `decisiones/registro.md`, une ligne à la fin : date · quoi · pourquoi |
| Un long travail à moitié fait | son `trabajos/<trabajo>/estado.md` (tableau des phases, décisions en cours, journal) |
| Quelque chose d'ouvert qui continue plus tard | `clientes-privado/tareas.md` |
| Une erreur qui a demandé plusieurs essais | la leçon (`aprender`) |

**Ce qui n'y va pas :** ce qui est déjà dans les fichiers, ou ce qui ne compte que pour cette conversation.

**Si la liste est vide et que `git status` ne montre aucun changement :** « rien de nouveau à enregistrer », et c'est fini. Pas de commit vide.

## O2 · Chercher avant d'écrire

Pour chaque point, cherche dans le fichier de destination avec deux ou trois mots du sujet. Un des quatre :

- **AJOUTER :** ça n'existe pas. On l'ajoute.
- **METTRE À JOUR :** ça existe déjà. On modifie cet endroit sans perdre la raison (« Mis à jour le 15/03 : … »). Jamais une nouvelle entrée pour chaque correction sur le même sujet.
- **REMPLACER :** le nouveau annule l'ancien. L'ancien est marqué « REMPLACÉ le <date> : maintenant … ». **On ne supprime rien.**
- **RIEN :** c'est déjà dit de la même façon.

Tout ce qui déplace, fusionne ou archive plus que ce qui vient de cette session se propose et attend l'accord.

## O3 · Écrire

- Des dates absolues (15/03/2026), jamais « aujourd'hui » ou « hier ».
- Qui l'a dit, si ça compte (le responsable, l'expert-comptable, un client sans son nom).
- Pas de données de clients en dehors de `clientes-privado/`. Jamais de mots de passe.
- Avant de modifier un fichier, relis-le : une autre session a pu y toucher.

## O4 · Vérifier et sauvegarder

1. `python herramientas/revisar_repo.py` (sur Mac, `python3`). **S'il signale un mot de passe ou des données personnelles mal placées, pas de commit :** on corrige d'abord.
2. Si tu as modifié une Skill : `python herramientas/sincronizar_skills.py` pour que la copie de Codex soit identique.
3. `git add` **par chemin** pour ce qui a été touché (jamais `git add -A` : ainsi, aucun fichier qui ne devrait pas partir ne se glisse).
4. **Un seul commit** avec le message « Ordenar <date> <heure> : <ce qui a été enregistré> ».
5. `git push`. S'il dit que les branches ont divergé (« diverged », « non-fast-forward ») : arrête-toi et préviens. Jamais de fusion automatique ni de push forcé. Pas d'internet : le commit local est déjà la sauvegarde ; dis « enregistré en local, reste à envoyer en ligne ».

Si le responsable n'utilise pas GitHub, O4 s'arrête à l'étape 1 : les fichiers sont déjà dans son dossier (et dans la sauvegarde qu'il a mise en place).

## O5 · Réponse

```
🗂️ Rangé le <date> à <heure>
Leçons : <n> nouvelles · <n> mises à jour
Décisions : <n> (ou « aucune »)
Contexte : <quel fichier a changé, ou « pas de changement »>
Travaux : <estado.md modifié, ou « aucun »>
Sauvegarde : 🟢 envoyée sur GitHub · 🟡 seulement en local : <raison> · ⚪ pas de GitHub
Pour l'élagage : <ce qu'il a vu à fusionner ou archiver, ou « rien »>
```

## Règles

- Le commit se fait sur demande : « range » compte comme une demande. En dehors de ça, personne ne fait de commit de lui-même.
- Jamais `git add -A`, jamais de fusion automatique, jamais de push forcé.
- On ne supprime rien : l'ancien se marque ou se déplace dans `archivo/`.
- `ordenar` n'élague pas : s'il voit quelque chose à fusionner ou archiver, il le note pour l'élagage (`memoria-y-skills`).
- Si elles vont ensemble, d'abord `aprender`, puis `ordenar`.
