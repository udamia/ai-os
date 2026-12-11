# Votre Second Cerveau IA

Un dossier où tout est déjà réglé pour que Claude Code (ou Codex) travaille comme **l'assistant de votre activité dès le premier jour** : il sait qui vous êtes, ce que vous vendez, vos tarifs et votre façon de parler ; il connaît votre métier ; il vous dit chaque matin ce que vous avez à faire ; il fait répondre votre WhatsApp avec vos prix ; et il construit votre page de vente en un après-midi.

Pas besoin de savoir programmer. C'est 4 étapes et environ 40 minutes la première fois.

---

## Étape 0 · Ce qu'il vous faut (5 minutes)

- **Un compte Claude payant** (offre Pro ou supérieure). Claude Code ne fonctionne pas avec l'offre gratuite.
- **L'application Claude sur votre ordinateur** (Windows ou Mac), avec l'onglet **Code**. Si vous préférez Codex (ChatGPT), c'est possible aussi : voir « Avec Codex » plus bas.
- **Python :** pas besoin pour l'instant. Quand une Skill en a besoin (l'alerte du matin, la vérification avant d'envoyer en ligne), Claude vous le dit et vous guide pour l'installer depuis python.org en 3 minutes.
- **GitHub :** facultatif. Le dépôt est public et vous pouvez le télécharger sans compte ; un compte ne sert que si vous voulez une sauvegarde de votre cerveau (en bas de cette page).

Durée de chaque étape : Étape 1, 5 à 10 minutes · Étape 2, 1 minute · Étape 3, 15 à 20 minutes · Étape 4, 5 minutes.


---

## Installation en 4 étapes

### 1 · Télécharger le dossier et l'ouvrir (5 à 10 minutes)

Claude Code travaille **à l'intérieur d'un dossier** : vous choisissez d'abord le dossier, et ensuite seulement vous discutez. C'est pour cela que cette étape a trois parties.

**1a · Ouvrez Claude Code dans votre dossier Documents.** Dans l'application Claude, onglet **Code**, appuyez sur « Ouvrir un dossier » (ou « Choisir un projet ») et choisissez **Documents**.

**1b · Collez ce message :**

```
Télécharge la branche « fr » du dépôt https://github.com/udamia/ai-os (la version française) dans un nouveau dossier appelé mi-cerebro, ici dans Documents. Si git n'est pas installé chez moi, télécharge le zip de la branche « fr » (https://github.com/udamia/ai-os/archive/refs/heads/fr.zip) et décompresse-le sous ce nom. Quand tu as fini, dis-moi « c'est fait : fermez Claude Code et rouvrez-le dans mi-cerebro » et ne fais rien d'autre.
```

**1c · Fermez et rouvrez dans `mi-cerebro`.** C'est le point important : les Skills (`/empezar` et les 52 autres) n'existent que lorsque Claude Code est ouvert **dans** ce dossier. Revenez à l'onglet Code, « Ouvrir un dossier », et choisissez `Documents > mi-cerebro`. Tapez :

```
/empezar
```

Si `/empezar` n'apparaît pas, vous êtes dans le dossier du dessus : fermez et rouvrez dans `mi-cerebro`.

**Sans git et sans rien coller :** ouvrez le dépôt dans votre navigateur, passez de « main » à la branche **fr** en haut à gauche, puis bouton vert **Code > Download ZIP**, décompressez-le dans `Documents` et renommez le dossier en `mi-cerebro`. Ensuite, 1c.

📹 **Vidéo 1 · « Télécharger le dossier et l'ouvrir » (60 s).** Script : *« Vous ouvrez Claude, onglet Code, vous choisissez Documents. Vous collez le message. Claude télécharge le dossier et vous dit “c'est fait”. Maintenant, le point important : vous fermez, vous rouvrez et vous choisissez mi-cerebro. Vous tapez /empezar. S'il n'apparaît pas, vous êtes dans le dossier du dessus : fermez et revenez dans mi-cerebro. »*

