---
name: configurar-correo
description: Connecte l'e-mail et l'agenda de la personne, pour que l'assistant lui dise à quoi répondre et qui elle voit aujourd'hui. S'utilise uniquement quand on tape la commande /configurar-correo (dans Codex, $configurar-correo). Parler d'un e-mail dans une conversation ne l'active pas.
disable-model-invocation: true
---

# Votre e-mail et votre agenda

1. Dis-lui ce qu'elle y gagne : chaque matin, elle sait quels e-mails attendent une réponse et ce qu'elle a dans l'agenda. L'assistant lit et prépare des brouillons ; c'est elle qui les envoie.
2. Dans l'application Claude : **Paramètres > Connecteurs > Gmail > Connecter**. Une fenêtre Google s'ouvre : elle choisit son compte et accepte. Son mot de passe, elle ne le tape que là.
3. Qu'elle ferme et rouvre ce dossier. Essaie : « Quels e-mails du jour attendent une réponse ? ». Montre-lui-en trois, une ligne chacun.
4. Pareil avec **Google Agenda**. Essaie : « Qu'est-ce que j'ai demain ? ».
5. Si elle utilise Outlook ou une autre messagerie, cherche-la dans cette même liste de connecteurs. Plus de détails : `referencias/conectores.md`.
6. Lance la Skill `manana` : elle comprend maintenant les e-mails et l'agenda.

Pour terminer, ajoute `- [x] /configurar-correo` dans `contexto/mis-opciones.md` (crée le fichier s'il n'existe pas).
