---
name: traducir-libro
description: Traduit dans une autre langue un guide, un ebook ou un long document déjà validé, adapté au pays (lois, prénoms, applications qui n'existent pas là-bas, sans prix), par segments avec un glossaire, avec une vérification automatique, la relecture d'un correcteur natif, une couverture dans cette langue et un PDF. Utilise-la quand quelqu'un dit « traduis [guide] en [langue] », « passe le document en anglais », « fais la version pour [pays] », « les couvertures en [langue] ». Deux voies, un PDF texte avec couverture (rapide, pour tester un marché) ou une édition illustrée page par page.
---

# Traduire un livre ou un document

Traduire, ce n'est pas changer des mots : c'est faire qu'une personne de ce pays le lise comme s'il avait été écrit là-bas. C'est pour ça qu'il y a un glossaire, une adaptation au pays, une vérification automatique et un correcteur natif qui relit.

## Étape 0 · 🛑 TL0 · Brief (un écran)

1. **Ce qui se traduit, vers quelle langue, pour quel pays.** La même langue change selon le pays (portugais du Brésil ou d'Europe ; espagnol du Mexique ou d'Espagne ; anglais américain ou britannique ; français de France, de Belgique ou de Suisse).
2. **La voie :** A, PDF texte avec couverture (pour voir si le marché répond : rapide et pas cher), ou B, édition illustrée page par page (quand le marché a déjà vendu). Par défaut, A.
3. **La source :** la version la plus relue que vous ayez. Si vous traduisez vers plusieurs langues, mieux vaut d'abord faire une version anglaise propre et traduire à partir d'elle (« pivot ») : ce qui était dépassé se corrige une seule fois, pas dans chaque langue.
4. **Comment s'adresser au lecteur** (vouvoiement ou tutoiement ; certaines langues ont deux formes) et le titre de chaque chapitre.
5. **Ce qui existe déjà**, pour ne rien refaire.

## Étape 1 · Le glossaire de la langue (🛑 TL1)

`trabajos/<libro>/traduccion/glosario-<idioma>.md` :

- **Registre** envers le lecteur (et envers l'IA si le livre contient des prompts : il peut être différent ; en français, souvent vous pour le lecteur et tu dans les prompts), les guillemets de la langue et le format des nombres (en français : « … », 1 000, 20 %).
- **Étiquettes fixes** du livre (JOUR 1, « Résultat : », « Essayez ensuite : »), toujours les mêmes dans tout le livre.
- **Noms propres et personnages :** un tableau original → local, le même prénom dans tout le livre, des villes de ce pays.
- **Détails propres au pays :** loi sur les données et autorité locale (en France, le RGPD et la CNIL), numéros d'urgence (en Europe, le 112 ; en France, aussi le 17 pour la police), « l'application de votre banque » au lieu d'un service qui n'existe pas là-bas, pièce d'identité locale. **Ni lois, ni articles, ni chiffres inventés :** s'il n'y a pas d'équivalent sûr, on reste général.
- **Applications et outils qui manquent ou diffèrent** dans cette langue ou ce pays (menus en anglais, fonctions non disponibles). Ce qui n'a pas pu être vérifié se note « à vérifier » et le livre utilise la formule « (ou un nom similaire) ».
- **Pas de prix ni de montants avec une devise**, même dans les exemples.

On montre le glossaire et les titres. Qui valide : le responsable (ou une personne native de confiance).

## Étape 2 · Traduction par segments

- Segments de 30 000 caractères au plus ; un sous-agent par segment (ou l'assistant, un à la fois), avec la consigne : lire le glossaire et les règles avant de commencer ; **on n'ajoute, ne résume ni ne saute rien** (mêmes titres, listes, encadrés, prompts et tableaux que la source) ; ça doit sonner natif, pas traduit ; le registre du glossaire.
- Ce qu'on ne touche pas : la structure du document (titres, marques de mise en forme), la numérotation, les noms de fichiers.

## Étape 3 · Vérification automatique

- Même nombre de titres, de listes, d'encadrés et de prompts que la source, fichier par fichier (un petit script les compte). Des différences = segment à refaire.
- Mots isolés dans la langue d'origine (chercher les 50 plus courants).
- Caractères de remplacement (�) et restes du pays d'origine (devises, noms de services).

## Étape 4 · Relecture par un correcteur natif

- Un relecteur par livre (deux courts ensemble ; un long en deux moitiés) : le sous-agent `traductor-nativo`, avec le pays précisé. Il corrige dans le fichier, il ne réécrit pas.
- Ce qu'il corrige souvent : des montants avec devise dans les exemples, l'accord des marques et des noms, des personnages restés avec leur nom d'origine, un genre mélangé à la première personne (unifié en une seule forme), des titres qui diffèrent entre deux moitiés du même livre (le coordinateur les aligne à la fin).
- Pas de dates d'édition, pas de numéros de modèles de conversation, pas de noms d'équipe.
- Chaque relecteur répond en 6 lignes : ce qui a changé, avec les décomptes, et **quels boutons ou noms sont restés non vérifiés, application par application.** Ça va dans le journal.

## Étape 5 · Couverture (🛑 TL2)

`tapas-y-mockups` étape 4 : toute la couverture à l'outil d'images, avec les textes exacts dans la langue ; on la refait pour de vraies erreurs, pas pour un accent. Relecture lettre par lettre, y compris les petits textes décoratifs (sceaux, dos).

## Étape 6 · PDF et clôture (🛑 TL3)

- PDF avec table des matières, numéros de page et signets (`ebook-de-cero`, « Le PDF »). Les textes fixes du PDF (sommaire, « page ») dans la langue.
- Vérifier : signets complets, dernier chapitre présent, pas de �, pas de restes du pays d'origine.
- Une planche avec 6 pages en vignettes pour vérifier les caractères et les coupures de ligne.
- Livraison : le dossier final de la langue, le lien testé sans être connecté, et la liste « à revoir » (boutons non vérifiés, noms locaux douteux).

**Sortir avec ce qu'il y a :** les ajustements fins par pays se font si le marché répond ; s'il ne vend pas, on n'ajuste rien.

## Voie B · Édition illustrée

Quand le marché a déjà vendu : chaque page se refait dans l'outil d'images **avec la page finale de la source comme seule référence** (elle sort identique, seule la langue change), un pilote de la couverture plus 2 pages avec accord avant le reste, deux passes de relecture (l'outil glisse des défauts dans 10 à 15 % des pages), le numéro de page ajouté à la fabrication du PDF, jamais incrusté dans l'image.

## Règles

- [ ] Source validée. On n'ajoute, ne résume ni ne saute rien.
- [ ] Pas de prix ni de montants avec une devise.
- [ ] Rien du pays d'origine : personnages, lois, documents, services.
- [ ] Rien d'inventé : sans donnée sûre pour le pays, on reste général.
- [ ] Couverture entière, sans rustines.
- [ ] Boutons non vérifiés, notés.
- [ ] Si la cible est le français : un seul registre (vouvoiement pour le lecteur) et les règles typographiques françaises. Si c'est l'espagnol : voseo argentin, tuteo neutre ou espagnol d'Espagne, un seul. Si c'est l'anglais : orthographe américaine ou britannique, une seule.