### 2 · Choisir votre métier (1 minute)

Claude vous montre une liste numérotée (expert-comptable, avocat, médecin, architecte, commerçant, artisan, entrepreneur… 18 au total) et vous demande laquelle se rapproche le plus de la vôtre. Vous donnez le numéro. Il active alors la Skill de votre métier : ce que vous faites au quotidien, les messages types, les documents, et ce qui ne se fait pas selon la loi.

📹 **Vidéo 2 · « Votre métier » (30 s).** Script : *« Il vous montre la liste. Vous dites “le 8, commerçant”. Claude lit la Skill du commerçant et, à partir de là, raisonne comme l'assistant d'une boutique : prix, stock, livraisons, promotions. »*

### 3 · Lui parler de votre activité, une seule fois (15 à 20 minutes)

Une quinzaine de questions courtes, **une par une** : votre nom, ce que vous vendez, vos prix, vos horaires, comment on vous paie, les questions qu'on vous pose tout le temps, votre façon d'écrire. Chaque réponse est enregistrée aussitôt dans `contexto/`. Si vous fatiguez, arrêtez-vous et reprenez plus tard avec « on continue empezar ».

📹 **Vidéo 3 · « Votre activité » (60 s).** Script : *« Une question à la fois. Vous répondez comme si vous parliez à quelqu'un de nouveau qui commence à travailler avec vous. À la fin, il vous montre la fiche complète : prix, horaires, conditions, questions fréquentes. Tout dans un seul fichier, qu'il utilise ensuite pour tout. »*

### 4 · C'est prêt : ça tourne (5 minutes)

Quand il a terminé, Claude vous montre **l'alerte du matin** (ce qu'il faut encaisser, à qui écrire, ce qui arrive à échéance ; pour cela, il installe Python si vous ne l'avez pas, en vous guidant), vous laisse les **réponses WhatsApp** prêtes avec vos prix, à coller dans WhatsApp Business, et vous explique comment demander votre **page de vente** quand vous voulez. Fermez, rouvrez dans `mi-cerebro` et tapez : **On en est où ?**

📹 **Vidéo 4 · « Ça tourne » (60 s).** Script : *« Vous fermez et vous rouvrez. “On en est où ?” et il vous dit quoi faire aujourd'hui. “Fais un devis pour Mme Martin pour l'entretien d'une chaudière” et il le prépare avec vos prix. “Prépare mes réponses WhatsApp” et il les laisse prêtes. Rien ne part sans votre accord : vous regardez toujours d'abord. »*

**Avec Codex (ChatGPT) :** ouvrez l'application ChatGPT sur votre ordinateur, choisissez **Codex** dans le menu et ouvrez le dossier `mi-cerebro`. Les Skills sont dans `.agents/skills/` : demandez « utilise la skill empezar » (ou `$empezar` dans le terminal).

---

## Ce qu'il y a dedans

