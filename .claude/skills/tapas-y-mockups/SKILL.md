---
name: tapas-y-mockups
description: Les couvertures des guides, des bonus et des produits numériques, le mockup carré du produit ou du pack, l'infographie « tout ce que vous recevez » et la couverture dans une autre langue, faits avec un outil d'images par IA à partir d'un style validé, d'abord un exemple et avec une planche numérotée pour la validation. Utilise-la quand quelqu'un dit « fais la couverture », « le mockup du pack », « refais les mockups avec le même style », « l'image de tout ce qu'il y a dedans », « traduis la couverture en [langue] ».
---

# Couvertures et mockups

Une couverture vend avant que quiconque ait lu une ligne. Cette Skill part d'un style validé et construit toute la famille à partir de lui (bonus, pack, infographie, langues), avec d'abord un exemple et une planche numérotée pour tout valider ensemble.

## Étape 0 · Lire ce qui existe déjà

- Le style validé : `trabajos/<producto>/marca/estilo.txt` (palette, polices, mockup, logo, ce qui est interdit). S'il n'existe pas, construis-le d'abord (plus bas, « Le fichier de style »).
- La couverture principale, le vrai logo et, si c'est une boutique qui vend déjà, les mockups en ligne comme référence.
- **Mesure avant de demander** si l'image va dans un endroit déjà construit : à quelle taille elle s'affiche, quelle palette l'entoure, où elle tombe en faisant défiler sur un téléphone. Sans ça, on demande au jugé.

## Le fichier de style (une fois par produit)

`marca/estilo.txt` : format du mockup (carré 1:1 avec le livre debout, entier et avec de l'air autour), palette (3 couleurs avec leurs codes), polices (une pour les titres, une pour le texte), traitement du logo (la vraie image jointe et décrite en mots, parce que l'IA invente des lettres si elle ne voit que l'image), élément visuel récurrent, et ce qui est interdit : les petites cartes blanches avec icônes (« ça fait IA »), « best-seller », les chiffres, les prix, les logos d'autres marques, les visages reconnaissables, les filigranes, les billets et les symboles monétaires si le sujet est l'argent.

Il se construit à l'arrêt P3 de `ebook-de-cero` : une image avec 3 options A, B, C et une ligne par option. On en choisit une. **Chaque image suivante part de ce fichier**, même si c'est dans une autre conversation ou un autre jour.

## Étape 1 · La demande de chaque pièce

Chaque demande à l'outil d'images contient, dans cet ordre :

1. **Format :** « UNE seule image carrée 1:1 », avec le livre rectangulaire debout (A4), entier et avec de l'air autour. Jamais un collage. « Ne pose pas de questions. »
2. **Famille :** image de référence = la couverture principale. « Fais UN AUTRE livre de la MÊME collection » : même mockup, polices, hiérarchie, logo et dos ; change le grand mot, le sous-titre, la palette et l'élément visuel, **clairement différents** de la principale.
3. **Les textes exacts, lettre par lettre,** dans la langue et le registre du marché. Le sujet ou la destination est l'élément le plus grand et se lit sur une vignette de téléphone.
4. **Le vrai logo** en image et décrit en mots.
5. **Ce qui est interdit** d'après le fichier de style.

**Chaque option basée sur une vraie référence** (une couverture qui vend dans votre secteur) : on prend la structure et la mécanique, jamais sa marque, son logo ni ses images.

## Étape 2 · D'abord un exemple (🛑)

- Fais **une** couverture, vérifie-la et envoie-la seule. Avec l'accord, le reste sans s'arrêter.
- Si elle ne plaît pas, refais le design **dans le style validé**, ne change pas de style.
- S'il y a des doutes de design, 3 options sur une seule planche. Jamais moins de 3 quand on demande de comparer.

## Étape 3 · Mockups de pack et infographie

- **Pack :** les vraies couvertures comme images de référence. Si l'outil déforme ou invente des couvertures, la voie sûre est de lui demander seulement la scène vide (studio, table) et de coller les vraies couvertures avec un script d'images (PIL/Pillow). Fond sobre ; pas de néon.
- **« Tout ce que vous recevez » :** carré, fond clair ; en haut « VOICI TOUT CE QUE VOUS RECEVEZ » (TOUT en énorme) ; le produit principal sur un socle ; des cartes de bonus numérotées avec un petit aperçu ; une bande d'icônes en bas. **Le chiffre mis en avant est le total du pack**, bonus compris. Pas de chiffres inventés comme « 2 500 clients et plus ». Des témoignages seulement s'ils sont réels ou étiquetés.

## Étape 4 · Couverture dans une autre langue

- Vérifie d'abord si elle n'est pas déjà faite.
- **Donne toute la couverture à l'outil, avec les textes exacts dans cette langue, et fais-la refaire dans l'autre langue.** Pas de rustines de texte sur l'image.
- On la refait pour de vraies erreurs (mot mal écrit, lettres en double, mauvais logo), **pas pour un accent**. La correction : la couverture générée comme référence et une demande pour corriger seulement ce mot.
- Les détails locaux s'adaptent (un outil qui n'existe pas là-bas se remplace par celui qui existe).

