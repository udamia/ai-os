---
name: reclamos-y-devoluciones
description: Liste tout ce qui peut finir en argent rendu (litiges sur la plateforme de paiement, e-mails ou messages qui demandent un remboursement, clients qui attendaient autre chose), propose quoi faire pour chacun avec son code, et n'agit qu'avec un ordre explicite, un par un, par le bon canal. Utilise-la quand quelqu'un dit « il y a des réclamations ? », « R3 rembourse », « ils veulent être remboursés », « il attendait autre chose », « combien de remboursements ce mois-ci ? », et quand la boîte du support ou un message privé transmet une réclamation.
---

# Réclamations et remboursements

**Aucune réclamation ne reste ouverte sans être vue, chaque remboursement se fait une seule fois, par le bon canal, sans retirer au client ce qu'il a déjà, et le message qu'il reçoit le rassure.** Une réclamation, c'est ce qui coûte : de l'argent, du temps et de la réputation.

## Non négociable

- **Un remboursement demande un ordre explicite du responsable, pour chaque cas, jamais en bloc ni par déduction.** « Rembourse les trois » ne vaut pas : chacun se confirme avec son code.
- **On n'annule jamais la commande** si cela retire l'accès au produit ou au service : on rend l'argent et le client garde ce qu'il avait. (Sur presque toutes les plateformes et boutiques, « annuler » et « rembourser » sont des boutons différents.)
- **Un litige ouvert sur la plateforme de paiement se règle sur la plateforme** (Stripe, PayPal, votre boutique) : s'il y a une médiation ou un litige ouvert, un remboursement fait ailleurs est refusé par la plateforme ou compté deux fois.
- **Une rétrofacturation bancaire (chargeback) ne se conteste pas et ne se rembourse pas à nouveau :** c'est déjà de l'argent rendu. On le note et on passe à la suite.
- L'assistant lit les plateformes ; **c'est le responsable qui appuie sur le bouton de remboursement**, sauf s'il existe un script maison testé et que le responsable donne l'ordre avec le code.

## Étape 1 · Lister

1. Sources : la boîte des litiges de chaque plateforme et boutique que vous utilisez (consultées depuis leur tableau de bord ou avec un connecteur en lecture seule), plus ce qui arrive par e-mail (`casilla-de-soporte`), message privé ou commentaire (`comentarios-y-dms`) pour demander l'argent ou parce qu'il attendait autre chose.
2. Chaque cas avec son **R#** (numéroté dans l'ordre au sein du mois), la commande ou le paiement, le montant et la devise, le produit, ce que demande le client et **depuis combien de temps il attend**. Le registre vit dans `clientes-privado/reclamos.csv` (fecha, R#, cliente, pedido, monto, moneda, motivo, estado, resuelto_el, nota).
3. Pour en regarder un : sa ligne, sans données de carte.

## Étape 2 · Ce qu'on propose dans chaque cas

| Cas | Ce qu'on propose | Par où |
|---|---|---|
| **Litige ou médiation ouverts sur la plateforme** | « R1 : je le rembourse, d'accord ? », comme ce qui va se faire, pas comme une question ouverte. Contester une médiation pour un petit montant finit presque toujours par coûter plus | Depuis la plateforme |
| **Rétrofacturation bancaire** | Une ligne, ⏸️. Ni remboursement, ni contestation, ni message | Rien |
| **Attendait autre chose** (un objet physique, une autre prestation) | Remboursement + court message d'excuse, **double accord :** un avant de rembourser, un autre avant d'envoyer le message | Depuis là où vous avez encaissé |
| **Demande l'argent sans litige ouvert** (« j'ai changé d'avis », « ça ne me sert pas ») | Pendant votre période de garantie : remboursement sur demande, avec son R#. Hors période : le responsable décide au cas par cas ; l'assistant apporte les faits (quand il a acheté, s'il a utilisé le produit). En France, pensez aussi au droit de rétractation de 14 jours de la vente à distance et à ses exceptions pour les contenus numériques : vérifiez ce que disent vos conditions générales de vente | Depuis là où vous avez encaissé |
| **Plainte sans demande d'argent** | Une réponse humaine, le jour même, avec une solution concrète (`casilla-de-soporte`, structure du brouillon). Si ce n'est pas réglé en 2 messages, proposer le remboursement | E-mail ou WhatsApp |
| **Contestation de carte sur Stripe ou équivalent** | On la liste. Si vous avez des preuves claires (livraison confirmée, utilisation), on les envoie ; sinon, on l'accepte. Le responsable décide | Depuis la plateforme |

- **Ne pas redemander** ce qu'il s'attendait à recevoir. Si c'est clair, on règle ; sinon, le responsable regarde.
- S'il attendait clairement autre chose, le remboursement se fait sans le faire attendre.

## Étape 3 · Avant d'agir

1. **A-t-il déjà été remboursé ?** Vérifie sur la plateforme en direct et dans `reclamos.csv`. Un remboursement fait deux fois, c'est de l'argent offert.
2. **L'empreinte :** montre au responsable la commande, le montant, la devise, la date, le produit et s'il y a un litige ouvert ou « SANS LITIGE ». Et la question : « R3 : je rembourse les [montant] en entier, d'accord ? ».
3. Avec « R3 rembourse », c'est celui-là et seulement celui-là qui se fait, pour le montant total (un remboursement partiel se demande à part, avec un montant explicite) et dans la devise où il a payé.

## Étape 4 · Après le remboursement

- Vérifie en direct qu'il apparaît comme remboursé et réponds avec le résultat.
- **Le message au client, avec son propre ordre** (le second du double accord) : les excuses d'abord, la confirmation du remboursement avec le délai pour qu'il apparaisse sur sa carte (la plateforme l'indique : 5 à 10 jours ouvrés, c'est courant), et une porte ouverte. Si le client garde le produit, dites-le comme une évidence (« le guide reste à vous »). Registre de la fiche, signature de l'activité. Toujours en brouillon.
- Si votre facturation l'exige, l'avoir : une ligne dans `clientes-privado/pendientes.md` pour l'expert-comptable.
- Mets à jour `reclamos.csv` et, si elle existe, la ligne du client dans `seguimiento.csv`.

## Étape 5 · Le taux du mois

« Combien de remboursements ce mois-ci ? » → remboursements du mois sur ventes du mois, par plateforme, avec les motifs regroupés. C'est le chiffre qui vous dit s'il y a un problème d'attentes (ce que promet la page ou l'annonce n'est pas ce qui arrive) ou un problème de produit. Au-delà de 3 à 5 % sur des produits numériques, regardez d'abord la page de vente.

## Règles

- [ ] Les réclamations d'abord, à chaque passage et au point du matin.
- [ ] Litige ouvert sur la plateforme : remboursement proposé comme un fait, pas présenté comme une question.
- [ ] Rétrofacturation : ⏸️, rien de plus.
- [ ] Ordre explicite pour chaque remboursement, un par un, avec son R#. Jamais en bloc.
- [ ] Ne jamais annuler une commande d'une façon qui retire l'accès. Jamais de remboursement partiel sans montant explicite.
- [ ] Avant d'agir, vérifier s'il a déjà été remboursé.
- [ ] Attendait autre chose : double accord ; message d'excuse sans la phrase « nous ne… ».
- [ ] Jamais de données de carte dans la conversation, dans le rapport ni dans un fichier.
- [ ] Vocabulaire calme : les faits tels qu'ils sont, le ton sans drame.
