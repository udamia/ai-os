---
name: configurar-whatsapp
description: Fait répondre le WhatsApp de l'activité avec les prix, les horaires et les mots de la fiche. D'abord les réponses prêtes, ensuite l'agent WhatsApp dans l'application, et le parcours complet avec l'API officielle de Meta et n8n, avec son scénario prêt à importer. S'utilise uniquement quand on tape la commande /configurar-whatsapp (dans Codex, $configurar-whatsapp). Parler de WhatsApp dans une conversation ne l'active pas ; pour rédiger ou changer des réponses, il y a la Skill whatsapp.
disable-model-invocation: true
---

# Votre WhatsApp répond

Tu avances à côté de la personne : une étape par message, avec des mots simples, et tu attends son « c'est fait » avant la suivante. Les noms des boutons peuvent varier un peu : dis-lui comment il s'appelle et où il se trouve.

**D'où vient tout le reste :** `contexto/ficha-del-negocio.md`. S'il manque des prix, des horaires ou des questions fréquentes, demande-les d'abord, un par un, et enregistre-les dans la fiche.

**À quoi il répond :** à ce qui est dans la fiche. Les réclamations, les urgences et tout le reste arrivent à la personne.

## Étape 1 · Les réponses prêtes

Si `whatsapp/mis-respuestas.md` a encore des [crochets], suis la Skill `whatsapp`, niveau 1, jusqu'à ce qu'elles soient collées dans l'application **WhatsApp Business** : accueil, message d'absence et réponses rapides. Avec ça, la personne répond déjà en quelques secondes.

Ensuite, dis-lui, en une ligne chacune, les deux façons de le faire répondre tout seul, et continue avec celle qu'elle choisit :

- **L'agent WhatsApp :** il vit dans l'application, avec son numéro actuel. Une demi-heure ou un peu plus.
- **Le parcours complet :** un numéro de l'activité connecté à l'API officielle, avec un scénario qui répond, la prévient sur Telegram et note chaque client. Un après-midi.

## Étape 2 · L'agent WhatsApp

C'est l'agent officiel de Meta (« Meta Business Agent »). Il répond dans l'application et la personne entre dans la conversation quand elle veut.

