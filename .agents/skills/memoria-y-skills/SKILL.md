---
name: memoria-y-skills
description: Celle qui apprend à écrire tout le reste. Ce qui va en mémoire et ce qui n'y va pas (et ce qui va dans AGENTS.md, dans contexto/, dans une Skill, dans un estado.md ou dans decisiones/), comment s'écrit et se met à jour une leçon, comment marche l'élagage (doublons, périmés, contradictions), l'estado.md pour reprendre un long travail, et comment écrire une nouvelle Skill (en-tête, déclencheurs, étapes, arrêts, version). Utilise-la quand quelqu'un dit « garde ça », « souviens-toi que », « c'est une règle », « nettoie la mémoire », « fais la Skill pour X », « transforme-le en Skill », « comment je reprends X », et avant de créer ou de modifier n'importe quel SKILL.md.
---

# Mémoire et Skills

Pour que ce qui a été appris ne se perde pas, vive en un seul endroit, et que n'importe quelle session le trouve et l'applique de la même façon.

## 1 · Où va chaque chose (avant d'écrire, choisis l'endroit)

| Ce que c'est | Où ça va |
|---|---|
| Une correction ou une préférence du responsable qui vaut pour beaucoup de tâches | `memoria/lecciones.md` (Skill `aprender`) |
| Une donnée de l'activité (prix, horaires, conditions, outil) | `contexto/ficha-del-negocio.md` ou la page de `contexto/` qui correspond |
| Qui est le responsable, comment il travaille, comment il veut les réponses | `contexto/sobre-mi.md`, `contexto/voz.md` |
| Une consigne que chaque session doit toujours avoir chargée | `AGENTS.md` (et `CLAUDE.md` l'importe). Avec l'accord du responsable |
| Le détail long de quelque chose (une liste de prix, une procédure, un manuel) | `referencias/` |
| Le savoir-faire d'une tâche avec un début et une fin | **Une Skill** (section 4) |
| L'avancement d'un long travail | `trabajos/<trabajo>/estado.md` (section 3) |
| Une décision qui compte | `decisiones/registro.md`, à la fin, jamais supprimée |
| Ce qui reste ouvert à faire | `clientes-privado/tareas.md` |

**Jamais en mémoire ni dans `contexto/` :** des données de clients (elles vont dans `clientes-privado/`, qui n'est pas envoyé en ligne), des mots de passe ou des jetons (ils vont dans `.env`), ce qui se déduit en lisant les fichiers, les chiffres du jour.

**Quand enregistrer :** quand le responsable corrige quelque chose, confirme une règle ou dit « souviens-toi », et quand apparaît une donnée stable dont la prochaine session aura besoin et qu'elle ne peut pas déduire. Pas pour chaque détail.

## 2 · Les trois mécanismes (pour que le cerveau ne s'abîme pas)

| Mécanisme | Ce que c'est | Comment il se fait ici |
|---|---|---|
| **Ranger** | À la clôture de chaque session, ce qui est nouveau va dans son fichier avec la date et la source | Skill `ordenar` |
| **Apprendre** | Chaque erreur devient une leçon avec son avertissement : « quand tu es sur le point de faire ceci, lis ceci » | Skill `aprender` ; si elle relève d'un processus, aussi dans cette Skill |
| **Élaguer** | Un passage régulier qui retire le périmé, fusionne le répété et signale ce qui se contredit | Cette Skill, section 5, une fois par mois |

## 3 · L'estado.md pour reprendre un long travail

Un assistant qui redémarre ne voit pas la conversation. Chaque travail qui dure plus d'une session a son `trabajos/<trabajo>/estado.md` avec trois blocs :

1. **Tableau des phases** avec feu et date (🟢 fait · 🟡 attend le responsable · 🔴 bloqué · ⚪ pas commencé · ⏸️ en pause volontaire).
2. **Décisions en cours, 15 lignes au maximum :** nom, périmètre, ce qui est approuvé. Le nouveau l'emporte sur l'ancien. C'est la seule chose à lire pour reprendre.
3. **Journal :** une ligne par événement, avec date, heure et origine (« 15/03 10:40 (le responsable, par conversation) : couverture approuvée, option B »).

On l'écrit à l'ouverture et à la fermeture de chaque arrêt, quand on choisit quelque chose et quand on termine une phase. Ce qui est refusé va dans `descartados/`. « On continue X » = lire l'`estado.md` et envoyer la fiche avec ce qu'il y a, l'arrêt qui est ouvert et ce dont on a besoin.

**La différence :** la mémoire garde comment on travaille ; `estado.md` garde où en est ce travail.

## 4 · Comment écrire une Skill

### Avant
1. Est-ce qu'une Skill semblable existe déjà ? (`ls .claude/skills/`). Si oui, on améliore celle-là.
2. Rassemble les sources : les leçons sur le sujet, les Skills voisines, les scripts qui existent déjà, ce que disent les `estado.md` de vrais travaux.
3. Trace la frontière avec les voisines : ce que fait celle-ci et ce qu'elle laisse à chacune des autres. Si une autre couvre déjà une étape, on l'appelle, on ne la copie pas.

### Le dossier et l'en-tête
`.claude/skills/<nombre-en-minusculas>/SKILL.md`. Ses propres scripts vont dans `scripts/` à l'intérieur de ce dossier ; si plusieurs Skills les utilisent, dans `herramientas/`.

```
---
name: <identique au dossier>
description: <ce qu'elle fait, en une ou deux phrases>. Utilise-la quand quelqu'un dit « <phrase exacte> », « <une autre> », <situation sans phrase>.
---
```

**C'est la `description` qui décide si la Skill se déclenche :** elle contient les phrases telles que le responsable les dit, entre guillemets, et les situations. Jusqu'à 1 024 caractères. Dans la description, évitez les deux-points suivis d'une espace (le format de l'en-tête les comprend mal) : utilisez un point ou un point-virgule.

### Le corps
1. **Quand on l'utilise et quand on ne l'utilise pas** (et quelle Skill utiliser dans ce cas).
2. **Ce qui en sort et quand c'est terminé.**
3. Des **étapes** numérotées : ce qu'on lit, ce qu'on lance (commande exacte), ce qui en sort. **Les arrêts 🛑 avec un code :** ce qu'on montre, ce que répond le responsable, qui décide.
4. **Des règles et une liste de contrôle** qu'on coche point par point. Les règles dures de `AGENTS.md` ne s'assouplissent pas dans une Skill.
5. **Améliorations :** versions et corrections, une ligne chacune.

Si on l'utilise par messagerie depuis un téléphone : format court, une donnée par ligne, options numérotées.

### À la fin
1. S'il y a un script : `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`.
2. `python herramientas/sincronizar_skills.py` (la copie pour Codex).
3. `python herramientas/revisar_repo.py`.
4. La ligne dans `AGENTS.md` si le responsable doit savoir qu'elle existe (avec son accord).

### Versions
- **0.1 brouillon :** écrite à partir des sources, sans correction du responsable.
- **0.x testée :** le responsable a demandé un essai à blanc (« dis-moi comment tu ferais, sans rien faire ») et l'a corrigée.
- **1.0 :** elle a tourné sur une vraie demande et ça s'est bien passé.

## 5 · L'élagage (une fois par mois, 20 minutes)

Passe en revue `memoria/lecciones.md`, `AGENTS.md`, `contexto/` et les Skills, en cherchant :

| Constat | Ce qu'on propose |
|---|---|
| Deux leçons qui disent la même chose | Fusionner dans la plus complète ; l'autre est marquée « fusionnée dans L<n> » |
| Une leçon périmée (elle avait une date de fin) | « PÉRIMÉE le <date> » et déplacée dans la section Historique |
| Deux qui se contredisent | On l'écrit dans les deux (« en conflit avec L<n> : … s'applique ») ; la plus récente du responsable l'emporte ; si ce n'est pas clair, on demande |
| Une leçon qu'un script ou une Skill fait déjà respecter | Dans « Déjà automatiques », avec ce qui la fait respecter |
| Une Skill pas utilisée depuis 60 jours | Candidate pour `archivo/` (pas supprimée) |
| Un chemin cité qui n'existe pas | On le corrige ou on le retire |
| Un contexte pas touché depuis plus de 60 jours | Proposer `entrevistame` sur ce sujet |

Chaque constat est une proposition numérotée, une à la fois, avec l'accord du responsable. Rien en bloc. Archiver n'est pas supprimer : on déplace dans `archivo/memoria/<fecha>/`.

**On compte ce qui se mesure, pas l'impression :** avant et après, combien de leçons vivantes, combien de doublons, combien de chemins cassés. Ça va dans `trabajos/revisiones/poda-<fecha>.md`.

## 6 · Les essais à blanc (comment on entraîne une Skill)

1. Le responsable demande quelque chose de concret : « essai à blanc : prépare le devis pour la rénovation d'une cuisine ».
2. L'assistant explique pas à pas comment il ferait **sans rien faire :** ce qu'il lirait, ce qu'il demanderait (seulement ce qu'il ne peut pas déduire), quel arrêt vient en premier, combien de temps ça prend.
3. Le responsable corrige. Chaque correction va dans la Skill (section « Améliorations ») et, si elle vaut pour d'autres tâches, dans une leçon.
4. Vraie demande : on l'utilise et on note ce qui a été corrigé.
5. On ne programme que si on le demande, avec la Skill testée.
