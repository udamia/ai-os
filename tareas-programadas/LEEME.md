# Tâches programmées : modèles

La formule d'une bonne tâche : **quand + ce que vous voulez + pour qui + sous quel format + où il vous le laisse.**

## Où programmer chacune

| Application | Comment | Continue-t-elle avec l'ordinateur éteint ? |
|---|---|---|
| Claude (application, toute offre payante) | Dans une conversation : « Du lundi au vendredi à 7 h 30, fais ceci : … » et **Planifier**. Ou **Planifié > Nouvelle tâche > Configurer manuellement** (ou un nom similaire) | Oui, elle tourne dans le cloud (sauf si vous choisissez un dossier de votre ordinateur) |
| Claude Code, dans le cloud (tâches planifiées, anciennement « routines ») | `/schedule` dans le terminal ou claude.ai/code/routines > New task. Elle travaille sur une copie de votre dépôt GitHub : elle ne voit pas `clientes-privado/` | Oui |
| Claude Code, sur votre ordinateur | Onglet Code > **Planifié > Nouvelle tâche > Configurer manuellement** > Paramètres avancés > **Seulement sur cet ordinateur** | Non : l'application doit être ouverte et l'ordinateur réveillé |
| ChatGPT | Une nouvelle conversation avec l'horaire écrit dans la consigne. Elles apparaissent dans **Tâches planifiées** (ou un nom similaire) | Oui |
| ChatGPT, quand un e-mail arrive (à partir de Plus) | **Work**, avec Gmail connecté : vérifiez le déclencheur, la condition et la demande | Oui |
| Gemini | Une demande avec le jour et l'heure (actions programmées) ou **Task** sous la zone de texte | Oui, sauf si Task utilise le Chrome de votre ordinateur |
| Grok | grok.com/automations | Oui |

## Les modèles

| Tâche | Quand | Où elle marche le mieux |
|---|---|---|
| [L'alerte du matin](aviso-de-la-manana.md) | Du lundi au vendredi à 7 h 30 | Claude Code, tâche de bureau sur votre dossier (elle voit `clientes-privado/`) ; la Skill `manana` |
| [Bonjour](buenos-dias.md) | Du lundi au vendredi à 7 h 30 | Claude (tâche planifiée depuis la conversation, dans le cloud) ou ChatGPT/Gemini avec vos applications connectées |
| [Papiers en attente](papeles-pendientes.md) | Chaque lundi à 8 h | Claude avec le connecteur Google (Drive et Gmail) |
| [Le résumé du lundi](resumen-del-lunes.md) | Chaque lundi à 8 h | Claude Code, tâche de bureau sur votre dossier (l'ordinateur réveillé) |
| [Les e-mails du matin](correos-de-la-manana.md) | Les jours ouvrés à 8 h | Claude, tâche planifiée avec le connecteur Gmail |
| [La clôture du mois](cierre-del-mes.md) | Le 1er de chaque mois | Claude Code, tâche de bureau sur votre dossier |
| [Relais 1 · L'e-mail du vendredi](relevo-viernes-1-correo.md) | Le vendredi à 16 h | Claude ou ChatGPT payant, avec Gmail |
| [Relais 2 · Lundi prêt](relevo-viernes-2-lunes-listo.md) | Le vendredi à 17 h (une heure après le relais 1) | Claude Code, tâche de bureau sur votre dossier |

**Relais :** les deux tâches du vendredi travaillent l'une après l'autre. La première laisse un fichier et la seconde le lit. Les premières semaines, lisez les deux résultats.
