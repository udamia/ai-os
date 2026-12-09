---
name: contenido-organico
description: Prépare les publications de l'activité sur les réseaux sociaux (images à enregistrer, carrousels, vidéos courtes, statuts WhatsApp) et les fait noter par quelqu'un qui ne les a pas faites, avec une barre fixe de 3 filtres et 5 critères de 0 à 2 ; un contenu sort avec 7 ou plus et sans aucun 0. Utilise-la quand quelqu'un dit « fais le contenu de la semaine », « un carrousel sur X », « une image à enregistrer », « est-ce que ça passe la barre ? », « note ce contenu », « la publication organique du jour ». Elle propose ; c'est le responsable qui publie. La qualité avant la fréquence.
---

# Le contenu organique avec la barre

« On ne veut pas faire du contenu pour faire du contenu, et qu'il soit mauvais. » Chaque semaine, on monte ce qui sort, et ne passe que ce qui atteint la barre. S'il n'y a pas de bon contenu, on ne publie rien ce jour-là et on note la raison.

## Comment l'utiliser

- « fais le contenu de la semaine » → la grille de `plantillas/contenido-semanal.md` avec les textes complets, dans `trabajos/contenido/semana-<fecha>.md`.
- « un carrousel / une image / une vidéo sur X » → un contenu, noté.
- « note ce contenu » → la barre, par l'`auditor-de-contenido`.
- « comment ça a marché » → la mesure (§6).

## Non négociable

