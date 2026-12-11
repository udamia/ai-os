---
name: configurar-meta
description: Crée avec la personne sa propre application Meta, celle qui relie WhatsApp et Instagram à ce Second Cerveau, avec autorisations, clés et test. S'utilise uniquement quand on tape la commande /configurar-meta (dans Codex, $configurar-meta). Parler de Meta dans une conversation ne l'active pas.
disable-model-invocation: true
---

# Votre application Meta

C'est un laissez-passer à elle, au nom de son activité, pour que ses outils parlent avec WhatsApp et avec Instagram. On la crée une fois et elle sert pour les deux. La créer est gratuit.

**Comment tu travailles :** une étape par message. Tu lui dis à quelle adresse aller, le nom du bouton et ce qu'elle doit voir quand ça a marché. Explique chaque bouton avec des mots simples, un par un. Si l'écran montre autre chose, qu'elle te dise ce qui est écrit ou t'envoie une capture sans clé visible.

Demande une seule chose : « La voulez-vous pour WhatsApp, pour Instagram ou pour les deux ? » et ne fais que ce qui correspond. L'avancement, dans `contexto/mi-app-de-meta.md` : nom de l'application, App ID, identifiants et étapes faites. Les clés n'y vont pas.

## Étape 1 · Son compte développeur
1. https://developers.facebook.com > **Get Started** (ou **My Apps**, si elle en a déjà un), avec son Facebook habituel.
2. Elle accepte les conditions, confirme son téléphone et choisit un rôle au choix.

## Étape 2 · Son activité sur Meta
https://business.facebook.com > **Créer un compte** : nom de l'activité, son nom et son e-mail. Si elle fait déjà de la publicité ou gère une page, il existe sûrement déjà : on utilise celui-là.

## Étape 3 · L'application
1. https://developers.facebook.com/apps > **Create app**. Nom (« Assistant de [activité] ») et e-mail.
2. À quoi elle sert (**Use cases**) : **Connect with customers through WhatsApp** et, si elle veut Instagram, celui d'Instagram (publier du contenu et messages). Si le second apparaît en gris, on l'ajoute ensuite depuis **Use cases > Add use case** ; et s'il n'y est pas, on crée une deuxième application avec **Other > Business** et on y ajoute le produit **Instagram**.
3. Elle choisit son activité (Étape 2) > **Create app**.
4. Note l'**App ID** dans `contexto/mi-app-de-meta.md`.

## Étape 4 · La publier
Pour recevoir les messages de ses clients, l'application doit être publiée. Meta demande une page avec sa politique de confidentialité, ses conditions et une icône.
1. Prépare `trabajos/landing/privacidad.html` avec `landing/privacidad.html` et les informations de la fiche. Montre-la-lui et publie-la comme sa page de vente (`landing/publicar.md`).
2. **App settings > Basic :** **Privacy Policy URL** et **User data deletion** avec cette adresse ; **Terms of Service URL**, la même terminée par `#terminos` ; **App icon**, un carré de 1024 × 1024 avec son logo ; **Category**, celle de son secteur. **Save changes**.
3. Menu **Publish > Go live**. Si Meta demande de vérifier l'activité, le même écran dit quels documents ajouter ; pendant l'examen, tout peut être essayé avec le numéro de test.

## Étape 5 · WhatsApp
1. Dans l'application : **WhatsApp > API Setup**. Meta crée un numéro de test. Ajouter son téléphone dans **To**, toucher **Send message** : elle reçoit un message.
2. Son numéro : **Add phone number**, avec un numéro qui reçoit des SMS ou des appels et qui n'est pas dans une application WhatsApp. Nom de l'activité et code reçu.
3. Note dans `contexto/mi-app-de-meta.md` le **Phone number ID** et le **WhatsApp Business Account ID** (il peut s'appeler **Messaging account ID**).
4. La carte : https://business.facebook.com/latest/billing_hub > le compte WhatsApp > ajouter un moyen de paiement. Tarifs en vigueur : https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. La clé permanente : https://business.facebook.com/settings > **Utilisateurs système > Ajouter** (rôle administrateur) > **Attribuer des éléments** : son application, son compte WhatsApp et, s'il apparaît à part, son compte de messagerie, avec le contrôle total > **Générer un token** avec les autorisations `business_management`, `whatsapp_business_messaging` et `whatsapp_business_management`, et expiration **Jamais**. Elle la copie et la colle directement dans n8n (`/configurar-whatsapp`, étape 3d).
6. Lance `python whatsapp/revisar_conexion.py --abrir` : dans une fenêtre à part, il active son numéro (il lui demande de choisir un PIN à 6 chiffres), vérifie que tout est relié et complète ce qui manque.

## Étape 6 · Instagram
1. Dans l'application : **Instagram > API setup with Instagram login**. La partie 1 doit contenir les autorisations de publier du contenu (`instagram_business_content_publish`).
2. **Add account** : elle se connecte avec son Instagram professionnel et accepte. Le compte doit être public.
3. **Generate token** : avec cette clé, on continue dans `/configurar-instagram`, étape 3.

## Étape 7 · Messages d'Instagram et de Messenger
Ils se configurent dans **Meta Business Suite > Boîte de réception > Automatisations** : réponse au premier message et questions fréquentes, avec les textes de `whatsapp/mis-respuestas.md`. Guide officiel : https://www.facebook.com/business/help/318238182723007

## À la fin
Montre ce qui est relié, en trois lignes. Ajoute `- [x] /configurar-meta` dans `contexto/mis-opciones.md` et note dans `decisiones/registro.md` : « [date] · Application Meta créée ».

Guides officiels : https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
