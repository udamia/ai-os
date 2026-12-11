# Telegram : parler à votre cerveau depuis votre téléphone

Pour le faire avec votre assistant à vos côtés, une étape à la fois, tapez `/configurar-telegram`.

Il y a deux façons. Commencez par la première.

| | Pour quoi faire | Ce qu'il faut |
|---|---|---|
| **1 · Le canal Claude Code** | Vous écrivez au bot et votre cerveau répond, avec vos fichiers et vos règles | Un abonnement Claude payant, Claude Code ouvert avec le canal et l'ordinateur allumé |
| **2 · L'alerte** (`avisar.py`) | Une tâche programmée vous envoie un message quand elle a fini : « Résumé prêt » | Python sur votre ordinateur et **un autre bot**, réservé aux alertes, avec son jeton dans votre `.env` |

---

## 1 · Le canal Claude Code (en phase de test)

**Étape 1 · Créez le bot.** Dans Telegram, cherchez **@BotFather** (avec la coche bleue), tapez `/newbot`, choisissez un nom et un identifiant qui se termine par `bot`. Il vous donne un **jeton** (token) : quiconque l'a contrôle votre bot. Ne le collez dans aucune conversation ni dans ce dépôt.

**Étape 2 · Installez le canal.** Il vous faut Bun (demandez à Claude Code : « Installe Bun sur mon ordinateur et explique-moi ce que c'est »). Ensuite, dans Claude Code :

```
/plugin install telegram@claude-plugins-official
```

S'il affiche « Run /reload-plugins to apply », tapez `/reload-plugins`.

**Étape 3 · Donnez-lui le jeton.**

```
/telegram:configure <votre-jeton>
```

Le jeton est enregistré sur votre ordinateur, en dehors de ce dossier.

**Étape 4 · Ouvrez Claude Code avec le canal.** Quittez avec `/exit` puis, dans le terminal, dans votre dossier :

```
claude --channels plugin:telegram@claude-plugins-official
```

**Étape 5 · Associez votre Telegram.** Écrivez n'importe quoi à votre bot. Il répond avec un code. Dans Claude Code :

```
/telegram:access pair <code>
```

**Étape 6 · Fermez la porte.** Pour qu'il ne réponde qu'à vous :

```
/telegram:access policy allowlist
```

**À savoir :**

- Les messages n'arrivent **que tant que cette session est ouverte** et que l'ordinateur est allumé.
- Les personnes sur la liste autorisée peuvent accepter ou refuser des autorisations : vous seul (ou quelqu'un en qui vous avez toute confiance).
- Si le bot ne répond pas, vous avez oublié de l'ouvrir avec `--channels`.
- Si le jeton a fuité : dans @BotFather, `/token` vous en donne un nouveau et l'ancien cesse de fonctionner.

---

## 2 · L'alerte sur votre téléphone (`avisar.py`)

Elle permet à une tâche qui tourne sur votre ordinateur de vous prévenir quand elle a fini.

1. **Créez un nouveau bot réservé aux alertes** avec @BotFather (comme à l'étape 1 ci-dessus). Si vous utilisez le même bot que le canal, Telegram ne laisse pas les deux le lire en même temps.
2. **Ouvrez le terminal vous-même** (ne le demandez pas à Claude Code : ainsi, le jeton ne passe jamais par une conversation), entrez dans votre dossier avec `cd` et tapez :

```
python telegram/avisar.py --configurar
```

   (Sur Mac, `python3`.) Collez le jeton quand il vous le demande (il reste caché pendant que vous le collez), écrivez « bonjour » au nouveau bot depuis Telegram et appuyez sur Entrée. Le programme enregistre le jeton et le numéro de votre conversation dans le fichier `.env`, qui n'est pas envoyé sur GitHub.
3. Testez sans rien envoyer : `python telegram/avisar.py --ver "Bonjour, je suis votre cerveau"`.
4. Envoyez pour de vrai : `python telegram/avisar.py "Bonjour, je suis votre cerveau"`.

S'il dit qu'il ne trouve pas Python, installez-le depuis python.org (sous Windows, cochez « Add python.exe to PATH »).

**L'alerte du matin** l'utilise déjà : `python herramientas/aviso_manana.py --telegram` envoie les chiffres du jour (sans noms de clients) une fois ce bot réglé.

Dans une tâche programmée, ajoutez à la fin de la consigne : « Quand tu as fini, lance `python telegram/avisar.py "<résumé en une ligne>"` ».

**Ce qui ne passe jamais par Telegram :** les clés, les mots de passe, les données de clients. L'alerte dit « c'est fait, c'est dans trabajos/ », pas le contenu.
