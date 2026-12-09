# API : votre assistant utilise Claude, ChatGPT ou Gemini depuis un programme

Ce dossier sert quand **un de vos programmes** a besoin de l'IA sans que vous soyez dans la conversation (chapitre 17 du livre). Pour discuter, utiliser Claude Code ou programmer des tâches, **vous n'en avez pas besoin** : votre abonnement suffit.

## Ce qu'il y a dedans

| Fichier | Ce qu'il fait |
|---|---|
| `probar_api.py` | Enregistre votre clé dans le `.env` sans l'afficher et la teste avec une toute petite demande. Fonctionne pour Claude, OpenAI et Gemini |
| `resumir_y_avisar.py` | L'exercice de bout en bout : résume un fichier de `trabajos/` avec Claude via l'API et vous l'envoie sur Telegram |

Les deux n'utilisent que ce qui est fourni avec Python : rien à installer. Sur Mac, tapez `python3` au lieu de `python`.

## Le pas à pas en bref

1. **Choisissez une seule entreprise,** celle que vous utilisez déjà.
2. **Créez la clé** avec un nom qui dit à quoi elle sert, et avec une date d'expiration :
   - Claude : **platform.claude.com > API keys > Create key**, et choisissez un **Workspace** pour la clé : celui de votre programme ou **Default**. Une clé sans espace de travail ne fonctionne pas seule (si vous en avez déjà une comme ça, remplissez `ANTHROPIC_WORKSPACE_ID` dans le `.env`).
   - OpenAI : **platform.openai.com > API keys > Create new secret key** (autorisations **Restricted** si vous savez ce qu'elle utilise).
   - Gemini : **aistudio.google.com > API keys > Create API key**, puis **Add restrictions > Restrict to Gemini API only**.
   Elle ne s'affiche **qu'une seule fois** : copiez-la tout de suite.
3. **Fixez une limite de dépense avant de l'utiliser :**
   - Claude : **Spend limits > Monthly spend limit > Set limit** (mieux : un **Workspace** à part avec sa propre limite, et la clé créée dans cet espace).
   - OpenAI : **Limits > Spend > Edit spend limit** et activez **Enforce a hard limit**. Au premier achat, désactivez **Use auto-reload**.
   - Gemini : **Spend > Monthly spend cap > Edit spend cap**.
   Chargez le crédit minimum et laissez la recharge automatique désactivée au début.
4. **Enregistrez-la** depuis le dossier principal :
   ```
   python apis/probar_api.py --configurar claude
   ```
   (ou `openai`, ou `gemini`). Il vous la demande sans l'afficher et l'enregistre dans le `.env`.
5. **Testez-la :**
   ```
   python apis/probar_api.py --ver claude
   python apis/probar_api.py claude "Dis-moi en une phrase ce qu'est une API"
   ```
6. **Contrôlez la dépense** sur la page **Usage** de la console de cette entreprise.
7. **L'exercice de bout en bout** (il a aussi besoin du bot d'alertes : `python telegram/avisar.py --configurar`) :
   ```
   python apis/resumir_y_avisar.py --ver trabajos/lunes.md
   python apis/resumir_y_avisar.py trabajos/lunes.md
   ```
8. **Avant chaque push :** `python herramientas/revisar_repo.py` doit afficher TOUT EST BON.

## Les règles d'une clé

- **Jamais** dans une conversation (pas même celle de Claude Code), sur GitHub, dans AGENTS.md, CLAUDE.md ou dans un message.
- **Seulement dans le `.env`** de ce dossier, qui n'est pas envoyé en ligne. Pas en variable pour tout l'ordinateur : ainsi, Claude Code continue d'utiliser votre abonnement.
- **Une clé par usage,** avec une limite de dépense et une date d'expiration.
- **Changez-la** tous les 3 mois : créez la nouvelle, remplacez-la dans le `.env`, testez-la, et seulement ensuite supprimez l'ancienne.

## Si une clé a fuité

1. Désactivez-la ou supprimez-la tout de suite depuis la console (Claude : **Disable** ou **Delete** ; OpenAI : la corbeille ; Google : désactivez-la dans la console Google Cloud).
2. Créez-en une autre et enregistrez-la avec `--configurar`.
3. Contrôlez la dépense des derniers jours.
4. Cherchez où elle s'est retrouvée. Si c'était sur GitHub, supprimer le fichier ne suffit pas : elle reste dans l'historique. La clé passe en premier.
5. Notez-le dans `decisiones/registro.md`.

## Connecter une nouvelle API

Demandez-le à votre assistant comme ceci :

```
Je veux connecter mon cerveau à l'API de [nom de l'application] pour [ce que vous voulez qu'elle fasse]. Lis d'abord la documentation officielle et explique-moi avec des mots simples quelles autorisations elle demande, combien elle coûte, quelles limites elle a et comment la désactiver. Ensuite, propose-moi le plan et attends mon accord. Règles : le programme va dans apis/, il lit la clé dans le .env avec le nom que tu m'indiques (ne me la demande pas et ne lis pas le .env), en lecture seule si cela suffit, avec une option --ver qui montre ce qu'il ferait sans le faire, et rien ne s'envoie, ne se supprime ni ne se paie sans mon accord. Avant le commit, lance herramientas/revisar_repo.py.
```

**Google (Gmail, Agenda, Drive) :** le **connecteur** de votre IA est presque toujours le meilleur choix. Si un programme à vous a besoin de l'API Google, les fichiers `credentials.json` et `token.json` sont des clés : le `.gitignore` les tient déjà à l'écart de GitHub.
