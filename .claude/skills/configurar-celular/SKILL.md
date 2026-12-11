---
name: configurar-celular
description: Connecte l'application Claude du téléphone à ce dossier, pour suivre et confier des travaux depuis le téléphone. S'utilise uniquement quand on tape la commande /configurar-celular (dans Codex, $configurar-celular).
disable-model-invocation: true
---

# Votre assistant, dans l'application du téléphone

1. Qu'elle installe l'application **Claude** (iPhone ou Android) et se connecte avec le même compte que sur l'ordinateur.
2. Sur l'ordinateur, avec ce dossier ouvert, qu'elle tape `/remote-control`. Un code QR ou un lien apparaît : elle l'ouvre avec le téléphone.
3. Dans l'application, onglet **Code**, elle voit cette même conversation. Qu'elle demande de là : « On en est où ? ».
4. Qu'elle envoie la photo d'une facture : elle s'enregistre avec le sous-agent `ordenador-de-facturas`.

Laissez votre ordinateur allumé : c'est de là que travaille votre assistant. Guide officiel : https://code.claude.com/docs/en/remote-control

Si elle préfère discuter comme avec une personne, il y a `/configurar-telegram`.

Ajoute `- [x] /configurar-celular` dans `contexto/mis-opciones.md`.
