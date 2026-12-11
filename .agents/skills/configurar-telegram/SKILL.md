---
name: configurar-telegram
description: Connecte Telegram à ce Second Cerveau pour lui parler depuis le téléphone et recevoir des alertes. Fait l'installation avec la personne, une étape à la fois. S'utilise uniquement quand on tape la commande /configurar-telegram (dans Codex, $configurar-telegram). Parler de Telegram dans une conversation ne l'active pas.
disable-model-invocation: true
---

# Votre assistant, sur Telegram

À la fin, la personne écrit à son bot où qu'elle soit (« qui me doit de l'argent ? », « fais un devis à Marta ») et c'est ce même cerveau qui répond, avec ses fichiers et ses règles.

**Comment ça marche, pour le lui raconter :** sur l'ordinateur reste ouverte une fenêtre qui répond sur Telegram. Laissez votre ordinateur allumé : c'est de là que travaille votre assistant. C'est une fonction de Claude Code appelée « canaux », comprise dans son abonnement ; Anthropic la propose en aperçu et l'améliore au fil du temps. Guide officiel : https://code.claude.com/docs/en/channels

**Comment tu travailles :** une étape par message. Tu fais ce qui est sur l'ordinateur ; elle, ce qui est sur le téléphone. Avant d'installer quelque chose, dis-lui ce que c'est en une ligne et attends son OK. Commence toujours par `python telegram/conectar.py --revisar` (sur Mac, `python3`) : il dit ce qui est prêt et quelle est la prochaine étape. S'il y a déjà des étapes faites, continue à partir de là.

## Étape 1 · Le bot (sur le téléphone)

1. Ouvrir Telegram et chercher **@BotFather** (celui qui a la coche bleue).
2. Lui écrire `/newbot`. Il demande un nom (« Assistant de Marta ») et un identifiant qui finit par `bot` (`assistant_marta_bot` ; s'il est pris, un autre).
3. BotFather répond avec une **clé** : des chiffres, deux points et des lettres. Elle n'est qu'à elle. Qu'elle la laisse là : elle s'en sert à l'Étape 3.

## Étape 2 · Les programmes (c'est toi qui le fais)

Selon ce qui manque dans `--revisar` :

| | Windows (PowerShell) | Mac |
|---|---|---|
| Claude Code dans le terminal | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Bun (relie Telegram à Claude) | `irm bun.sh/install.ps1 \| iex` | `curl -fsSL https://bun.com/install \| bash` |

Ensuite, le module officiel de Telegram (cela peut prendre quelques minutes) :

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install telegram@claude-plugins-official
```

Si une fenêtre tout juste ouverte dit qu'elle ne trouve pas `claude`, utilise le chemin complet : `~/.local/bin/claude`.

## Étape 3 · Enregistrer la clé

Lance `python telegram/conectar.py --abrir-llave`. Une fenêtre s'ouvre : elle y colle la clé et appuie sur Entrée. La clé ne s'affiche pas quand elle la colle. Le programme vérifie qu'elle marche et l'enregistre sur son ordinateur.

Si elle la colle dans la conversation, accompagne-la pour en demander une autre (dans BotFather, `/revoke`) : ainsi, elle seule a celle qui marche.

## Étape 4 · Associer

1. Lance `python telegram/conectar.py --abrir`. La fenêtre de son assistant s'ouvre. La première fois, il peut lui demander de se connecter avec son compte Claude et de confirmer qu'elle fait confiance au dossier : qu'elle dise oui.
2. Depuis le téléphone, qu'elle écrive « bonjour » à son bot. Le bot répond avec un code.
3. Dans **cette fenêtre**, qu'elle tape `/telegram:access pair` et le code.
4. Et ensuite : `/telegram:access policy allowlist`. Avec ça, le bot ne répond qu'à elle.

## Étape 5 · Les alertes et le raccourci

1. `python telegram/conectar.py --vincular` : les alertes (le point du matin, celles des tâches terminées) passent par le même bot.
2. `python telegram/avisar.py "Bonjour, je suis votre cerveau"` : elle doit le recevoir.
3. `python telegram/conectar.py --acceso` : place sur le Bureau « Mon assistant sur Telegram ». Un double-clic et il répond.
4. Pour qu'il réponde toute la journée : que l'ordinateur ne se mette pas en veille tant qu'il est branché (Windows : **Paramètres > Système > Alimentation** ; Mac : **Réglages Système > Batterie** ou **Énergie**).

## Étape 6 · La première conversation

Qu'elle essaie depuis le téléphone, dans cet ordre : « On en est où ? » · « Qu'est-ce que je peux te demander d'ici ? » · un vrai devis. Quand l'assistant a besoin d'une autorisation, elle reçoit sur Telegram les boutons pour dire oui ou non.

Demande-lui une seule chose : « Voulez-vous que je nomme vos clients sur Telegram, ou préférez-vous que je donne seulement des chiffres ? ». Enregistre la réponse dans `contexto/telegram.md` (`Noms des clients : oui` ou `non`). Si elle dit oui, ajoute avec son OK cette ligne à la fin des règles de `AGENTS.md` : « Sur Telegram, dans ma conversation privée avec le bot, tu peux nommer mes clients ; les téléphones, les documents et les données de santé, non ».

Comment il répond depuis le téléphone : Skill `atender-telegram`.

Termine par `python telegram/conectar.py --revisar` : tout en ✅. Note dans `decisiones/registro.md` : « [date] · Telegram connecté ».

## Si quelque chose ne répond pas

- Le bot ne répond pas : la fenêtre doit être ouverte. Un double-clic sur le raccourci.
- Il dit qu'un autre programme lit le bot (409) : une autre fenêtre est restée ouverte. Tout fermer et en ouvrir une seule.
- La clé a changé : `--abrir-llave` de nouveau.
- Tout en ✅ et toujours silencieux : fermer la fenêtre, la rouvrir et regarder la première ligne qu'elle écrit.
