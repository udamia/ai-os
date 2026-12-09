---
name: revisar-mi-cerebro
description: Vérifie que le second cerveau est bien construit et à jour. Contexte complet et récent, règles sans contradictions, Skills et sous-agents bien formés et copiés pour Codex, chemins qui existent, pas de mots de passe ni de données de clients mal placés, et ce qui sert ou ne sert pas. Elle laisse un rapport daté dans trabajos/revisiones/ avec une note par domaine et les 3 améliorations qui apportent le plus. Utilise-la quand quelqu'un dit « vérifie mon cerveau », « audite le dossier », « est-ce que tout est bien réglé ? », une fois par mois et avant une migration.
---

# Vérifier mon cerveau

Une revue de structure : est-il bien construit ? (Quelle partie de l'activité améliorer, c'est le rôle de `mejorar-una-tarea`.) Elle ne fait que lire. Elle laisse un rapport et propose ; elle ne change quelque chose qu'avec l'accord.

## Étape 1 · La partie mécanique

```
python herramientas/revisar_repo.py
```

(Sur Mac, `python3`.) Fichiers obligatoires, Skills avec en-tête et name identique au dossier, copie identique pour Codex, sous-agents bien formés, `.gitignore` avec ce qui ne s'envoie pas, pas de mots de passe, pas de données personnelles hors de `contexto/` et `clientes-privado/`. Ce qu'il signale va en premier dans le rapport.

## Étape 2 · Les quatre domaines (note de 0 à 5 chacun)

### A · Contexte (est-ce qu'il me connaît ?)
- `contexto/` sans [crochets] dans ficha, sobre-mi, voz et prioridades.
- La fiche a les prix, les horaires, les conditions et au moins 5 questions fréquentes.
- `prioridades.md` relu il y a moins de 60 jours (regarde la date du fichier ou la dernière ligne).
- `voz.md` avec au moins un vrai message collé.

### B · Règles (est-ce qu'il sait travailler ?)
- `AGENTS.md` et `CLAUDE.md` cohérents (CLAUDE importe AGENTS ; rien qui dise le contraire dans les deux).
- Les règles dures sont là (rien ne part sans accord ; les mots de passe dans `.env` ; les clients dans `clientes-privado/` ; l'ancien dans `archivo/`).
- `memoria/lecciones.md` avec des leçons vivantes et pas de contradiction entre deux d'entre elles.
- Aucun chemin cité dans `AGENTS.md` ou dans une Skill ne pointe vers un fichier qui n'existe pas (cherche les `` `ruta/` `` et vérifie).

### C · Capacités (est-ce qu'il a ce qu'il lui faut ?)
- Skills : chacune avec `name` identique au dossier et une `description` qui dit quand l'utiliser ; pas deux qui se déclenchent avec la même phrase (compare les descriptions).
- Sous-agents avec `name`, `description` et des outils minimaux.
- Scripts de `herramientas/` : chacun tourne avec `--help` ou sans arguments sans planter (au moins `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`).
- Connecteurs : ceux que la personne a dit utiliser dans `sobre-mi.md` sont bien connectés (demande si on ne peut pas le vérifier).

### D · Usage (est-ce qu'il sert ?)
- `trabajos/` avec des fichiers des 14 derniers jours.
- `decisiones/registro.md` avec des entrées du dernier mois.
- Les tâches programmées listées comme actives dans `tareas-programadas/` tournent-elles vraiment ? (le dernier résultat dans `trabajos/`).
- Skills jamais utilisées en 60 jours : candidates à l'archivage, pas à la suppression.

## Étape 3 · Le rapport

`trabajos/revisiones/AAAA-MM-JJ.md` :

```
# Revue · <date>
Mécanique : TOUT EST BON / <n> avertissements
A Contexte : n/5 · B Règles : n/5 · C Capacités : n/5 · D Usage : n/5 · Total : n/20

## Ce qui a échoué, avec preuve
- <domaine> · <quoi> · <où> · <comment ça a été vérifié>

## Les 3 améliorations qui apportent le plus (dans l'ordre)
1. <quoi> → <qui> → <comment vérifier que c'est fait>
2. ...
3. ...

## Par rapport à la revue précédente (s'il y en a une)
<ce qui a monté, ce qui a baissé, ce qui a été corrigé>
```

Chaque échec avec une preuve : chemin, ligne ou commande. Sans preuve, ce n'est pas un échec, c'est un soupçon, et on l'appelle ainsi.

## Étape 4 · Ce qu'on fait de chaque chose

- Les points mécaniques (une Skill sans copie pour Codex, un name différent du dossier) : on corrige sur-le-champ avec l'accord, c'est sans risque.
- Une contradiction entre règles : on la montre, et le responsable décide. On ne choisit pas tout seul.
- Un chemin cassé : on le corrige avec le bon nom ou on retire la référence.
- Un contexte ancien : proposer `entrevistame` avec le sujet précis.
- Une capacité qui manque : proposer `mejorar-una-tarea`.
- Ne pas annoncer une meilleure note avant la prochaine revue : l'usage se construit avec l'usage.

## Règles

- Lecture seule. La seule chose qu'elle écrit, c'est le rapport (et les corrections mécaniques avec accord).
- Elle n'ouvre jamais `.env` ni `clientes-privado/` pour en montrer le contenu : elle confirme seulement qu'ils existent et qu'ils sont hors de git.
- Une fois par mois suffit. Avant de déplacer le cerveau sur un autre ordinateur, c'est obligatoire.
