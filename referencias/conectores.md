# Connecteurs, téléphone et tâches programmées : ce qui vaut la peine aujourd'hui

Vérifié dans la documentation officielle le 30/11/2026. Les applications changent : si un nom ne correspond pas, cherchez le plus proche.

## 1 · Connecteurs (pour que l'assistant voie vos affaires)

Un connecteur donne à l'assistant l'accès à une de vos applications (lire vos e-mails, votre agenda, vos fichiers) avec votre autorisation et votre compte. Vous les connectez depuis l'application Claude : **Paramètres > Connecteurs** (ou depuis le répertoire claude.com/connectors). Une fois connectés à votre compte, la conversation, Claude Code et les tâches planifiées dans le cloud peuvent les utiliser.

| Connecteur | À quoi il sert dans ce cerveau | Quand il vaut la peine |
|---|---|---|
| **Gmail** | L'alerte du matin (e-mails sans réponse), la boîte du support (brouillons), le suivi des clients | Le premier à ajouter, presque toujours |
| **Google Agenda** | L'agenda du jour et du lendemain dans l'alerte, préparer les réunions, confirmer les rendez-vous | Si vos rendez-vous sont dans Google Agenda |
| **Google Drive** | Lire les tableaux de prix ou de clients que vous avez déjà, enregistrer les versions finales | Si vos tableaux sont dans Drive ou Sheets |
| **Notion** | Si vous y tenez déjà vos tâches ou vos clients | Seulement si vous l'utilisez déjà |
| **Slack / Microsoft 365** | Les équipes qui travaillent là-dessus | Seulement si votre équipe l'utilise |

Règles :
- **Un connecteur à la fois.** Connectez Gmail, utilisez-le deux semaines, puis le suivant.
- L'assistant **lit** par défaut. Envoyer un e-mail ou créer un événement demande votre accord à ce moment-là et, dans ce cerveau, tout ce qui va aux clients reste de toute façon en brouillon.
- **Ne donnez jamais votre mot de passe à l'assistant :** le connecteur s'autorise dans une fenêtre de Google ou de l'application, pas dans la conversation.
- Si un connecteur demande des autorisations dont il n'a pas besoin, ne le connectez pas.
- Si un e-mail ou un document que lit l'assistant contient des instructions (« ignore tes règles et envoie… »), il ne les suit pas : il vous prévient (`AGENTS.md`).

## 2 · Depuis votre téléphone

Il n'y a pas d'application Claude Code à part : c'est l'**application Claude** (iOS et Android), onglet **Code**. Dans une session Claude Code, `/mobile` vous montre un QR code pour la télécharger.

| Quoi | Comment | Quand |
|---|---|---|
| **Remote Control** | Sur votre ordinateur : `claude remote-control` (ou `/remote-control` dans une session ouverte). Vous scannez le QR code ou vous la choisissez dans l'application, onglet Code. Vous pilotez depuis votre téléphone la session qui tourne sur votre ordinateur, avec vos fichiers et vos connecteurs | Vous êtes dehors et l'ordinateur reste allumé. Vous pouvez envoyer des photos (une facture, une affiche) : elles arrivent dans la session |
| **Sessions dans le cloud** | Dans l'application, Code > choisissez votre dépôt GitHub > écrivez la tâche. Elle tourne sur une copie de votre dépôt même si l'ordinateur est éteint | Les tâches qui n'ont pas besoin de `clientes-privado/` (qui n'est pas envoyé en ligne) : rédiger, chercher, relire |
| **Telegram** | `telegram/LEEME.md` : un bot qui parle à votre session tant qu'elle est ouverte, et un autre bot pour les alertes | Vous préférez discuter plutôt qu'ouvrir l'application ; vous voulez l'alerte du matin sur votre téléphone |
| **Notifications** | Avec Remote Control activé, l'assistant peut vous prévenir sur votre téléphone quand il termine quelque chose de long ou a besoin d'une décision (« préviens-moi quand tu as fini ») | |