- C'est le responsable qui publie (ou son outil de programmation), avec le contenu et les textes prêts. Cette Skill ne publie pas.
- Les questions des clients servent d'idées, jamais avec le nom, le visage ou la capture de la personne qui a écrit.
- Un seul registre, celui de la fiche.
- Jamais le prix, sauf si la fiche le marque « fixe » et que le responsable le demande.
- Rien de ce que le métier interdit (conseil médical, juridique ou financier comme s'il s'agissait d'une consultation) : ce qui s'enseigne porte son avertissement quand il le faut.
- Ce qui est publié ne se refait pas, ne se remet pas en ligne et ne se supprime pas.
- La barre ne baisse jamais pour tenir le rythme.

## Avant de commencer

- `contexto/ficha-del-negocio.md`, `contexto/voz.md`, `contexto/negocio.md` (à qui on parle).
- Ce qui a déjà marché : vos propres contenus les plus enregistrés ou partagés (demandez au responsable ou lisez `trabajos/contenido/registro.csv`), les questions qui reviennent sur WhatsApp (sans noms), un travail terminé montré avec autorisation.
- L'horloge : l'heure où votre public est en ligne (sur Instagram, Statistiques > Audience). Si vous ne savez pas, entre 19 h et 22 h dans votre fuseau horaire.

## La semaine, pas à pas

1. **Planifier :** 3 contenus qui apprennent ou montrent, 1 qui vend en douceur (une prestation, avec le bouton « écrivez-moi »). Moins s'il n'y a pas de bon matériel.
2. **Une idée avec une preuve :** chaque contenu vient de quelque chose qui s'est passé : une question qui revient, un avant après, une erreur que vous voyez souvent, un changement du mois (prix, saison, une réglementation). Pas de preuve, pas de contenu.
3. **Script et texte** dans la voix de la marque : texte de la publication, texte alternatif de chaque image (pour ceux qui ne peuvent pas la voir), jusqu'à 5 hashtags sur le sujet. Vidéos : le modèle de `viralidad`, le script de `guiones-y-copys`.
4. **Produire :** images et carrousels avec un outil de design simple (votre assistant vous donne le texte par diapositive et la palette de couleurs) ; vos propres photos avant les images générées ; si vous générez une image, vérifiez-la en taille réelle avant de l'utiliser.
5. **Auditer :** l'`auditor-de-contenido` la note avec la barre ci-dessous, une ligne de raison par critère. Celui qui l'a faite ne la note jamais.
6. **Proposer :** ce qui passe, avec sa note, son heure de publication et les textes à coller. Ce qui ne passe pas se note avec la raison et ne sort pas.
7. **Publier :** le responsable, à l'heure prévue.

## La barre de qualité

**Filtres (si l'un échoue, ça ne sort pas, même avec 7 points) :**
- **A · Original :** fait par nous pour ce compte. Rien des autres tel quel (photos de banque ou clips d'autres personnes), pas de filigranes, pas repris d'un autre compte.
- **B · Vos règles :** celles de « Non négociable » ; ce qui est fait avec l'IA, dit ; santé, argent et sujets juridiques avec un avertissement ; pas de données de clients.
- **C · Pas de raccourcis :** pas de « commentez X et je vous l'envoie », « identifiez un ami », jeux-concours (une vraie question, c'est bien). Un titre qui tient sa promesse. Pas de chiffres inventés : ce qui s'enseigne est vérifié. « Lien en bio » seulement si la bio a un lien.

**Points, de 0 à 2 :**
- **Accroche :** la première diapositive ou la première seconde arrête le pouce et se comprend seule. 0 si ça commence par un logo ou une introduction.
- **Valeur :** quelqu'un du public l'enregistrerait ou l'enverrait à quelqu'un. 2 si elle apprend quelque chose de concret que le compte n'a pas dit depuis 14 jours.
- **Preuve :** elle vient de quelque chose qui a déjà marché. À vous et récent, 2 ; venu d'ailleurs, 1 ; une idée en l'air, 0.
- **Adéquation :** elle parle au public de la fiche, avec l'univers visuel du compte et un petit pas en douceur (s'abonner, enregistrer, écrire). 0 si c'est une publicité déguisée.
- **Finition :** net, sans fautes d'orthographe, texte lisible sur un téléphone, plans vidéo de 2 s au plus, son régulier.

**Ça sort avec les 3 filtres et 7 ou plus, sans aucun 0.** Avec 7 ou 8, ça sort ; avec 9 ou 10, le format est candidat à être répété.

## L'auditeur (prompt de base du sous-agent)

> Tu es l'auditeur de contenu de [marque]. Tu n'as pas fait ce contenu. Avec « La barre de qualité » de `.claude/skills/contenido-organico/SKILL.md` : (1) dis s'il passe chaque filtre A, B et C, avec la raison en une ligne ; (2) note Accroche, Valeur, Preuve, Adéquation et Finition de 0 à 2, avec une ligne chacun ; (3) total, verdict (sort / ne sort pas) et la correction concrète qui le ferait monter. Sans complaisance : si un critère vaut 0, c'est 0.

Résultat : `contenu · filtres A/B/C · Ac/V/P/Ad/F · total · verdict · correction`. Il s'enregistre dans `trabajos/contenido/registro.csv` (date, réseau, format, sujet, note, sorti oui/non, résultat à 72 h).

## Le rythme

- Jusqu'à 1 contenu par jour et par compte. Au départ : 3 par semaine.
- Deux semaines pour monter et deux pour descendre : si 2 semaines de suite la moitié ou plus de ce qui a été publié a battu votre médiane, passez au quotidien ; si 2 semaines de suite c'est resté en dessous, descendez à 2 par semaine.
- **Recharge :** deux semaines sans rien qui passe la barre → une semaine sans produire : seulement regarder ce qui marche (chez vous et chez les comptes que vous admirez) et rassembler du matériel.

## Ce que contient chaque type

- **Image à enregistrer :** une carte, une liste, une formule ; 1080×1350 ; titre en haut, 5 à 7 éléments, petit logo.
- **Carrousel :** 5 à 10 diapositives 4:5 ; la première est l'accroche, la dernière est le petit pas en douceur.
- **Vidéo courte :** 15 à 45 s, le modèle de `viralidad`, toujours avec sous-titres.
- **Statuts WhatsApp :** le format le moins cher et celui que vos clients voient le plus : une photo d'un travail, une question fréquente avec sa réponse, des horaires exceptionnels.

## La mesure

- Captures des statistiques à 24 h et à 72 h. C'est celle de 72 h qui décide.
- Votre barre, c'est la médiane de vos contenus du mois précédent, figée le 1er du mois.
- Les photos et carrousels gagnent s'ils battent la médiane sur 2 des 4 : partages par portée, enregistrements par portée, visites du profil, abonnés gagnés. Les vidéos, sur 2 des 3 : partages, enregistrements, durée moyenne de visionnage.
- Un format qui gagne 3 fois devient votre propre modèle. Un format qui perd 3 fois de suite s'archive.
- Chaque mois, avec 10 contenus ou plus, réétalonnez : si les 7 rendent comme les 9, changez le poids du critère qui ne prédit rien.
