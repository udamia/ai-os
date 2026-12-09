---
name: quiz-funnel
description: Construit un quiz de vente (15 à 25 écrans qui posent un diagnostic et finissent sur votre offre) ou un quiz de qualification (8 à 12 questions puis la page), avec le script des écrans, les images, l'offre alignée et la mesure par étape. Utilise-la quand quelqu'un dit « fais un quiz », « un test pour ma page », « transforme-le en quiz », « où les gens décrochent dans le quiz », « mesure le quiz ». Validez d'abord avec une page simple ; un quiz multiplie, il ne sauve pas.
---

# Le quiz de vente

Un quiz convertit mieux qu'une page quand le problème du client « se diagnostique » (quel type de peau avez-vous ?, qu'est-ce qui vous freine avec l'ordinateur ?, quelle formule vous convient ?), que le produit s'explique dans le quiz et que le prix est bas. Si ces trois conditions ne sont pas réunies, c'est une page avec des questions, et `landing-de-venta` est le meilleur choix.

## Les deux architectures

| Méthode | Quand | Écrans |
|---|---|---|
| **1 · Le quiz vend** | Ça s'explique dans le quiz et le prix est bas | 15 à 25, directement vers l'offre et le bouton de paiement ou WhatsApp |
| **2 · Le quiz qualifie** | Prestation sur mesure, prix élevé, il faut une conversation | 8 à 12 questions puis une page ou WhatsApp avec le résultat |

Par défaut : 1 si vous vendez quelque chose de numérique ou de standard ; 2 si vous vendez une prestation professionnelle.

## Les arrêts

| 🛑 | Ce qui se valide | Ce qui s'envoie |
|---|---|---|
| Q0 💲 | Brief de l'offre : quoi, pour qui, prix, ce qui n'est PAS promis, la voix | Le brief dans le message (`brief-angulo-oferta`) |
| Q1 | L'angle, avec la voix du client et l'analyse d'un quiz qui marche déjà dans votre secteur | 5 lignes et le fichier |
| Q2 | Le script des écrans, en texte | `trabajos/<quiz>/guion.md` |
| Q3 | Les écrans vus à la largeur d'un téléphone, par mouvement | Captures ou PDF |
| Q4 | Les images des options : une pour exemple, puis toutes | Image et planche |
| Q5 💲 | L'offre alignée avec le paiement : noms, bonus, garantie et prix identiques dans le quiz et au paiement | Tableau court |
| Q6 | L'essai de bout en bout | Rapport avec 🟢 et 🔴 |
| Q7 | Publier | Avec un ordre explicite |

## Les sept mouvements du script (c'est l'ordre qui compte, pas le nombre d'écrans)

1. **Entrée :** la promesse de la publicité reprise à l'écran 1 (« Découvrez en 2 minutes quel… »). Un bouton « Commencer ».
2. **Segmentation :** 1 à 3 questions sur qui ils sont (âge, situation, métier). Une seule question mentale par écran, 6 options au maximum, chaque option avec une image à part.
3. **Douleurs :** 3 à 5 questions sur ce qui leur arrive. Toutes les 3, un court écran de soulagement (« Pas d'inquiétude : 70 % des personnes qui répondent cela sont au même point, et il y a une solution »). Ne jamais présenter quelque chose de médical ou de personnel comme un vrai diagnostic.
4. **Désir :** 1 ou 2 questions sur là où ils veulent arriver.
5. **Autorité et preuves :** seulement avec des titres vérifiables et de vrais témoignages avec autorisation. Sans eux, on l'enlève.
6. **Chargement et diagnostic :** un écran « nous rassemblons vos réponses » (jamais « nous analysons » : ce n'est pas une analyse clinique), et le résultat avec son propre nom (« Votre profil : la personne organisée qui bloque avec la technologie »), expliqué comme venant de ses réponses.
7. **Offre :** ce qui est inclus, pour quel profil, le prix lu depuis votre page de paiement (pas tapé à la main), la garantie, un seul bouton.

Textes : un seul chiffre de preuve sociale, et réel ; pas d'émojis dans l'autorité, le diagnostic et le prix ; un seul registre ; accord au masculin ou au féminin selon la réponse quand la langue l'exige (en français, oui).

## La partie technique (ce qui fait que ça marche)

- Chaque écran avec un seul bouton pour avancer. Deux façons d'avancer font sauter des écrans.
- Les réponses se gardent dans la session du navigateur et le résultat se calcule à partir d'elles, pas au hasard.
- **Le prix se lit sur la page de paiement**, il ne s'écrit pas dans le quiz : ainsi, il change à un seul endroit.
- Les paramètres de la publicité (d'où ils viennent) passent jusqu'au bouton final : sans ça, vous ne savez pas quelle publicité a vendu.
- Images des options : des photos isolées, sans texte ni interface, déposées là où le quiz est hébergé, jamais liées depuis un autre site.
- Si vous le construisez avec un outil de quiz (il en existe plusieurs sans code), suivez son éditeur ; si c'est l'assistant qui le construit en HTML, un fichier par écran et un test automatique qui parcourt tous les chemins.

## Q6 · L'essai avant de publier

- Parcourez tout le quiz par 3 chemins différents sur un téléphone : pas d'erreurs, pas de boutons morts, le résultat change selon les réponses.
- Écran du prix : le bon chiffre et dans la devise du pays ; avec un prénom accentué et des guillemets dans les champs ; revenir en arrière et recharger ne casse rien.
- Un vrai achat ou envoi d'essai de bout en bout (avec votre propre carte ou un code promo à 100 %).

## Mesurer et faire évoluer (ce que presque personne ne fait)

| Étape | Objectif indicatif |
|---|---|
| Arrive → commence | ≥ 60 % |
| Termine le quiz | ≥ 50 % |
| Laisse son e-mail (si on le demande) | ≥ 40 % de ceux qui terminent |
| Résultat → bouton de paiement | ≥ 25 % |
| Paiement → achat | ≥ 10 % |

Règles de décision, dans l'ordre : optimiser les ventes par visite, pas le taux de complétion · décrochage à l'écran 1 → réécrire l'écran 1 · décrochage au milieu → cette question ne sert à rien · complétion élevée et peu de ventes → diagnostic et offre · de l'e-mail à l'achat sous 3 % → l'offre, pas le trafic. **Une variable par test**, notée dans `trabajos/<quiz>/pruebas.csv` (date, ce qu'est A, ce qu'est B, indicateur, résultat, décision). Attendez 2 ou 3 jours de trafic avant de toucher à quoi que ce soit.

En France, si le quiz demande l'e-mail, dites à quoi il servira et recueillez le consentement pour les envois commerciaux (RGPD).
