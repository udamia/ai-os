---
name: viralidad
description: Trouve des vidéos virales sur un sujet, les décortique (accroche de 0 à 2 secondes, structure, rythme, texte à l'écran, son, fin et pourquoi elles ont décollé) et construit la réplique plan par plan avec votre propre matériel, pour publier sans payer. Utilise-la quand quelqu'un dit « rends-le viral », « trouve des vidéos virales sur X », « quel format marche », « pourquoi celle-ci a décollé », « décortique cette vidéo », « refais cette vidéo virale », et avant toute vidéo pour les réseaux sociaux. Ensuite, elle mesure ce qui a été publié et ce qu'on a appris retourne dans la liste des schémas.
---

# Viralité : radar, décorticage et réplique

**Une vidéo ne devient pas virale à cause de son sujet : elle devient virale parce qu'elle fait faire quelque chose aux gens** (la regarder jusqu'au bout, la revoir, l'enregistrer, l'envoyer à quelqu'un, commenter). Cette Skill trouve celles qui y sont arrivées dans votre sujet, les décortique pour comprendre pourquoi, et construit la vôtre avec le même modèle et votre matériel. On ne copie jamais la vidéo de quelqu'un d'autre : on copie la structure.

## 1 · La demande

| On demande | Tu fais |
|---|---|
| « trouve des vidéos virales sur X », « quel format marche » | Radar (§2), fiches (§3) et schémas (§4) |
| un lien et « pourquoi elle a décollé », « décortique-la » | Décorticage de cette vidéo (§3) |
| « rends-le viral », « refais celle-ci » | Réplique plan par plan (§5) |
| « comment a marché ce qu'on a publié » | Mesure (§6) |
| n'importe quelle nouvelle vidéo pour les réseaux | D'abord le modèle : une vidéo virale avec sa fiche. Sans modèle, pas de production |

Avant de commencer, dans `trabajos/virales/<fecha>-<tema>/00-pedido.md` : le compte où ça sera publié, le sujet et les langues (la vôtre plus l'anglais ; les formats sans voix voyagent), pour quoi faire (organique, publicité), la période (les 12 derniers mois ; ce qui est plus ancien est un « classique » : un modèle, pas une tendance).

## 2 · Radar : trouver les vidéos virales

**La règle d'or : trier par combien de fois la médiane du compte elle a fait, pas par vues.** Une vidéo à 400 000 vues sur un compte qui en fait d'habitude 20 000 (20 fois) en dit plus qu'une à 2 millions sur un compte qui fait toujours 2 millions. C'est comme ça qu'on trouve les vidéos virales des gens qui enseignent face caméra, qui se perdent dans le classement général.

**Ce qui compte comme viral :** 10 fois la médiane du compte ou plus, sur les 12 derniers mois (de 5 à 10, « en hausse »). Dans les niches énormes, le plancher monte à 1 million ; dans les petites niches, la règle des 10 fois s'applique.

**Comment chercher sans programmer :**
- **YouTube Shorts :** dans la barre de recherche, le sujet + « pour débutants », « erreurs », « pourquoi », « avant après », « pov » ; filtrez par « les plus vues » cette année. Ensuite, entrez dans chaque chaîne qui apparaît deux fois et regardez son onglet Shorts : on y voit la médiane à l'œil et celles qui la dépassent de loin.
- **Reels Instagram :** les comptes du sujet qui sont déjà apparus sur YouTube ou TikTok (presque tout le monde publie sur les trois). Sur le profil, les reels avec l'icône des vues les plus hautes.
- **TikTok :** cherchez le sujet et filtrez par « les plus aimées » du dernier mois ; regardez les profils.
- **Les hashtags de technique** marchent mieux que ceux de pays (« #taille » plus que « #jardinagefrance »). Essayez d'autres langues : les formats sans voix voyagent.
- **Si vous avez des outils :** `yt-dlp` télécharge les informations et les vidéos publiques (demandez à votre assistant de l'installer et de l'utiliser) ; jamais avec votre compte personnel ni une connexion.

Pendant le radar, on ne commente, ne publie et ne télécharge jamais rien depuis votre propre compte. Ce qui se télécharge va dans `ref/` et **sert seulement à l'analyse : on ne le remet jamais en ligne**.

## 3 · Décorticage : la fiche de chaque vidéo virale

1. Regarde-la trois fois : une fois d'un trait, une fois sans le son, une fois image par image sur les 3 premières secondes.
2. Transcris-la (`transcribir-video`) si elle a une voix ; sinon, le texte se lit sur les images.
3. La fiche, dans `informe.md`, regroupée par format :

```
### <n> · <compte> · « <titre> »
- Lien · plateforme · date · langue · abonnés
- Vues · fois la médiane · j'aime · commentaires (enregistrements et partages si visibles)
- Durée · nombre de plans (un toutes les X s)
- Format : <dans la liste ci-dessous>
- Accroche 0-2 s : ce qu'on voit · texte à l'écran « … » · parlé « … »
- Structure : 1 … (0-2 s) · 2 … · 3 … (avec les secondes)
- Texte à l'écran : titre fixe, sous-titres (mots par mots, couleur, position)
- Son : voix (qui, ton), musique, son réel
- Fin : la récompense et l'appel (question, « commentez X », s'abonner)
- Pourquoi elle a décollé : une ligne
- Axes : quel biais elle touche · quelle émotion · ce qu'elle dit et comment · ce qu'elle transmet · quel comportement elle déclenche (rétention, revisionnage, enregistrement, partage, commentaire)
- À reprendre : structure, rythme, type d'accroche, son
- À ne pas reprendre : leur matériel, leur musique, leur texte, tout ce qui n'est pas vrai
```

**Formats pour classer :** personne qui enseigne face caméra · prof avec une histoire et une morale · selfie avec un avis · réponse à un commentaire · narrateur d'anecdotes · enquête ou sauvetage · avant après · processus avec révélation · pas à pas avec étiquettes · mains sans voix (ASMR) · boucle courte · POV · accéléré · paliers (« débutant contre confirmé ») · liste ou top N · carrousel d'astuces · une seule diapositive avec un fait · micro-fiction · écran partagé · tutoriel sur écran · actualité curieuse.

**Écartées (et dire pourquoi) :** contenu fait par IA qui montre comme réel quelque chose d'impossible, contenu qui enseigne ce que votre métier déconseille, contenu hors sujet, mèmes.

## 4 · Schémas (liste vivante)

Ceux qui se répètent dans les vidéos virales de presque tous les sujets. Chacun est marqué « vu ailleurs » jusqu'à ce qu'une des vôtres le confirme.

- **Le résultat à l'image 0 :** on montre la chose finie avant d'expliquer quoi que ce soit ; la vidéo, c'est « comment on y est arrivé ».
- **La vraie raison de quelque chose que tout le monde voit :** « pourquoi les jardiniers japonais font-ils ça ? ».
- **90 % le font mal :** avec l'erreur bien visible, sans se moquer de personne.
- **Les paliers :** débutant contre expert, 3 niveaux, avant après en 3 étapes.
- **La flèche rouge dès la première seconde :** pour montrer le détail qu'il faut regarder.
- **Le travail bien fait même quand personne ne regarde :** mains, outil, silence, satisfaction.
- **L'enquête avec réparation :** quelque chose ne va pas, on trouve la cause, on répare devant la caméra.
- **Une question à laquelle la vidéo répond tôt** (pas à la fin : les gens partent).
- **Une phrase faite pour être partagée :** ça se termine par quelque chose qu'on enverrait à quelqu'un (« envoie ça à l'ami qui arrose trop »).
- **L'émotion avec une vraie histoire ou un vrai savoir-faire marche ; un concept en l'air, non.**
- **Contenu fait par IA :** si c'est un personnage, dites-le (l'étiquette IA de la plateforme) ; du réalisme avec des détails imparfaits ; une voix naturelle, jamais robotique.

Ce qui ne marche presque jamais : commencer par un logo ou une introduction, « arrête de scroller », parler 10 secondes avant de montrer quelque chose, une musique forte sur un long texte.

## 5 · Réplique plan par plan

1. **Choisis le modèle** qui a une fiche, du même format et si possible du même sujet. Dis lequel et pourquoi.
2. **Tableau plan par plan :** seconde · ce qu'on voit dans le modèle · ce qu'on voit dans la vôtre (avec votre matériel) · texte à l'écran · ce qui se dit · son. Même durée par plan, même rythme de coupe.
3. **Votre matériel :** vos propres photos et vidéos, de votre travail, de votre lieu ; de vraies captures d'écran si vous enseignez quelque chose à l'écran ; des images générées seulement si elles sont clairement illustratives et que vous le dites. Pas d'images de banque génériques : ça se voit.
4. **Script avec `guiones-y-copys`** (un seul registre, pas de prix, rien d'inventé).
5. **Sous-titres** toujours (la plupart des gens regardent sans le son), au-dessus du tiers inférieur, 3 à 5 mots à la fois.
6. **Avant de publier :** l'`auditor-de-contenido` la note avec la barre de `contenido-organico`. Elle ne sort que si elle l'atteint.
7. C'est le responsable qui publie (ou l'outil de programmation qu'il utilise), jamais cette Skill.

## 6 · Mesurer

- À 24 h et à 72 h : vues, fois la médiane de **votre** compte, % qui l'ont regardée jusqu'au bout, enregistrements, partages, commentaires. C'est celle de 72 h qui décide.
- **La barre, c'est votre propre médiane** du mois précédent, pas les chiffres du modèle.
- Ce qui a atteint 3 fois la médiane devient votre propre modèle ; ce qui est resté sous 0,5 se note avec la raison probable et ne se répète pas de la même façon.
- Chaque mesure retourne au §4 : un schéma confirmé se marque ✅ avec la donnée.

## Règles

- Ne jamais remettre en ligne ni couper la vidéo de quelqu'un d'autre. On copie le format, jamais le matériel, la musique protégée ni le texte.
- Rien qui enseigne ce que votre métier déconseille, et pas de promesses de santé ou d'argent.
- Pas de noms ni de visages de clients sans autorisation.
- Ce qui est généré par IA, on le dit.