1. Sur le téléphone : **WhatsApp Business > Outils > Meta Business Agent** (il peut s'appeler agent IA ou IA pour les entreprises). Meta l'ouvre compte par compte : si le bouton n'est pas encore là, qu'elle mette l'application à jour et regarde de nouveau ; s'il n'apparaît toujours pas, elle passe par le parcours complet.
2. Qu'elle le touche, se connecte et associe son compte si on le lui demande. Sur cet écran, Meta montre ce que son offre comprend : vous le lisez ensemble avant de **Confirmer**. Offres et tarifs en vigueur : https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/
3. Pendant ce temps, écris `whatsapp/para-el-agente-de-meta.md` avec quatre blocs à copier et coller : **Connaissances** (prestations, prix marqués « fixe », horaires, secteur, moyens de paiement et les questions fréquentes), **Personnalité** (vouvoiement ou tutoiement et ton de `contexto/voz.md`), **Instructions** (« si ce n'est pas dans ces informations, dis que [prénom] le confirmera » ; « c'est [prénom] qui confirme les rendez-vous » ; « 4 lignes au maximum ») et **Quand me passer la conversation** (réclamations, remboursements, urgences, demandes de parler à une personne).
4. Qu'elle colle chaque bloc à sa place et pose cinq questions dans le test de l'application : un prix, un horaire, quelque chose qui n'est pas dans la fiche, une réclamation et « je veux parler à une personne ». Ajuste les textes jusqu'à ce que les cinq sortent bien.
5. Qu'elle l'active pour les nouveaux clients et éteigne le message d'absence : ainsi, l'agent répond à toute heure. Les premiers jours, qu'elle lise les conversations : ce qu'elle veut changer, tu le corriges dans le texte.

Informations officielles : https://faq.whatsapp.com/291930066973116

## Étape 3 · Le parcours complet

Le WhatsApp de l'activité se connecte à l'API officielle de Meta. Il répond de jour comme de nuit, même ordinateur éteint, car le scénario vit dans **n8n**, un outil en ligne. Au reste, la personne répond depuis Telegram : elle fait glisser le message, écrit, et son client le reçoit sur WhatsApp.

**Ce qu'elle va utiliser :**
- Un numéro pour l'activité qui n'est pas dans une application WhatsApp : une SIM à part est le plus pratique. Son numéro actuel reste tel quel sur son téléphone.
- Son application Meta. Si elle ne l'a pas, d'abord `/configurar-meta`.
- Un compte n8n : il y a un essai gratuit, puis un abonnement mensuel. Tarif en vigueur : https://n8n.io/pricing/
- Une carte enregistrée chez Meta. Chaque numéro a des réponses gratuites tous les mois ; les suivantes sont facturées selon le pays. Tarifs en vigueur : https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### 3a · Son bot d'alertes
Un bot rien que pour ça, différent de celui de `/configurar-telegram`. Dans Telegram, **@BotFather** > `/newbot` > nom « WhatsApp de [activité] » > identifiant qui finit par `bot`. Qu'elle ouvre la conversation du bot et touche **Démarrer**. La clé que lui donne BotFather se colle dans n8n (étape 3d).

Les alertes vont au numéro de sa conversation. Si elle a fait `/configurar-telegram`, il est déjà enregistré. Sinon, qu'elle écrive à **@userinfobot** et te donne le numéro qu'il répond (c'est un numéro d'utilisateur, pas une clé) : il va dans la fiche du scénario, comme `telegram_chat`.

### 3b · La fiche du scénario
Écris `whatsapp/flujos/mi-ficha.json` sous la même forme que `whatsapp/flujos/ficha-de-ejemplo.json` :
- Un sujet pour chaque chose qu'on demande (prix, horaires, secteur, rendez-vous, paiements et chaque question fréquente), avec le texte de `mis-respuestas.md`.
- Dans `palabras`, comme les gens l'écrivent : plusieurs par sujet, avec de courtes expressions (« combien coute », « quels jours ») plutôt que des mots isolés qui vont avec tout.
- Seulement les prix marqués « fixe » ; les autres, avec « à partir de ».
- `modo` : `"mirando"`.

Lance `python whatsapp/armar_flujo.py --revisar` et complète ce qu'il demande. Montre-lui trois réponses : « Est-ce que ça vous ressemble ? ».

### 3c · Construire
`python whatsapp/armar_flujo.py` crée `whatsapp/flujos/mi-flujo-n8n.json`.

### 3d · n8n
1. Qu'elle crée son compte sur **n8n.io** et entre dans son espace.
2. **Create workflow** > menu **⋯** en haut à droite > **Import from File** > `mi-flujo-n8n.json` (il est dans son dossier, dans `whatsapp/flujos`).
3. Exécuter **Essayer avec des exemples** et regarder ensemble, dans le bloc **Ce qui part**, ce qu'il répond à chaque message. Pour changer quelque chose : tu corriges `mi-ficha.json`, tu refais l'étape 3c et tu colles `mi-ficha-para-pegar.txt` dans le bloc **Ma fiche**.
4. Les clés se collent dans n8n, dans chaque bloc, sous **Credential > Create new credential** :
   - **Un WhatsApp arrive** (WhatsApp OAuth) : *Client ID* = App ID et *Client Secret* = App Secret. Ils sont dans son application Meta, **App settings > Basic**.
   - **Répondre sur WhatsApp** et **Envoyer ma réponse** (WhatsApp API) : *Access Token* = la clé permanente, et *Business Account ID*. Les deux viennent de `/configurar-meta`.
   - **Les blocs Telegram** : *Access Token* = la clé du bot de l'étape 3a.
5. Toucher **Publish** (ou **Activate**).

Les clés vont directement de Meta ou de BotFather à n8n. Si l'une d'elles apparaît dans la conversation, accompagne-la pour en générer une autre : ainsi, elle seule a celle qui marche.

### 3e · La première conversation
1. Qu'elle écrive depuis un autre téléphone au numéro de l'activité : « Bonjour, combien coûte… ? ». En **mode « mirando »**, rien ne part au client : elle reçoit sur Telegram le message et ce que l'assistant aurait répondu.
2. Qu'elle fasse glisser cette alerte et écrive une réponse : elle doit arriver sur l'autre téléphone.
3. Si le message n'arrive pas dans n8n, lance `python whatsapp/revisar_conexion.py --abrir` : dans une fenêtre à part, il vérifie la connexion avec Meta et la complète. Regarde aussi que l'application est publiée (`/configurar-meta`, étape 4).

### 3f · Le laisser répondre tout seul
Après quelques jours de lecture des alertes, quand elle te dit que les réponses lui plaisent : passe `modo` à `"solo"`, refais l'étape 3c et colle `mi-ficha-para-pegar.txt` dans le bloc **Ma fiche** > enregistrer et **Publish**.

Quand elle répond à quelqu'un depuis Telegram, l'assistant lui laisse cette conversation pendant quelques heures. Avec « continue, toi » en réponse à l'alerte, il reprend la main.

WhatsApp permet de répondre pendant les 24 heures qui suivent le dernier message de chaque client. Pour lui écrire plus tard, la personne le fait depuis son téléphone : l'alerte contient le lien.

### 3g · Ses clients, dans son dossier
Dans n8n, **Data tables > Clients WhatsApp > ⋯ > Download CSV**, puis `python whatsapp/traer_clientes.py <fichier>` : il ajoute chaque personne à `clientes-privado/seguimiento.csv`, et le lendemain matin `/manana` dit déjà à qui écrire.

### Faire aussi réfléchir Claude
Pour les questions auxquelles la fiche répond mais qui arrivent avec d'autres mots. Dans `mi-ficha.json`, `"usar_claude": true` ; refais l'étape 3c, importe le scénario et entre dans le bloc **Demander à Claude** une clé API avec un plafond de dépense (`apis/LEEME.md`). Ce que Claude écrit est vérifié avant de partir : si un chiffre n'est pas dans la fiche, le message arrive à la personne.

## Quand les prix changent
D'abord la fiche de l'activité, ensuite `mis-respuestas.md`, `para-el-agente-de-meta.md` et `mi-ficha.json` (ceux qu'elle utilise), et coller ce qu'il faut. Dis-lui quelles réponses ont changé.

## Toujours
- Le numéro se connecte par les voies officielles de Meta, celles de ce guide : il reste ainsi toujours en sécurité.
- Note dans `decisiones/registro.md` : « [date] · WhatsApp : [parcours] en marche ».
