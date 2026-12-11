---
name: actualizar-mi-cerebro
description: Apporte la dernière version de ce dossier sans toucher aux informations de la personne. Utilise-la quand on dit « mets à jour mon cerveau », « apporte la dernière version du dossier » ou qu'on tape /actualizar-mi-cerebro.
---

# Mettre à jour mon cerveau

1. Lance `python herramientas/actualizar.py` (sur Mac, `python3`). Il regarde seulement et montre ce qu'il apporterait.
2. Raconte-le-lui en trois lignes : ce qui s'ajoute, ce qui se renouvelle et que ses informations restent intactes (contexte, clients, décisions, mémoire, travaux, réponses WhatsApp et clés).
3. Avec son OK, `python herramientas/actualizar.py --hacer`. Il garde une copie de tout ce qu'il remplace.
4. Lance `python herramientas/revisar_repo.py` : il doit dire **TOUT EST BON **.
5. Demande-lui de fermer et de rouvrir Claude dans ce dossier.

S'il y a des fichiers qu'elle a adaptés, les siens restent. La version du dossier est dans `archivo/copias-de-la-carpeta/<date>/para-mirar/` : regarde les deux et, s'il y a quelque chose d'utile pour elle, propose de l'ajouter à la sienne, avec son OK. `AGENTS.md` fait toujours partie de ce groupe.

Pour tout remettre comme avant : `python herramientas/actualizar.py --volver`.