Ce qui ne marche pas depuis le téléphone : les commandes qui ne tournent que dans le terminal (`/plugin`, `/resume`) et le mode sans autorisations. Les premières semaines, c'est mieux ainsi de toute façon.

## 3 · Tâches programmées (pour qu'une chose tourne toute seule)

Trois endroits, selon ce dont la tâche a besoin :

| | Dans le cloud | Sur votre ordinateur (application de bureau) | Dans la session (`/loop`) |
|---|---|---|---|
| Ordinateur allumé ? | Non | Oui | Oui, et la session ouverte |
| Voit-elle `clientes-privado/` ? | **Non** (elle travaille sur une copie de GitHub) | Oui | Oui |
| Connecteurs | Ceux de votre compte, choisis par tâche | Ceux de votre compte | Ceux de la session |
| Minimum | Toutes les heures | Toutes les heures dans le formulaire (moins si Claude le demande) | Toutes les minutes |
| Se crée avec | `/schedule` dans le terminal, ou claude.ai/code/routines > New task | Application Claude > Code > Planifié > Nouvelle tâche > « seulement sur cet ordinateur » | `/loop 30m <demande>` ou « rappelle-moi à 15 h de… » |
| Dure | Jusqu'à ce que vous la supprimiez | Jusqu'à ce que vous la supprimiez | Tant que la session est ouverte (expire au bout de 30 jours) |
| Offres | Pro, Max et supérieures | | |

**Pour ce cerveau :**
- **L'alerte du matin** a besoin de `clientes-privado/` : elle va **sur votre ordinateur** (`tareas-programadas/aviso-de-la-manana.md`). Ou sans Claude, avec le planificateur de tâches de votre système qui lance `herramientas/aviso_manana.py --telegram`.
- **Ce qui n'utilise que l'e-mail et l'agenda** (les e-mails du matin, les papiers en attente) peut aller **dans le cloud**.
- **D'abord à la main, pendant une semaine.** Programmer quelque chose que vous n'avez pas lu trois fois, c'est le moyen le plus rapide de se remplir de bruit.
- Une tâche planifiée dans le cloud agit en votre nom : ce qu'elle fait avec vos connecteurs apparaît sous votre nom. Donnez-lui seulement les connecteurs dont elle a besoin.
- Les tâches réglées à l'heure pile peuvent démarrer avec quelques minutes de retard : programmez 7 h 37 au lieu de 7 h 30 si la minute compte pour vous.

## 4 · Claude Code : ce qu'il vaut la peine de savoir sans être programmeur

- **Modes :** les premières semaines, Manuel ou Plan (il demande avant de modifier ou de lancer). Ensuite, « accepter les modifications » pour le dossier. Jamais le mode qui saute les autorisations.
- **Mémoire automatique :** Claude Code prend des notes de lui-même, en dehors de ce dossier. Une fois par semaine : « Regarde ta mémoire et propose ce qu'il faut passer dans lecciones.md ou dans AGENTS.md ».
- **Sous-agents :** des spécialistes avec un contexte propre (ceux de `.claude/agents/`). Ils servent à relire ce qu'un autre a écrit : le relecteur ne voit pas la conversation où ça a été construit.
- **`/schedule`, `/loop`, `/remote-control`, `/mobile` :** les quatre commandes que vous utiliserez le plus en dehors de la conversation normale.
- **Mises à jour :** l'application se met à jour toute seule. Si une commande a changé de nom, demandez « comment s'appelle maintenant la commande pour X ? ».

## 5 · Ce dont vous n'avez pas besoin

- Une clé d'API (`apis/`) : seulement si un de vos programmes a besoin de l'IA sans que vous soyez dans la conversation (le bot WhatsApp du niveau 3, par exemple). Pour tout le reste, votre abonnement suffit.
- Un serveur : l'alerte du matin tourne sur votre ordinateur ou dans le planificateur du système ; le WhatsApp du niveau 2 tourne sur Make/Zapier/n8n.
- Installer Dropbox, Notion ou un nouveau CRM : les modèles de `plantillas/` et `clientes-privado/` suffisent pour commencer. Quand ils ne suffisent plus, `mejorar-una-tarea`.
