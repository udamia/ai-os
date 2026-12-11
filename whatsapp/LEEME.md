# Un WhatsApp qui répond avec vos prix, vos horaires et votre façon de parler

Pour le faire avec votre assistant à vos côtés, une étape à la fois, tapez `/configurar-whatsapp` : il apporte le scénario prêt à importer.

Trois niveaux. Commencez par le niveau 1 : il prend une demi-heure et règle 80 % des messages répétitifs. Les niveaux 2 et 3, c'est pour quand le volume le justifie.

| Niveau | Ce qu'il fait | Ce qu'il faut | Combien de temps |
|---|---|---|---|
| **1 · Réponses prêtes** | WhatsApp Business salue tout seul, prévient quand vous êtes absent, et vous répondez avec des raccourcis (`/precios`, `/turno`) que votre assistant a rédigés à partir de la fiche de votre activité | L'application **WhatsApp Business** (gratuite) et votre fiche de l'activité complète | 30 minutes |
| **2 · Une vraie automatisation** | Un scénario qui reçoit chaque message, ne répond tout seul qu'aux questions fréquentes, vous passe le reste et enregistre le client dans votre tableau | L'**API officielle de WhatsApp** (Meta) et un outil sans code (Make, Zapier ou n8n) | Un après-midi, plus la validation de Meta |
| **3 · Celui qui réfléchit** | Le scénario du niveau 2, mais c'est Claude qui rédige les réponses à partir de la fiche de votre activité, dans les limites que vous fixez | Tout le niveau 2 plus une clé d'API Claude (`apis/`) | Un autre après-midi |

**Votre règle fixe, aux trois niveaux :** le bot ne répond qu'à ce qui figure dans `contexto/ficha-del-negocio.md`. Les prix, les réclamations, les urgences et tout ce qui n'y est pas vont à une personne. Il n'invente jamais, ne promet jamais, ne demande jamais de données de carte bancaire.

---

## Niveau 1 · Réponses prêtes (aujourd'hui)

### Ce que l'assistant vous prépare

Demandez-lui : **« Prépare mes réponses WhatsApp »** (Skill `whatsapp`). Il vous laisse `whatsapp/mis-respuestas.md` avec, dans votre ton et avec vos informations :

- le **message d'accueil** (il ne part que la première fois que quelqu'un écrit),
- le **message d'absence** (en dehors de vos horaires),
- entre **10 et 20 réponses rapides** avec leur raccourci : `/precios`, `/horarios`, `/ubicacion`, `/turno`, `/pago`, `/presupuesto`, `/gracias`, `/seguimiento`, et ceux de vos questions fréquentes,
- la **réponse pour ce qu'il ne sait pas** (« Je vous le confirme très vite »), et
- le **texte du profil** (description, horaires, adresse, site web).

Vous pouvez renommer les raccourcis en français (`/prix`, `/horaires`, `/rdv`…) : ils ne servent qu'à vous, pour les taper dans la conversation.

### Comment les coller dans WhatsApp Business

Les menus changent un peu entre Android et iPhone ; si un nom ne correspond pas, cherchez le plus proche.

1. **Installez WhatsApp Business** (c'est une application à part ; vous pouvez l'utiliser avec votre numéro actuel ou un nouveau). À l'ouverture, remplissez le profil avec le texte de `mis-respuestas.md`.
2. Appuyez sur les **trois points** (Android) ou sur **Réglages** (iPhone) > **Outils pour les professionnels**.
3. **Message d'accueil :** activez « Envoyer un message d'accueil », collez le texte, choisissez « Tout le monde » ou « Nouveaux contacts ».
4. **Message d'absence :** activez « Envoyer un message d'absence », collez le texte et choisissez **Horaires personnalisés** avec les horaires de votre fiche de l'activité.
5. **Réponses rapides :** appuyez sur **+**, collez le texte, définissez le raccourci (sans la barre : `precios`) et enregistrez. Recommencez pour chacune. Dans la conversation, vous tapez `/` et elles apparaissent.
6. **Étiquettes** (facultatif, très utile) : créez « Nouveau », « Devis envoyé », « À encaisser », « Client ». Elles reflètent `clientes-privado/seguimiento.csv`.
7. **Catalogue** (si vous vendez des produits ou des prestations à prix fixe) : **Outils pour les professionnels > Catalogue**. Ajoutez seulement ce que la fiche de l'activité indique comme « fixe ».

