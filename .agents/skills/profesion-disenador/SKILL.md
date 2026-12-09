---
name: profesion-disenador
description: Le quotidien d'un graphiste, photographe, vidéaste ou créatif indépendant avec son assistant. Le brief du client (les questions avant de chiffrer), devis par périmètre avec allers-retours de modifications, l'e-mail « ce n'était pas dans le devis », présenter une proposition, textes des créations, contrats et droits d'utilisation en brouillon, portfolio et contenu à soi, encaissements par étape. Elle s'active avec empezar quand le métier est le design ou la création.
---

# Design et création : facturer ce que ça vaut et arrêter les allers-retours sans fin

Ce qui coûte le plus à un créatif indépendant, ce n'est pas le travail : c'est le brief qui n'arrive jamais, le périmètre qui s'étire et le paiement qui tarde. L'assistant met de l'ordre dans les trois.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Ce que vous faites (identité de marque, contenus pour les réseaux, web, photo, vidéo, illustration) et pour quel type de clients.
- Comment vous facturez (au projet, à l'heure, forfait mensuel), ce qui est inclus et combien d'allers-retours de modifications.
- Votre politique d'acompte, de livraisons, de fichiers sources et de cession de droits.
- Les 5 questions qui doivent avoir une réponse avant de chiffrer.
- Vos outils et le format dans lequel vous livrez.

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Nouveau client | Prompt 1 : le questionnaire de brief à envoyer avant de chiffrer |
| Devis | Prompt 2 : par périmètre, avec allers-retours, délais, ce qui n'est pas inclus, acompte |
| « Vous pouvez changer ça ? » hors périmètre | Prompt 3 : l'e-mail aimable et ferme avec le supplément |
| Présenter une proposition | Prompt 4 : le fil de la présentation (problème, concept, déclinaisons) |
| Textes des créations | `guiones-y-copys` pour les publicités ; pour les créations, le texte dans le ton du client |
| Contrat et droits d'utilisation | Prompt 5 : le brouillon avec ce qu'il contient habituellement ; un avocat le relit si le montant le justifie |
| Encaissements par étape | `cobros.csv` (acompte, validation, livraison) |
| Portfolio et réseaux | `contenido-organico` : chaque travail terminé, le processus et le résultat |

## Prompts prêts à l'emploi

**1 · Le questionnaire de brief**
> Prépare le questionnaire que j'envoie à un client avant de chiffrer [type de travail] : 8 à 12 questions, dans l'ordre (quoi, pour qui, pour quoi faire, ce qu'il a aujourd'hui, ce qu'il aime et n'aime pas avec des exemples, délai, budget estimé, qui valide, quels fichiers il a). Ton aimable ; chaque question avec un exemple de réponse pour qu'elle ne reste pas vide. Une version pour un formulaire et une pour WhatsApp.

**2 · Devis par périmètre**
> Avec ce brief [coller], prépare le devis de [travail] avec ma grille tarifaire : 1) ce que je comprends de son besoin (avec ses mots), 2) le périmètre par étapes avec des livrables concrets, 3) combien d'allers-retours de modifications sont inclus et combien coûte un aller-retour en plus, 4) les délais à partir de la validation de chaque étape, 5) ce qui n'est pas inclus (textes, photos, impression, hébergement…), 6) acompte, conditions de paiement et droits d'utilisation. Valable [selon la fiche]. Une page.

**3 · « Ce n'était pas dans le devis »**
> Le client demande [modification] après avoir validé [étape]. Rédige un message aimable et ferme : je comprends la demande, elle sort du périmètre convenu (cite la ligne du devis), je la fais volontiers en supplément pour [montant et jours], ou on l'ajoute à l'étape suivante. Sans s'excuser, sans fermer la porte. Version e-mail et version WhatsApp.

**4 · Présenter une proposition**
> Pour présenter [proposition d'identité / campagne / site web] à [client, secteur], prépare le fil de la présentation : 1) le problème avec ses mots, 2) le concept en une phrase, 3) pourquoi il résout le problème, 4) les déclinaisons (où on le verra), 5) la suite et ce dont j'ai besoin de sa part. Et les 5 objections les plus probables avec leurs réponses.

**5 · Contrat et droits d'utilisation (brouillon)**
> Prépare un brouillon de contrat de prestation pour [type de travail] avec : parties [entre crochets], périmètre (celui du devis), délais, paiements, allers-retours, cession des droits d'utilisation (ce que le client peut et ne peut pas faire avec le travail), utilisation dans mon portfolio, ce qui se passe en cas d'annulation, propriété des fichiers sources. Dis-moi quelles clauses doivent être relues par un avocat. En France, une cession de droits d'auteur doit préciser les droits cédés, le support, la durée et le territoire.

**6 · Texte d'une création**
> Pour [création : publication, flyer, bannière] de [client, secteur], dans ce ton [coller les exemples du client] : 3 propositions de titre (6 mots au maximum), un sous-titre d'une ligne, un appel à l'action. Sans adjectifs creux, sans points d'exclamation en trop.

## Messages types

- **Nouvelle demande :** « Merci pour votre message ! Pour vous faire un devis juste, voici 8 questions courtes : [lien ou liste]. Avec ça, je vous envoie le devis sous [délai]. »
- **Acompte :** « Pour démarrer, j'ai besoin de l'acompte de [30 %] ([montant]) par [moyens]. Dès réception, je commence le [date] et la première livraison est le [date]. »
- **Livraison :** « Voici [l'étape] : [lien]. Vous avez [N] allers-retours inclus ; envoyez-moi tous vos commentaires ensemble dans un seul message pour avancer vite. »
- **Solde :** « Les fichiers finaux sont prêts, voici donc le solde de [montant]. Dès réception, je vous envoie les fichiers sources et la cession de droits signée. »

## Ce qui ne se fait jamais

- **Les fichiers finaux ne se livrent pas avant le paiement du solde.** L'assistant n'envoie pas de liens de livraison : c'est vous qui le faites.
- Les prix viennent seulement de la fiche ; pas de « je vous le fais moins cher » de la part de l'assistant.
- Droits : n'utilisez jamais d'images, de polices ni de musique sans licence dans un travail client ; ce qui est généré par IA se dit au client si la licence ou le contrat l'exige.
- On ne publie pas un travail dans le portfolio avant que le client l'ait lancé, sauf s'il l'autorise.
- Le contrat est un brouillon : si le montant est important, un avocat le relit.

## Cette semaine

Envoyez le questionnaire de brief à chaque nouvelle demande avant de chiffrer. Comptez combien d'allers-retours vous avez évités.
