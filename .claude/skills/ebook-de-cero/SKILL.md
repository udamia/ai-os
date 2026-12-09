---
name: ebook-de-cero
description: Crée un guide, un ebook ou une ressource à télécharger du début à la fin, avec des arrêts pour validation. Brief, recherche, offre, sommaire, texte complet écrit par l'assistant, univers visuel et couverture, PDF, bonus, page de vente et livraison. Utilise-la quand quelqu'un dit « fais un guide sur X », « je veux vendre un ebook », « fais le PDF de X », « on continue avec [guide] ». Elle sert pour vendre (un produit numérique) ou pour offrir (l'aimant à prospects de votre page).
---

# Un ebook de zéro, avec des arrêts

L'assistant écrit tout le texte ; un outil d'images dessine la couverture et les illustrations ; un script fabrique le PDF. Vous validez à chaque arrêt. **D'abord un seul :** un exemple, l'accord, et seulement ensuite le reste.

## Non négociable

- **On ne saute aucun arrêt**, même avec « continue sans t'arrêter ». Si vous voulez en sauter un, vous le dites avec son code (« saute P4 »).
- **Un seul arrêt ouvert par livre.** Chaque message rappelle le livre, le code et ce qu'on valide.
- **Tout l'avancement se garde dans `trabajos/<libro>/estado.md`** : tableau des phases avec feux, décisions en cours (15 lignes au maximum) et journal. C'est ce qui permet de reprendre.
- **Rien d'inventé :** des faits avec leurs sources, pas de nombre d'acheteurs, pas de faux témoignages. Ce que promet la couverture (nombre de pages, de prompts, de recettes) se compte dans le PDF final.
- **Un seul genre grammatical et un seul registre** par livre.
- Ce qui est refusé ne se supprime pas : ça va dans `trabajos/<libro>/descartados/`.

## Le parcours

| Étape | 🛑 | Ce qui s'envoie | Avec quoi |
|---|---|---|---|
| Brief | P0 | 8 à 10 lignes : sujet, pour qui, promesse, longueur, langue, marque, à vendre ou à offrir ; jusqu'à 3 questions | `brief-angulo-oferta` étape 1 |
| Recherche | P1 | Ce qui existe sur le sujet (3 concurrents, 3 vrais livres, ce que les lecteurs louent et critiquent), 2 ou 3 noms, l'angle recommandé | `investigacion-y-contenido` étape 1 et `brief-angulo-oferta` |
| Offre et sommaire | P2 | Sommaire en 10 à 15 lignes, chaque bonus en une ligne, le mode (version courte de test ou livre complet), le prix s'il est vendu | `brief-angulo-oferta` étapes 4 et 5 |
| Contenu | P2B | Le « mégaprompt » : ce que le livre vend et ce qu'il ne vend pas, ce qui est interdit, ce qui est obligatoire, la structure, comment il s'écrit | `investigacion-y-contenido` étape 3 |
| Texte | PILOTE | Un chapitre d'exemple complet dans un PDF simple. Avec l'accord, le reste sans s'arrêter | L'assistant écrit ; des sous-agents par chapitre s'il est long |
| Relecture | sans arrêt | « J'ai relu 12 chapitres : 0 mot interdit, 0 changement de registre, 3 faits vérifiés avec sources » | Recherche dans les `.md` + le `traductor-nativo` si c'est une autre langue |
| Palette et couverture | P3 | Une seule image avec 3 options A, B, C et une ligne par option ; ensuite la couverture choisie avec sa petite vignette (comme elle se voit sur un téléphone) | Outil d'images ; `tapas-y-mockups` |
| PDF | PDF | Le PDF (s'il fait moins de 50 Mo) et une planche avec toutes les pages en vignettes | `herramientas/armar_pdf.md` (Markdown → HTML → PDF avec le navigateur) |
| Bonus | BONUS | Le bonus 1 en exemple ; avec l'accord, le reste | Même méthode, plus court |
| Page de vente | L | S'il est vendu : `landing-de-venta` | |
| Livraison | FINAL | Où est le fichier final, comment le client le reçoit, le lien testé sans être connecté | `herramientas/entrega.md` |

## Comment s'écrit le texte

- **Un `.md` par chapitre** dans `trabajos/<libro>/texto/`, avec le mégaprompt à côté. Chaque page ou section se tient seule ; une idée par section.
- **Registre :** celui de la fiche ou celui du marché (en français, vouvoiement pour ce public). Jamais mélangé.
- **Ce qui se vérifie, avec source et date.** Les outils, applications, offres et prix des autres changent : vérifiez-les sur le site officiel le jour où vous écrivez et notez la date. On n'enseigne pas ce qui expire en quelques mois.
- **Pas de prix ni de montants avec une devise** dans le livre (ils vieillissent), sauf si le livre parle de ça.
- **Interdit :** ce qu'interdit le mégaprompt (sur la santé, l'argent ou le corps : guérisons, chiffres de perte de poids, délais garantis). **Obligatoire :** l'avertissement là où le mégaprompt le demande.
- **Chaque chapitre se vérifie contre le mégaprompt** avant le PDF : recherche des mots interdits, de l'autre registre, des chiffres promis.

## Le PDF (sans graphiste)

1. Markdown → HTML avec une feuille de style pour le livre (police lisible, 11 à 12 points, marges larges, titres dans la palette, encadrés pour les prompts ou les astuces).
2. HTML → PDF avec le navigateur en mode sans fenêtre (`chrome --headless --print-to-pdf`), avec la couverture en première page pleine page.
3. Table des matières avec numéros de page et signets. Les numéros de page s'ajoutent à la fabrication, jamais « incrustés » dans une image.
4. Vérifier : que le PDF s'ouvre, que chaque chapitre y est, que le nombre total de pages et de prompts correspond à ce que dit la couverture.

`herramientas/armar_pdf.md` a le pas à pas et la feuille de style de base pour que l'assistant écrive le script dans votre dossier (une soixantaine de lignes de Python avec ce qu'a déjà votre ordinateur plus le navigateur).

## Si c'est un cadeau (aimant à prospects)

Le même parcours, plus court : 10 à 20 pages, un seul sujet, un seul résultat (« la liste des 7 choses à vérifier avant… »). P0, P2, PILOTE, P3, PDF, FINAL. Livraison : le lien du PDF derrière un formulaire qui demande l'e-mail (votre outil d'e-mailing le fait, avec le consentement que demande le RGPD) ou directement par WhatsApp.

## Les délais à annoncer dès le départ

- Un guide d'une soixantaine de pages de texte, avec couverture et PDF : une journée de travail de l'assistant si les réponses arrivent vite.
- Avec une illustration par page : 2 ou 3 jours et des centaines d'images (chacune vérifiée en taille réelle).
- Le goulot d'étranglement, c'est l'attente aux arrêts, pas la production : des fiches courtes, une décision par message.

## Reprendre

« on continue avec [livre] » → lis `estado.md`, mets le tableau à jour et envoie la fiche : ce qui est fait, quel arrêt est ouvert, ce qu'il faut.