📹 **Vidéo 1 · « Vos réponses WhatsApp en 10 minutes »** (60 s) : un enregistrement de l'écran du téléphone qui colle l'accueil, le message d'absence et trois réponses rapides. *[à venir]*

### Ce que vous faites de ce qui arrive

Chaque matin (Skill `manana`), vous regardez WhatsApp : ce que vous avez réglé avec un raccourci est fait ; ce qui demande un devis s'ajoute dans `seguimiento.csv` (« ajoute [nom], a demandé un devis pour X ») ; une réclamation se traite à la main, avec calme, le jour même (`plantillas/resenas.md` donne le ton).

---

## Niveau 2 · Une vraie automatisation, sans programmer

### Avant de commencer : ce qu'est l'API officielle et ce qu'elle coûte

- L'application WhatsApp Business **ne se connecte à rien d'extérieur.** Pour qu'un scénario lise des messages et y réponde, il faut la **WhatsApp Business Platform** (l'API de Meta, aussi appelée Cloud API). Elle s'active gratuitement sur **developers.facebook.com** avec votre compte Meta et un numéro de téléphone qui n'est **pas** utilisé sur WhatsApp (ou vous migrez le vôtre, et vous perdez l'application du téléphone pour ce numéro).
- **Coûts (vérifiés sur la page officielle des tarifs de Meta le 30/11/2026) :** les messages que le client vous envoie sont gratuits. Dans les 24 heures qui suivent son dernier message, vos réponses sont des messages de « service » : chaque numéro a **1 000 messages de service gratuits par mois** ; à partir du **1er octobre 2026**, ceux qui dépassent cette limite sont facturés. Les messages que vous lancez (rappels, promotions) sont toujours facturés, au message, selon le pays ; ils demandent un **modèle approuvé** par Meta et une carte enregistrée. Pour une petite activité qui ne fait que répondre, on reste presque toujours dans la partie gratuite. Vérifiez le tarif de votre pays dans la section « Rate cards » de cette page avant de décider.
- **N'utilisez pas** de connexions « non officielles » par QR code qui promettent d'éviter l'API : Meta bloque les numéros pour ça.

### Les trois outils sans code

| Outil | Points forts | Points faibles | Pour qui |
|---|---|---|---|
| **Make** | Il a le module WhatsApp Business Cloud tout prêt ; visuel ; offre gratuite pour essayer | On paie à l'opération quand ça grandit | La plupart des gens : commencez ici |
| **Zapier** | Le plus rapide à mettre en place ; des milliers d'applications | Le plus cher quand ça grandit ; WhatsApp passe par des « Webhooks » sur les offres payantes | Si vous l'utilisez déjà |
| **n8n** | Le moins cher avec du volume ; peut être installé sur votre propre serveur | Demande un peu plus d'aisance ; le module WhatsApp est officiel | Si quelqu'un peut vous l'installer ou si vous payez déjà n8n cloud |

Autre solution, encore plus simple : une **plateforme de boîte de réception partagée** (il en existe plusieurs ; cherchez « boîte de réception WhatsApp pour petites entreprises » en France). Elles vous donnent le numéro connecté, les réponses automatiques et les étiquettes pour un abonnement mensuel, sans toucher à Make. Vous perdez en souplesse et vous payez chaque mois, mais vous ne construisez rien.

### Le scénario que vous construisez (le même dans les trois)

Il est détaillé pas à pas dans `flujos/flujo-faq.md`. En bref :

1. **Déclencheur :** un message arrive sur le numéro (webhook de l'API WhatsApp Cloud).
2. **Filtre :** si c'est un client connu avec une conversation ouverte, on continue ; s'il écrit pour la première fois, il envoie l'accueil.
3. **Classer :** la question correspond-elle à une des questions fréquentes ? (par mots-clés : « prix », « horaires », « où », « rendez-vous », « paiement »). Si oui, il répond avec le texte de `mis-respuestas.md`.
4. **Si ça ne correspond pas :** il répond « Je vous le confirme très vite » et **vous prévient** (Telegram, e-mail ou une ligne dans votre tableau) avec le message du client.
5. **Enregistrer :** chaque nouvelle conversation ajoute une ligne à votre tableau de suivi (Google Sheets ou le CSV).
6. **Jamais :** encaisser, promettre des délais, donner des prix absents de la fiche de l'activité, répondre aux réclamations.

📹 **Vidéo 2 · « Le scénario dans Make, de bout en bout »** (60 s, accéléré) : créer le scénario, le webhook WhatsApp, le filtre par mots-clés, la réponse et la notification. *[à venir]*

### Ce que vous demandez à l'assistant

- « Prépare la fiche du scénario WhatsApp » → `flujos/ficha-del-flujo.md` avec les mots-clés de chaque question fréquente, le texte de chaque réponse et la règle de transfert, tirés de votre fiche de l'activité.
- « Guide-moi pour activer l'API WhatsApp » → il vous accompagne pas à pas sur developers.facebook.com **sans que vous colliez de jeton dans la conversation** : les jetons vont dans Make/n8n, jamais dans ce dossier.

---

## Niveau 3 · Celui qui réfléchit (des réponses rédigées par Claude)

Comme le niveau 2, mais à l'étape 3, au lieu des mots-clés, le message du client part vers Claude via l'API avec le **prompt du bot** (`flujos/prompt-del-bot.md`), qui contient votre fiche de l'activité et les règles dures. Claude renvoie la réponse ou le mot `DERIVAR` (transférer), et le scénario agit en conséquence.

- Clé d'API : créez-la avec une limite de dépense et enregistrez-la **dans Make/n8n**, pas dans ce dossier (`apis/LEEME.md` explique comment la créer et fixer une limite).
- Coût : une réponse courte coûte une fraction de centime. Avec 300 messages par mois, à peine plus qu'un café.
- **D'abord en mode fantôme :** une semaine pendant laquelle Claude rédige la réponse mais le scénario **vous l'envoie à vous** au lieu du client. Vous en lisez 20 ou 30, vous corrigez le prompt, et seulement ensuite vous le laissez répondre.
- Ce que le bot ne fait jamais, même si le client insiste : donner des prix hors de la fiche de l'activité, confirmer des rendez-vous (c'est vous ou votre agenda qui le faites), parler de santé, d'argent ou de questions juridiques au-delà de « nous verrons cela lors du rendez-vous ».

📹 **Vidéo 3 · « Une semaine en mode fantôme, puis tout seul »** (45 s) : comment lire ce que le bot aurait répondu et comment corriger le prompt. *[à venir]*

---

## Les questions qui reviennent toujours

- **Est-ce que je perds mon WhatsApp personnel ?** Non. WhatsApp Business peut aller sur le même téléphone avec un autre numéro, ou avec votre numéro actuel (et le personnel passe sur un autre). Pour l'API (niveau 2), mieux vaut un numéro réservé à l'activité.
- **Et si le client écrit quelque chose de bizarre ?** Le bot dit « Je vous le confirme très vite » et vous prévient. Mieux vaut une réponse courte et vraie qu'une réponse inventée.
- **Est-ce que je peux envoyer des promotions ?** Oui, avec des modèles approuvés par Meta et en payant au message, seulement aux personnes qui ont accepté de les recevoir (c'est aussi ce que demande le RGPD). Faites-le avec mesure : les blocages font baisser la note de qualité du numéro.
- **Et les données des clients ?** Elles restent dans WhatsApp et dans votre tableau. Ne les copiez pas dans ce dossier en dehors de `clientes-privado/`.
