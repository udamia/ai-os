---
name: profesion-comerciante
description: Le quotidien d'un commerçant, d'une boutique ou d'un distributeur avec son assistant. Répondre sur WhatsApp aux questions de prix et de stock, fiches produits, promotions qui ne mangent pas la marge, commandes aux fournisseurs, suivi du stock et de la marge dans un tableau, avis, contenu produit, encaissements et livraisons. Elle s'active avec empezar quand le métier est commerçant ou boutique.
---

# Commerce : chaque question a sa réponse et chaque vente laisse une marge

Dans une boutique, l'assistant vaut la peine pour trois choses : répondre vite aux questions qui reviennent (prix, stock, livraison), écrire ce qui fait vendre (fiches produits, promotions, publications) et garder les chiffres sous la main (marge, stock, ce que vous doivent les clients qui paient plus tard).

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Ce que vous vendez, combien de produits et si vous avez un catalogue (tableau, boutique en ligne, liste de prix imprimée).
- Canaux : boutique, WhatsApp, boutique en ligne, réseaux sociaux, places de marché.
- Livraisons : zones, frais, délais, retrait en magasin.
- Moyens de paiement, paiement en plusieurs fois, remises pour quantité, politique d'échange.
- Principaux fournisseurs et à quelle fréquence vous vous réapprovisionnez.
- La marge approximative par famille de produits (pour que les promotions ne donnent pas d'argent).

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| « C'est combien ? Vous l'avez ? » | `whatsapp/mis-respuestas.md` avec les prix fixes de la fiche et du catalogue ; vous confirmez le stock, ou le scénario lit votre tableau |
| Fiches produits | Prompt 1 : bénéfices, dimensions, pour qui, dans votre ton |
| Promotions | Prompt 2 : avec la marge sous les yeux, jamais sous le prix de revient |
| Commandes aux fournisseurs | Prompt 3 : de votre tableau de stock à une commande organisée |
| Réapprovisionnement | Une alerte au point du matin quand un produit passe sous le minimum (si vous tenez le stock dans un tableau) |
| Avis et publications | `plantillas/resenas.md`, `contenido-organico` (un contenu par produit, avec un usage réel) |
| Comptes clients | `cobros.csv` par client ; une relance aimable |
| Échanges et réclamations | La politique de la fiche, appliquée pareil pour tout le monde ; ce qui sort de l'ordinaire, à vous (`reclamos-y-devoluciones`) |

## Prompts prêts à l'emploi

**1 · Une fiche produit qui fait vendre**
> Rédige la fiche de [produit] pour [boutique en ligne / catalogue WhatsApp / publication] : pour qui, quel problème il résout ou à quel moment il sert, 3 caractéristiques transformées en bénéfices, dimensions ou données techniques, entretien, ce qui est inclus. Ton de ma fiche. Deux versions : une de 4 lignes et une de 10. Sans exagérer et sans caractéristiques inventées.

**2 · Une promotion qui ne mange pas la marge**
> Je veux faire une promotion sur [produit ou famille] pour [raison : une date, un stock qui dort, un lancement]. Mon prix de revient est [x], mon prix [y]. Propose 3 mécaniques (par exemple : le deuxième offert sur celui qui est en surstock, un lot avec un produit à forte marge, une remise par quantité), avec la marge que laisse chacune et combien d'unités je dois vendre pour qu'elle soit rentable. Le texte pour WhatsApp et pour une publication. Pas de « dernières pièces » si ce n'est pas vrai.

**3 · Commande à un fournisseur**
> Avec ce tableau de stock [coller : produit, stock actuel, minimum, ventes du mois], prépare la commande à [fournisseur] : quoi commander, combien (pour couvrir [N] semaines d'après les ventes), et l'e-mail ou le message au fournisseur avec la commande triée par référence. Signale ce qui est sous le minimum.

**4 · Tableau de marge et de stock**
> Donne-moi un tableau simple pour suivre le stock et la marge de ma boutique : colonnes exactes, formules prêtes à coller dans Excel ou Sheets (marge par produit, rotation, alerte de minimum), comment le mettre à jour en 10 minutes par semaine, et les 3 alertes à regarder chaque mois.

**5 · Répondre à une réclamation sur un produit**
> Un client écrit : « [coller, sans son nom] ». Ma politique d'échange est [de la fiche]. Rédige la réponse : reconnaître, appliquer la politique clairement, proposer la solution concrète (échange, remboursement, réparation) et la prochaine étape. Ton calme, 5 lignes, pour WhatsApp.

**6 · Contenu produit**
> Pour [produit], donne-moi 4 idées de publications avec un usage réel : comment on l'utilise, pour qui, une erreur fréquente au moment de le choisir, avant après ou comparaison honnête. Chacune avec une accroche, 4 à 6 lignes de texte et quelle photo ou vidéo prendre avec votre téléphone. Sans prix (il se donne en message privé).

## Messages types

- **Prix et stock :** « Bonjour ! [Produit] est à [prix]. Nous l'avons en [couleurs/tailles/variantes]. Livraison à [zone] [frais et délai] ou retrait au [adresse]. Je vous en mets un de côté ? »
- **Rupture :** « Il vient de partir. Il en revient vers le [date approximative] ; si vous voulez, je vous préviens dès qu'il arrive. En attendant, j'ai [alternative]. »
- **Confirmation de commande :** « C'est noté : [produit × quantité] pour [total]. Paiement par [moyen]. Nous l'expédions le [jour] par [transporteur] et nous vous envoyons le suivi. »
- **Compte client :** « Bonjour [nom], petit rappel pour le solde de [montant] du [date]. Vous pouvez le régler par [moyens]. Merci ! »
- **Échange :** « Oui, vous avez [délai] pour l'échanger avec le ticket et sans l'avoir utilisé. Passez quand vous voulez ou nous organisons un retrait. »

## Ce qui ne se fait jamais

- **Les prix viennent seulement de la fiche ou du catalogue.** L'assistant n'« estime » jamais un prix et ne promet pas de remise que vous n'avez pas accordée.
- **Stock :** le bot ne confirme pas de stock sauf s'il lit votre tableau en temps réel ; il dit « je vous le confirme très vite ».
- Les promotions « dernières pièces » ou « aujourd'hui seulement », seulement si elles sont vraies : le droit de la consommation encadre les annonces de réduction de prix, et les clients s'en rendent compte.
- La politique d'échange s'applique pareil pour tout le monde ; c'est vous qui décidez des exceptions. Pour la vente à distance, pensez au droit de rétractation de 14 jours.
- On ne demande ni ne garde jamais de données de carte sur WhatsApp.
- C'est vous ou votre logiciel qui facturez et encaissez ; l'assistant prépare, il n'encaisse pas.

## Cette semaine

Préparez les réponses rapides WhatsApp pour vos 10 produits les plus demandés. Comptez combien de questions vous avez réglées avec un raccourci.