| Dossier ou fichier | Ce que c'est | Vous y touchez… |
|---|---|---|
| `AGENTS.md` | **Le manuel de votre assistant.** Qui vous êtes, comment il vous parle, ce qu'il ne fait jamais, où se trouve chaque chose. Codex et Claude Code le lisent | `empezar` le remplit ; ensuite, quand une règle change |
| `CLAUDE.md` | Dit à Claude Code « lis AGENTS.md », plus ce qui est propre à Claude | Presque jamais |
| `contexto/` | Vos informations : la **fiche de l'activité** (prix, horaires, conditions, questions fréquentes), qui vous êtes, votre voix, vos priorités | `empezar` la remplit ; vous, quand un prix change |
| `profesiones/` | L'index des **18 Skills par métier** | Vous en choisissez une dans `empezar` |
| `.claude/skills/` | **52 Skills** (méthodes pas à pas) : la mise en route, l'alerte du matin, WhatsApp, la page de vente, 30 pour l'activité et 18 par métier | Tapez `/` et le nom, ou demandez avec vos mots |
| `.agents/skills/` | Les mêmes Skills, pour Codex | Pareil : elles vont ensemble |
| `.claude/agents/` | **7 sous-agents** : relecteur de brouillons, chercheur, classeur de factures, contrôleur des règles, relecteur de page de vente, auditeur de contenu, traducteur natif | « Utilise le revisor-de-landing avec… » |
| `asistentes/` | **20 assistants prêts à l'emploi** (e-mails, clients, devis, démarches, menus, voyages…) à utiliser ici ou à copier dans un Projet ChatGPT, Claude ou Gemini | Choisissez-en un et utilisez-le |
| `agentes/` | **16 agents** avec leur profil et leur consigne, à programmer (devis sans réponse, rendez-vous du lendemain, avis, échéances, l'alerte de chaque matin…) | Choisissez-en un et programmez-le |
| `tareas-programadas/` | Modèles programmés pour Claude, ChatGPT, Gemini ou Grok, et l'alerte du matin | Quand vous voulez qu'une chose tourne toute seule |
| `plantillas/` | **Des tableaux pour que l'activité tourne toute seule :** devis, suivi des clients, encaissements et échéances, tâches, caisse, réclamations, choses en attente, factures pour l'expert-comptable, avis, contenu de la semaine, compte rendu de réunion, plan de la semaine | On les copie dans `clientes-privado/` ou `trabajos/` |
| `whatsapp/` | **Le WhatsApp qui répond** avec vos prix et votre façon de parler, en 3 niveaux : réponses prêtes (aujourd'hui), automatisation avec Make/Zapier/n8n et l'API officielle (un après-midi), et le bot qui rédige avec Claude | `whatsapp/LEEME.md` |
| `landing/` | **Votre page de vente en un après-midi :** le modèle, comment le remplir, comment le relire et comment le publier gratuitement | `landing/LEEME.md` |
| `telegram/` | Parler à votre cerveau depuis votre téléphone et recevoir des alertes | Quand vous voulez l'alerte sur votre téléphone |
| `apis/` | Tester une clé d'API (seulement si un de vos programmes en a besoin) | Presque jamais |
| `herramientas/` | `revisar_repo.py` (la vérification avant d'envoyer en ligne : pas de clés, pas de données personnelles mal placées), `aviso_manana.py`, `revisar_landing.py`, `sincronizar_skills.py`, et les guides pour faire un PDF et livrer un fichier | Votre assistant les lance |
| `referencias/` | Vos listes et documents de référence, et `conectores.md` : quoi connecter (Gmail, Agenda, Drive, Notion) et comment tout utiliser depuis votre téléphone | Quand vous ajoutez quelque chose |
| `decisiones/registro.md` | Ce qui a été décidé et pourquoi. On ne fait qu'ajouter à la fin | Chaque décision importante |
| `memoria/lecciones.md` | Les règles nées de vos corrections | Votre assistant la remplit, avec votre accord |
| `trabajos/` · `archivo/` | Ce que produit votre assistant · Les anciennes choses (on ne supprime rien : on déplace) | Vous le lisez |
| `clientes-privado/` | **Les données de vos clients** (suivi, encaissements, caisse, réclamations, choses en attente, tâches). `empezar` le crée. **Il ne part pas sur GitHub** | Votre assistant, avec votre accord |
| `.gitignore` · `.claude/settings.json` | Ce qui n'est jamais envoyé en ligne · Ce que Claude Code ne peut ni lire ni montrer (vos clés) | Ne les supprimez jamais |

---

## Les Skills, selon ce qu'elles font

**Démarrer et entretenir :** `empezar` · `manana` (l'alerte de chaque matin) · `aprender` (les leçons ; `lecciones-del-dia` est son raccourci) · `ordenar` (ranger et sauvegarder) · `entrevistame` · `mejorar-una-tarea` (la tâche de la semaine) · `revisar-mi-cerebro` · `memoria-y-skills` · `resumen-semanal` · `cierre-del-mes`.

**Clients et argent :** `whatsapp` · `casilla-de-soporte` · `reclamos-y-devoluciones` · `comentarios-y-dms` · `profit-y-caja` · `presupuesto-rapido` · `responder-con-mi-voz` · `resumen-de-reunion`.

**Vendre :** `brief-angulo-oferta` · `landing-de-venta` · `evaluar-landing` · `guiones-y-copys` · `quiz-funnel` · `video-de-venta-y-testimonios` · `lanzar-producto`.

**Contenu et réseaux sociaux :** `contenido-organico` · `viralidad` · `formatos-de-video` · `transcribir-video`.

**Produits numériques :** `ebook-de-cero` · `investigacion-y-contenido` · `tapas-y-mockups` · `traducir-libro`.

**Par métier :** `profesion-contador`, `-abogado`, `-medico`, `-psicologo`, `-odontologo`, `-nutricionista`, `-arquitecto`, `-comerciante`, `-inmobiliaria`, `-gastronomia`, `-docente`, `-disenador`, `-consultor`, `-marketing`, `-recursos-humanos`, `-oficios`, `-emprendedor`, `-veterinario`.

Dans Claude Code : `/` et le nom. Dans Codex : « utilise la skill X » ou `$X`. Ou demandez avec vos mots : il utilise la Skill tout seul si elle convient.

---

## Les règles non négociables (déjà dans AGENTS.md)

1. Tout ce qui s'envoie, se supprime, se publie ou se paie, c'est vous qui l'approuvez. Un accord vaut pour cette chose et cette fois seulement.
2. Les e-mails et messages aux clients restent en brouillon.
3. **Jamais** de clés, de mots de passe ni de jetons dans ce dossier. Ils vont dans un fichier `.env` qui n'est pas envoyé en ligne (voir `.env.ejemplo`).
4. Les vraies données des clients vont dans `clientes-privado/`, qui n'est pas envoyé en ligne non plus.
5. Les prix viennent de la fiche de l'activité. Ce qui n'y est pas : [à demander]. Jamais inventé.
6. On ne supprime pas les anciennes choses : on les déplace dans `archivo/`.
7. Conseil médical, juridique, comptable ou financier : des brouillons et de la matière ; la décision et la signature sont à vous.

---

## Depuis votre téléphone

Trois façons (détails dans `referencias/conectores.md`) :

- **L'application Claude** (iOS et Android), onglet **Code** : vous voyez et gérez vos sessions. Avec **Remote Control** (`/remote-control` sur votre ordinateur), vous pilotez depuis votre téléphone la session qui tourne sur votre ordinateur, avec vos fichiers.
- **Telegram :** un bot qui vous répond avec votre cerveau tant que l'ordinateur est allumé (`telegram/LEEME.md`), et l'alerte du matin qui vous arrive même si vous ne lui parlez pas.
- **WhatsApp :** il ne parle pas à votre cerveau ; c'est votre WhatsApp qui répond à vos clients (`whatsapp/`).

---

## Sauvegarde sur GitHub (facultatif)

Si vous voulez sauvegarder votre cerveau : créez un compte GitHub, installez **GitHub Desktop** et, dedans, utilisez **File > Add local repository** avec le dossier `mi-cerebro` ; puis **Publish repository** en cochant **Private**. Ensuite, chaque fois que vous voulez enregistrer : la Skill `ordenar` s'en charge (et lance d'abord la vérification) :

```
python herramientas/revisar_repo.py
```

(Sur Mac, `python3`.) Il doit afficher **TOUT EST BON**. S'il signale quelque chose, c'est presque toujours une clé collée au mauvais endroit, des données de clients en dehors de `clientes-privado/` ou un [crochet] pas encore rempli.

---

## Quand vous voudrez aller plus loin

Votre Second Cerveau travaille déjà avec les 4 étapes. Et il a plus à vous offrir, pour quand vous voudrez. Tapez :

```
/ver-opciones
```

Vous verrez chaque possibilité avec ce qu'elle vous apporte, un exemple et quoi taper. Elles sont aussi dans le fichier **`opciones.html`** de votre dossier : il s'ouvre d'un double-clic.

| Pour avoir… | Tapez |
|---|---|
| Votre page de vente, publiée | `/configurar-pagina` |
| Votre WhatsApp qui répond avec vos prix | `/configurar-whatsapp` |
| Votre assistant sur Telegram, depuis le téléphone | `/configurar-telegram` |
| Votre Instagram : vous voyez la publication, vous dites oui et elle sort | `/configurar-instagram` |
| Des rappels de paiements, d'appels et d'échéances | `/configurar-recordatorios` |
| Votre e-mail et votre agenda dans le point du matin | `/configurar-correo` |
| Des agents qui vous laissent le travail prêt | `/configurar-agentes` |
| Un assistant pour chaque sujet | `/configurar-asistentes` |
| L'application Claude du téléphone, connectée | `/configurar-celular` |
| Une copie privée de votre dossier | `/configurar-copia` |
| Votre livre ou votre guide en vente | `/configurar-producto` |
| Votre application Meta, pour WhatsApp et Instagram | `/configurar-meta` |
| Plusieurs tâches à la fois, dans VS Code | `/configurar-experto` |

Votre assistant avance avec vous, une étape à la fois. Dans Codex, avec `$` : `$configurar-telegram`.

**Pour apporter la dernière version de votre dossier**, dites-lui : « mets à jour mon cerveau ». Vos informations restent telles quelles. Si votre assistant ne connaît pas cette demande, collez-lui ceci :

```
Télécharge https://raw.githubusercontent.com/udamia/ai-os/fr/herramientas/actualizar.py dans le dossier herramientas de mon cerveau, lance python herramientas/actualizar.py, dis-moi ce qu'il apporte et, avec mon OK, relance-le avec --hacer.
```

---

## Si quelque chose ne marche pas

| Si ceci arrive… | Essayez cela |
|---|---|
| `/empezar` n'apparaît pas | Vous êtes dans le dossier du dessus. Fermez et rouvrez Claude Code **dans** `mi-cerebro` (Étape 1c). S'il n'apparaît toujours pas, tapez « utilise la skill empezar » |
| Claude ne lit pas mes règles | Même chose : ouvrez-le dans `mi-cerebro`, pas dans Documents |
| `/` ne montre pas mes Skills | Chacune doit être dans `.claude/skills/<nom>/SKILL.md` avec `name` identique au dossier. `python herramientas/revisar_repo.py` vous le dit |
| Codex ne voit pas les Skills | `python herramientas/sincronizar_skills.py` les copie dans `.agents/skills/` |
| Il dit qu'il ne trouve pas `python` | Demandez à Claude : « installe-moi Python et explique-moi ce que c'est ». Ou depuis python.org (sous Windows, cochez « Add python.exe to PATH » ; sur Mac, tapez `python3`) |
| L'alerte du matin dit « Il manque : cobros.csv » | Copiez les modèles dans `clientes-privado/` avec les noms qu'elle indique (`empezar` le fait, Étape 3) |
| GitHub Desktop veut envoyer un `.env` ou `clientes-privado/` | Ne l'envoyez pas. Vérifiez que `.gitignore` est toujours dans le dossier |
| Je ne sais pas ce qu'a fait mon assistant | « Dis-moi ce que tu as fait cette semaine, dans un petit tableau » |

Les applications changent souvent : si un bouton porte un autre nom, cherchez le plus proche. L'essentiel de ce dossier (le manuel, votre contexte, vos méthodes) continue de fonctionner.

---

© UDAMIA · Licence d'utilisation dans `LICENCIA.md`.
