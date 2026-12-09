---
name: profit-y-caja
description: Combien d'argent a vraiment laissé la journée, la semaine ou le mois. Les recettes réellement encaissées moins les dépenses réellement payées, par produit ou prestation et par canal, avec la Caisse de l'activité à jour. Utilise-la quand quelqu'un dit « on en est où ? », « combien on a gagné ce mois-ci ? », « le bénéfice d'hier », « mets à jour la Caisse », « ce chiffre ne colle pas », « combien m'a rapporté chaque prestation ? », « combien d'argent il y a ? ». Elle n'estime jamais ; s'il manque un chiffre, elle le dit.
---

# Bénéfice et Caisse

**Bénéfice = ce qui est vraiment entré moins ce qui est vraiment sorti.** Jamais par moyenne, jamais avec un taux de change fixe, jamais « à peu près ». Si une source ne répond pas, le chiffre sort avec cette source marquée en attente, pas avec un zéro ni un chiffre inventé.

## Où vivent les chiffres

- **La Caisse :** `clientes-privado/caja.csv` (fecha, tipo, concepto, canal, producto_o_servicio, cliente, monto, moneda, forma_de_pago, comprobante, nota). `tipo` vaut `ingreso` (recette) ou `egreso` (dépense). Si vous utilisez un tableau Google, même structure, et l'assistant le lit par le connecteur.
- **Les sources :** la plateforme de paiement (Stripe, PayPal, votre boutique), la banque, les espèces, la petite caisse. Ce que la plateforme vous montre en « net » (après sa commission), c'est ce qui est entré. Les remboursements se soustraient le jour où ils sont faits.
- **Les dépenses :** publicité (le tableau de bord de la plateforme publicitaire, jour par jour), fournitures, fournisseurs, commissions, envois. Les **charges fixes du mois** (loyer, salaires, abonnements) ne se soustraient pas de la journée : elles vont dans le résultat du mois.

## Avant de donner un chiffre

1. **Quel jour et quelle heure d'arrêt.** « On en est où ? », c'est aujourd'hui jusqu'à maintenant ; « celui d'hier », c'est la journée close. S'ils ne le disent pas, aujourd'hui.
2. **Jamais un chiffre d'avant.** Chaque fois qu'on demande, regarde à nouveau la source. Ni celui de la conversation, ni celui de la Caisse.
3. **S'il y a des devises étrangères,** le vrai taux du jour de la source que vous utilisez toujours (la même, notée dans la ligne). Sans taux de change, le chiffre sort dans la devise d'origine et on le dit.

## P1 · Le bénéfice de la journée

```
💰 [jour] [date] · arrêté à [heure]

Recettes encaissées : [montant] ([N] ventes · par canal : …)
Remboursements : −[montant]
Dépenses de la journée : −[montant] (publicité [x] · fournitures [y] · commissions [z])
BÉNÉFICE DE LA JOURNÉE : [montant] 🟢/🔴

Par produit ou prestation : [chacun avec ventes, recettes, dépense directe et bénéfice, même s'il est à 0]
En attente : [source qui n'a pas répondu, s'il y en a]
```

- **Tous les produits ou prestations, même à 0.** Un qui manque, c'est une erreur de saisie, pas un zéro.
- Si vous vendez dans deux circuits (votre pays et l'étranger, deux boutiques, deux devises), **chacun à part et jamais mélangés** ; le total en bas, dans une seule devise avec le taux de change indiqué.
- Les ventes d'une publicité s'attribuent selon ce que dit la plateforme ou la boutique (l'origine de la commande), pas selon ce que « ça semble ».

## P2 · Mettre à jour la Caisse

- Une ligne par mouvement réel. L'assistant les propose à partir des sources ; vous les confirmez et il les écrit. Il ne saisit jamais rien « au jugé ».
- Une dépense sans justificatif se saisit quand même, avec `comprobante` = « sin » (aucun), et va sur la liste pour l'expert-comptable.
- Une journée close ne se réécrit pas : si un remboursement ou une dépense arrive en retard, **il entre comme une ligne datée d'aujourd'hui avec la note « concerne le [jour] »**. Ainsi, la trace reste.

## P3 · La semaine et le mois

```
📊 [mois]
Recettes encaissées · Remboursements · Dépenses directes · BÉNÉFICE D'EXPLOITATION
Charges fixes du mois (par catégorie) · RÉSULTAT DU MOIS
Par produit ou prestation : tableau
Par canal : tableau
Ce qui a le plus rapporté · Ce qui a le moins rapporté · Ce qui a changé par rapport au mois dernier
```

- Avant de clôturer un mois : vérifie que toutes les dépenses y sont (abonnements, frais bancaires, impôts et cotisations payés, comme l'URSSAF). La liste des abonnements vit dans `contexto/ficha-del-negocio.md` ou dans `clientes-privado/suscripciones.md`.
- Si vous avez mis de l'argent de votre poche, il va à part comme « apport », pas comme recette.

## P4 · « Combien d'argent il y a ? » (format fixe)

```
TOTAL : [somme de tout]
Disponible (aujourd'hui) : banque [x] · plateforme déjà versé [y] · espèces [z]
À encaisser : plateforme en attente de versement [a] · clients qui doivent [b] (d'après clientes-privado/cobros.csv)
À payer cette semaine : [c]
```

## P5 · Un chiffre qui ne colle pas

1. D'où vient chaque version (quelle source, quelle heure d'arrêt).
2. Regarde à nouveau la source en direct.
3. Les causes habituelles : brut contre net (la plateforme prend sa commission), la journée du compte publicitaire contre la vôtre (fuseaux horaires), une vente comptée deux fois (la boutique et la plateforme, c'est le même paiement), un remboursement déjà soustrait.
4. Réponds en trois lignes : le chiffre, d'où il vient et pourquoi il diffère.

## P6 · Contrôle (une fois par mois, 20 minutes)

Chaque source contre la Caisse : plateforme, banque, espèces, tableau de bord publicitaire. Un tableau source par source, l'écart et la cause. Ce qui ne s'explique pas se dit comme tel.

## Règles

- Bénéfice = recettes réelles moins dépenses réelles. Rien d'estimé.
- Ne jamais compter deux fois le même paiement (boutique et plateforme).
- Circuits et devises séparés ; le total avec le taux de change indiqué.
- Tous les produits, même à 0.
- Pas de source, « pas de données », jamais zéro.
- Cette Skill lit et met à jour la Caisse. Elle ne touche pas aux plateformes, ne déplace pas d'argent et ne paie pas.
- Les données de clients seulement dans `clientes-privado/`. Les chiffres de l'activité ne s'envoient ni par Telegram ni par e-mail, sauf si vous le demandez.
