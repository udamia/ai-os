# Le scénario WhatsApp qui répond aux questions fréquentes

Il fonctionne pour Make, Zapier ou n8n : le nom des blocs change, la logique reste la même. Avant de le construire, demandez à l'assistant « prépare la fiche du scénario » pour avoir `ficha-del-flujo.md` avec vos textes et vos mots-clés.

## Ce qu'il vous faut d'abord

1. **Un compte Meta for Developers** (developers.facebook.com) avec votre compte Facebook ou Meta Business.
2. **Une application** de type « Business » avec le produit **WhatsApp** ajouté. Vous y verrez : le **numéro de test** (il permet de tout construire gratuitement), l'**identifiant de votre numéro de téléphone**, le **jeton** (d'abord un temporaire ; ensuite un permanent, créé depuis un « utilisateur système » dans Meta Business Suite) et l'écran **Webhooks**.
3. **Votre vrai numéro** vérifié dans cette application (une fois que le scénario marche avec le numéro de test).
4. Un compte **Make** (ou Zapier ou n8n).
5. Un **tableau** de suivi (Google Sheets) ou le CSV de `clientes-privado/`.

**Règle :** le jeton et l'identifiant du téléphone se collent **dans Make/n8n**, dans la connexion. Jamais dans une conversation avec votre assistant ni dans ce dossier.

## Les blocs, dans l'ordre

### 1 · Déclencheur : « un message est arrivé »

- **Make :** module *WhatsApp Business Cloud > Watch Events* (il crée le webhook). Copiez l'adresse qu'il vous donne et collez-la dans Meta > WhatsApp > Configuration > Webhooks, avec le « verify token » que Make vous montre. Cochez le champ `messages`.
- **n8n :** nœud *WhatsApp Trigger* (même procédure).
- **Zapier :** *Webhooks by Zapier > Catch Hook* et vous collez l'adresse dans Meta.

Testez en vous envoyant un message depuis votre téléphone vers le numéro de test : il doit apparaître dans le scénario avec le texte et le numéro de l'expéditeur.

### 2 · Filtre : est-ce un message texte d'une personne ?

Ne laissez passer que `type = text`. Les accusés de réception et les statuts arrivent aussi par le webhook et n'ont pas besoin de réponse. Si c'est un audio ou une image : répondez avec `/nose` (« Je lis ça très vite ») et prévenez-vous.

### 3 · Est-ce la première fois qu'il écrit ?

Cherchez le numéro dans votre tableau (*Google Sheets > Search rows*). S'il n'y est pas :
- envoyez le **message d'accueil** de `mis-respuestas.md`,
- ajoutez la ligne dans le tableau (`cliente` = son nom de profil, `ultimo_contacto` = aujourd'hui, `estado` = abierto, `notas` = premier message).

### 4 · Classer par mots-clés (un « Router » dans Make, un « Switch » dans n8n, des « Paths » dans Zapier)

Une branche par question fréquente. Chaque branche a sa liste de mots (en minuscules et sans accents, pour que le scénario compare ainsi) :

| Branche | Si le texte contient… | Répond avec |
|---|---|---|
| prix | prix, combien, cout, tarif, devis | `/precios` |
| horaires | horaire, heure, ouvert, ferme, quand | `/horarios` |
| adresse | ou, adresse, situe, comment venir, acces | `/ubicacion` |
| rendez-vous | rendez-vous, rdv, reserver, reservation, creneau, visite | `/turno` |
| paiement | paiement, payer, virement, carte, cb, plusieurs fois, especes, paypal | `/pago` |
| faq1… | [mots de votre fiche de l'activité] | `/faq1`… |
| merci | merci, super, parfait, top, d'accord | `/gracias` court |
| **reste** | aucun des précédents | `/nose` + **vous prévenir** (bloc 6) |

Si le texte contient **« reclamation », « remboursement », « arnaque », « mauvais », « urgent »** : il n'envoie rien d'automatique sauf `/reclamo`, et il vous prévient en le marquant comme urgent.

### 5 · Répondre

Module *WhatsApp Business Cloud > Send a Message*, type texte, vers le numéro de l'expéditeur. Dans les 24 heures qui suivent son dernier message, vous n'avez pas besoin d'un modèle approuvé.

### 6 · Vous prévenir de ce qu'il n'a pas pu répondre

Un de ces moyens, celui que vous utilisez déjà :
- **Telegram :** module *Telegram Bot > Send a Message* vers votre conversation (créez le bot avec @BotFather et gardez le jeton dans Make, pas ici).
- **E-mail :** *Gmail > Send an Email* à vous-même, objet « WhatsApp sans réponse : [nom] ».
- **Tableau :** une nouvelle ligne dans une feuille appelée « À répondre ».

La notification contient : le nom, le numéro, l'heure et le message exact. Elle est pour vous : elle ne va à personne d'autre.

### 7 · Enregistrer

À chaque message, mettez à jour `ultimo_contacto` = aujourd'hui dans le tableau. Si la branche était « rendez-vous » ou « devis », mettez `proximo_paso` = « confirmer le rendez-vous » / « envoyer le devis » et `fecha_proximo` = aujourd'hui. Ainsi, l'alerte du matin (Skill `manana`) vous l'apporte sans que vous ayez rien à faire.

## Tester avant de l'activer

1. Avec le **numéro de test**, envoyez-vous 10 messages différents : un par branche et trois qui ne rentrent dans aucune. Chacun doit recevoir la réponse attendue et les trois « bizarres » doivent vous prévenir.
2. Envoyez « je veux un remboursement », « c'est une arnaque » : il n'envoie rien d'automatique sauf `/reclamo` et vous prévient en urgent.
3. Envoyez un audio : il répond `/nose` et vous prévient.
4. Passez au vrai numéro. Laissez-le une semaine avec une personne qui regarde chaque notification.

## Quand vous voulez qu'il réfléchisse (niveau 3)

Dans la branche **reste**, avant `/nose`, ajoutez un module HTTP vers l'API Claude (`apis/LEEME.md` pour créer la clé avec une limite ; elle est gardée dans Make) avec le prompt de `prompt-del-bot.md`. Si la réponse est `DERIVAR`, continuez avec `/nose` et la notification ; sinon, envoyez le texte. D'abord une semaine en mode fantôme : la réponse de Claude vous arrive à vous, pas au client.