## Étape 5 · Relecture, lettre par lettre

- Chaque pièce en taille réelle : titre, sous-titre, dos, logo, reflets (c'est là qu'apparaissent les textes fantômes).
- **Test de la vignette à 384 px de large :** le sujet se lit en premier ; tout le texte se juge là, pas sur l'écran de l'ordinateur.
- **Résolution :** au moins deux fois la largeur à laquelle elle s'affichera (les téléphones sont rétina). Une fiche produit affichée à 300 px demande 600 px ou plus.
- Palette dans les familles de couleurs du style ; dans les secteurs sérieux, des accents peu saturés.
- Erreurs typiques : doigts en trop, texte déformé, lettres inventées dans le logo, couvertures inventées dans le mockup, visages reconnaissables.
- **Les couvertures ne se retouchent jamais à la main :** si l'une échoue, on la redemande entière. Seule exception : retirer le pied de page que l'outil ajoute parfois, en peignant ce coin avec le fond.
- On n'envoie rien d'incomplet.

## Étape 6 · Planche et validation (🛑)

Une planche numérotée avec toutes les pièces (un script d'images la fait en une minute), avec la référence à côté si c'est la même famille. Le responsable répond avec le numéro : « OK », « refais 3 et 5 ».

## Étape 7 · Enregistrer et mettre en ligne

- Validées : dans `trabajos/<producto>/productos/` **avec un nom descriptif** (« mockup pack.png », « bonus 2 - modèles.png »), jamais le nom que donne l'outil (il trahit avec quoi elle a été faite). Ce qui est refusé va dans `descartados/`.
- Mettre en ligne dans une boutique qui vend déjà : avec un ordre explicite, une à la fois, seulement l'image (on ne touche ni au titre, ni au prix, ni au fichier), et vérifier de l'extérieur que la nouvelle s'affiche.

## Liste de contrôle

- [ ] Part du style validé ; même famille et différente à la fois.
- [ ] 1:1 avec le livre debout, entier et avec de l'air autour.
- [ ] Textes exacts, dans la langue et le registre du marché.
- [ ] Le sujet ou la destination comme élément le plus grand, lisible à 384 px.
- [ ] Résolution 2× la largeur d'affichage.
- [ ] Chaque image ouverte et regardée avant de dire que c'est fait.
- [ ] Vrai logo, sans lettres inventées.
- [ ] Pas de prix, pas de « best-seller », pas de chiffres inventés, pas de petites cartes d'icônes, pas de logos d'autres marques ni de visages reconnaissables.
- [ ] Aucune couverture retouchée à la main.
- [ ] Infographie avec le total du pack.
- [ ] Nom descriptif à l'enregistrement.
