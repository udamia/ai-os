---
name: ver-opciones
description: Montre tout ce qu'on peut ajouter à ce Second Cerveau, en fiches simples avec leur commande, et marque d'un ✅ ce que la personne utilise déjà. Utilise-la quand quelqu'un tape « /ver-opciones », « montre les options », « le menu » ou « qu'est-ce que je peux faire d'autre avec ça ». Aussi quand on demande une configuration sans la barre oblique (« configure WhatsApp », « configurar-instagram »), pour donner la commande exacte.
---

# Voir les options

1. Lance `python herramientas/opciones.py` (sur Mac, `python3`).
2. Montre les fiches complètes et dans cet ordre, avec leurs émojis et avec le ✅ là où il apparaît. Les commandes, avec la barre oblique devant.
3. Termine par une seule ligne : « Vous les avez aussi dans le fichier `opciones.html` de votre dossier : il s'ouvre d'un double-clic. »

Les fiches restent visibles et la personne décide quand en utiliser une. Ne demande pas laquelle elle veut et ne propose pas de commencer. Si aucune n'a de ✅, montre-les simplement, sans le commenter.

S'il n'y a pas Python, lis la liste `FICHAS` de `herramientas/opciones.py` et montre-la quand même.

Quand une configuration se termine sans laisser de trace que le programme puisse voir (e-mail, agents, assistants, téléphone, copie, produit, meta, expert), la Skill qui l'a faite ajoute une ligne dans `contexto/mis-opciones.md` : `- [x] /configurar-correo`.

Dans Codex, les commandes s'écrivent avec `$` : `$configurar-whatsapp`.

Si quelqu'un demande une configuration sans la barre oblique, ne la lance pas de toi-même : dis-lui en une phrase quoi taper, par exemple : « Tapez `/configurar-whatsapp` et nous le faisons ensemble, pas à pas ». Ces commandes existent toutes, même si tu ne les vois pas parmi tes Skills.
