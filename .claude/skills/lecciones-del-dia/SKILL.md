---
name: lecciones-del-dia
description: Raccourci de la Skill aprender. Utilise-la quand quelqu'un dit « les leçons du jour » ou « qu'est-ce qu'on a appris aujourd'hui ». Elle parcourt la conversation, écrit chaque leçon avec son signal et l'enregistre dans memoria/lecciones.md en suivant les règles de aprender.
---

# Les leçons du jour (raccourci)

C'est la même chose que la Skill `aprender`, pensée pour la fin de journée. Suis `.claude/skills/aprender/SKILL.md` du début à la fin :

1. Cherche les candidates dans la conversation (erreurs, corrections, ce qui a demandé plusieurs essais).
2. Écris-les avec leur signal (« si tu es sur le point de X, arrête-toi et Y ») et montre-les numérotées.
3. Enregistre dans `memoria/lecciones.md` celles qui rendent le système plus rapide ; celles qui ajoutent une étape ou touchent une règle dure, seulement avec l'accord.
4. Termine par un résumé de ce qui a été enregistré et de ce qui ne l'a pas été.

La sauvegarde, c'est `ordenar` qui la fait, ensuite.
