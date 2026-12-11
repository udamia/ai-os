---
name: configurar-agentes
description: Met au travail un agent du dossier agentes/ (devis sans réponse, rendez-vous de demain, avis, factures à encaisser, échéances), avec son jour et son heure. S'utilise uniquement quand on tape la commande /configurar-agentes (dans Codex, $configurar-agentes). Parler d'agents dans une conversation ne l'active pas.
disable-model-invocation: true
---

# Vos agents

Un agent fait une tâche tout seul, le jour que la personne choisit, et lui laisse le travail prêt à valider.

1. Lis `agentes/LEEME.md`, son métier et `contexto/sobre-mi.md` (ce qui lui pèse dans la journée). Montre-lui les trois qui lui servent le plus, une ligne chacun : ce qu'il fait et ce qu'il lui laisse prêt. Plus bas, sur une ligne, les autres par leur nom.
2. Avec celui qu'elle choisit, ouvre son fichier et complète les [crochets] avec sa fiche.
3. S'il utilise son e-mail ou son agenda, connecte-le d'abord (`/configurar-correo`).
4. Fais la tâche une fois maintenant, avec ses données, et montre-lui le résultat. Ajuste ce qu'elle veut.
5. Programme-le comme dit le fichier, avec le jour et l'heure qu'elle choisit (`tareas-programadas/LEEME.md` explique où). Dans l'application Claude : **Code > Scheduled > New task**.
6. Dis-lui quand elle aura le premier et où il sera.

Ajoute `- [x] /configurar-agentes` dans `contexto/mis-opciones.md`.
