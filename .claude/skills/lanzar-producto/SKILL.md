---
name: lanzar-producto
description: La Skill mère pour lancer un nouveau produit ou une nouvelle prestation, du brief à la première vente qui se répète. Elle tient la liste de 14 pièces dans un estado.md et appelle chaque Skill fille dans l'ordre, avec trois arrêts à elle (démarrage, sortie en vente, première vente qui se répète). Utilise-la quand quelqu'un dit « lance X », « on démarre un nouveau produit », « qu'est-ce qui manque à X avant de sortir ? », « la liste de X », « comment va le lancement ? ».
---

# Lancer un produit ou une prestation

C'est une Skill mère : **elle ne fait pas les pièces, elle les met en ordre.** Chaque pièce est faite par sa Skill fille avec ses propres arrêts. Celle-ci tient la liste, sait ce qui vient ensuite et pour qui, et a trois arrêts à elle : LP0 (démarrage), GO (sortie en vente) et W (la première vente qui se répète).

## Étape 0 · Lire ce qui existe déjà

`trabajos/<producto>/` (c'est peut-être un lancement déjà commencé), `contexto/`, `decisiones/registro.md`, des produits semblables que vous avez déjà vendus. Une ligne : ce qu'il y a et à quelle pièce on commence.

## Étape 1 · 🛑 LP0 · Démarrage (jusqu'à 3 questions avec options)

- **Ce que c'est :** une prestation, un produit physique, un produit numérique (guide, formation), un abonnement.
- **Marque :** la marque habituelle ou une nouvelle.
- **Marché pour commencer :** un seul (votre ville, votre pays, une autre langue). Jamais « tous ».
- **Mode :** version minimale pour tester (pas chère, rapide) ou version complète. Recommandé : tester d'abord pour pas cher.
- **Coût d'entrée** en jours et en argent, dit dès le départ.

## Étape 2 · La liste dans `estado.md`

| # | Pièce | Skill fille | Terminée quand |
|---|---|---|---|
| LP1 | Brief, potentiel et format | `brief-angulo-oferta` (P0 et le test des 10 questions) | brief validé ; verdict ON Y VA |
| LP2 | Recherche et modèle | `investigacion-y-contenido` étape 1, `viralidad` s'il y aura de la vidéo | 3 à 5 références de ce qui se vend, avec quel format et quel angle |
| LP3 | Nom et angle | `brief-angulo-oferta` P1 | décision notée |
| LP4 | Offre et prix | `brief-angulo-oferta` P2 et 💲 | offre avec le total ; prix dans la fiche |
| LP5 | Marque et réseaux sociaux (si nouvelle) | `contenido-organico` (bio, au moins 3 publications) | un profil qui n'est pas vide quand les gens arrivent |
| LP6 | Contenu ou périmètre de la prestation | `investigacion-y-contenido` (mégaprompt) ou le périmètre écrit | ce qui est inclus et ce qui ne l'est pas, par écrit |
| LP7 | Univers visuel et couverture ou image principale | `tapas-y-mockups` | style validé et pièce principale |
| LP8 | Le produit | `ebook-de-cero` s'il est numérique ; pour une prestation, la procédure et les supports | prêt à livrer ou à fournir |
| LP9 | Bonus, mockups, « tout ce que vous recevez » | `tapas-y-mockups` | images de l'ensemble |
| LP10 | Preuve sociale et format de vente | une page simple par défaut ; `quiz-funnel` ou `video-de-venta-y-testimonios` si le secteur le demande | de vrais témoignages ou la section honnête sans eux |
| LP11 | Page de vente | `landing-de-venta` + `evaluar-landing` (VALIDÉ) | publiée et vérifiée sur téléphone |
| LP12 | Paiement et livraison | votre plateforme de paiement ou boutique, le paiement testé avec un vrai achat | de bout en bout : payer, recevoir, l'e-mail qui arrive |
| LP13 | Canal de trafic | WhatsApp (`whatsapp`), réseaux sociaux (`contenido-organico`), publicité (`guiones-y-copys` pour les contenus ; le responsable les met en ligne sur la plateforme) | au moins un canal qui tourne le jour du GO |
| LP14 | Lecture et première vente qui se répète | `profit-y-caja`, `comentarios-y-dms`, `casilla-de-soporte` | sortie W ou « non validé » |

**Ordre et travail en parallèle :** LP1 à LP4 à la suite (sans angle ni offre, il n'y a rien à produire). LP13 commence quand il y a un angle et une image principale : les contenus de trafic se produisent pendant qu'on fait le produit et la page. LP5 avant LP11. LP11 et LP12 ensemble, les deux avant le GO.

Chaque pièce : 🟢 faite et vérifiée · 🟡 attend le responsable · 🔴 bloquée · ⚪ pas commencée · ⏸️ en pause volontaire.

## Étape 3 · 🛑 GO · Sortir vendre (avec un ordre)

Tout ceci au 🟢 avant de dépenser le moindre euro pour faire venir du monde :

- [ ] LP11 : page évaluée (VALIDÉ) et publiée.
- [ ] LP12 : un vrai achat ou une vraie commande d'essai faits de bout en bout ; l'e-mail ou le message de confirmation arrive correctement.
- [ ] LP13 : le canal prêt (réponses WhatsApp, 3 publications, ou les publicités écrites et relues).
- [ ] Ce que promettent la page, la publicité et le paiement est dans le produit.
- [ ] `clientes-privado/` avec les fichiers de suivi et d'encaissements prêts.

Avec le GO, on allume le canal. Une ligne dans `decisiones/registro.md`.

## Étape 4 · La lecture

Chaque jour, 10 minutes (Skill `manana` + `profit-y-caja`) : combien sont arrivés, combien ont demandé, combien ont acheté, combien ça a coûté de les faire venir. Par canal et, s'il y a des publicités, par publicité (dépense, ventes, coût par vente). **Les chiffres de la source, jamais de mémoire.**

- Si les gens arrivent et ne demandent rien : la page.
- S'ils demandent et n'achètent pas : l'offre ou le prix.
- S'ils achètent et se plaignent : le produit ou l'attente qu'a créée la page.
- Si personne n'arrive : le canal.

On ne change qu'une chose à la fois.

## Étape 5 · 🛑 W · La première vente qui se répète

Critère : **4 ventes ou plus du même canal ou de la même publicité, avec un coût par vente inférieur à la marge que laisse chaque vente** (`brief-angulo-oferta`, économie réelle). Ça veut dire que quelque chose marche.

Avec W :
1. On garde le modèle : quelle publicité ou quel message, quel angle, quel public, quelle page. C'est votre gagnant et c'est ce qu'on fait évoluer.
2. Monter petit à petit : plus de budget pour ce qui marche (20 % tous les 2 ou 3 jours tant que ça continue de gagner), sans jamais changer trois choses à la fois.
3. Seulement ensuite, le deuxième marché ou le deuxième canal.

## Étape 6 · Si ce n'est pas encore validé

Termine avec le tableau par canal et ce qu'on a appris. **Prochaine étape, une des trois, le responsable décide :** un autre angle (`brief-angulo-oferta` étape 3, angles libres) · un autre format de vente · pause. Ce qui est en pause reste en pause. Quand dire « non validé » : quand la dépense totale dépasse 2 fois la marge d'une vente sans aucune vente, ou au bout de 7 jours sans signal.

## La fiche (« comment va X ? »)

```
📦 [produit] · lancement ([date])
🟢 LP1 à LP4 · brief, modèle, angle et offre
🟡 LP7 couverture · attend votre accord sur l'option B
⚪ LP8 produit · commence avec la couverture
🟡 LP13 canal · réponses WhatsApp prêtes, 2 publications sur 3
Ensuite : votre accord sur la couverture
```
