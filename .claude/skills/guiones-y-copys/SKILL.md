---
name: guiones-y-copys
description: Écrit des scripts de vidéos courtes (publicités, reels) en segments de 10 secondes au plus et les textes de publicité (texte principal, titre, description), à partir d'un angle validé et avec la voix du client. Utilise-la quand quelqu'un dit « écris le script », « fais le texte de la pub », « le texte de l'annonce », « 5 textes pour X », « de nouvelles accroches », « passe ce script en [registre ou langue] », « relis ce script ». Elle laisse tout dans trabajos/ et ne met jamais le prix dans la vidéo.
---

# Scripts et textes de publicité

Une vidéo qui vend est courte, parle comme les gens parlent et raconte la transformation. Cette Skill écrit le script en segments, le texte à l'écran et le texte de la publicité. L'angle ne s'invente pas ici : il vient de `brief-angulo-oferta` (ou de la publicité qui vend déjà pour vous).

## Ce qui entre

| Code | Demande | Résultat |
|---|---|---|
| G1 | Les scripts d'une série (3 à 5 vidéos) | `trabajos/<producto>/guiones.md`, un tableau par vidéo |
| G2 | Les textes de publicité pour de nouveaux contenus | texte, titre et description, prêts à coller |
| G3 | Passer un script ou un texte dans un autre registre ou une autre langue | la nouvelle version, relue par le `traductor-nativo` |
| G4 | Relire un script écrit par quelqu'un d'autre | la liste de contrôle avec ce qui ne va pas |

## Non négociable

1. **Chaque produit copie son propre gagnant.** Si vous avez déjà une vidéo qui a vendu, sa structure est le modèle ; pas un modèle générique. « Ne m'écoutez pas : écoutez ce qui vend. »
2. **Angle et format validés**, sans répétition entre les vidéos d'une série. Changer seulement l'accroche, ce n'est pas une nouvelle vidéo.
3. **Pas de prix** dans la voix, le texte à l'écran ni le texte de la publicité. Le prix vit sur la page.
4. **Appel à l'action exact à la fin et rien après :** « Appuyez sur le bouton ci-dessous pour [ce qui se passe] ». S'il reste du temps, l'IA vidéo le remplit avec ses propres phrases : le script s'arrête là.
5. **Un seul registre par contenu** (en français, vouvoiement ou tutoiement ; en espagnol, une seule forme d'adresse). Jamais mélangé.
6. **Rien d'inventé :** pas de chiffres de gains, pas de comptes à rebours, pas de « des milliers de personnes » si ce n'est pas vrai. Ce que mentionne le script (une fonction, une page, un résultat) doit exister dans le produit.
7. **Ne pas affirmer la situation du spectateur** (« vous qui êtes endetté ») : les plateformes le refusent. La douleur se raconte en général, à la troisième personne ou à la première personne du personnage.
8. **Ton positif :** « chaque euro compte », jamais d'insultes ni d'humiliation.

## G1 · Le script en segments

### Étape 1 · Lire le modèle

- La vidéo gagnante du produit (transcription avec `transcribir-video`, images clés) ou, s'il n'y en a pas, les 3 gagnantes des concurrents qui font de la publicité depuis le plus longtemps.
- Le brief et la voix du client (`brief-angulo-oferta`) : l'accroche et l'objection viennent d'une phrase [V] presque mot pour mot.
- Le produit : tout ce qui est nommé se vérifie.

### Étape 2 · Les mesures

- **Segments de 10 secondes au plus** (ce que les IA vidéo génèrent par prise) : **en français parlé naturel, environ 24 à 27 mots par segment** ; en espagnol, 28 à 31 ; en anglais, 25 à 28 ; en portugais, jusqu'à 23. Avec moins, l'IA comble ; avec plus, elle parle de façon hachée.
- Total : 80 à 110 mots en 25 à 35 secondes. Une vidéo de 10 secondes peut aussi vendre.
- **Les nombres en lettres dans ce qui se dit** (« soixante-deux ans ») et en chiffres dans le texte à l'écran.
- **Des phrases entières par segment :** couper là où une personne ferait une pause, pas tous les 5 mots.

### Étape 3 · La structure (s'il n'y a pas de modèle maison)

Les cinq qui reviennent le plus dans les vidéos qui vendent, pour nommer la ligne de la série :

| Modèle | Structure |
|---|---|
| **Témoignage avec métier** | « Je suis X, [métier] » → recommandation → 2 ou 3 tâches concrètes réglées → objection (« les gens comme moi, qui ne sont pas doués avec l'ordinateur ») → facilité → appel à l'action |
| **Contraste injuste** | Deux personnes, même problème, l'une y passe l'après-midi et l'autre 10 minutes → ce qu'utilise la seconde → appel à l'action |
| **Croyance qui freine** | « Je pensais que ce n'était pas pour moi » → le jour où j'ai essayé → résultat → appel à l'action |
| **Erreur qui coûte cher** | Ce qui se passe quand c'est mal fait (en général) → ce n'était pas votre faute → comment l'éviter → appel à l'action |
| **La valeur d'abord** | Une astuce utile complète en 15 s → « c'est une des 40 choses qu'il y a dans… » → appel à l'action |

Trois choses apparaissent souvent dans les vidéos qui vendent : l'objection de compétence levée (« sans rien y connaître, juste en suivant les étapes »), la transformation et la méthode (pas la liste des fonctions), et une voix à la première personne ou qui s'adresse directement au spectateur, jamais institutionnelle (« dans notre entreprise, nous proposons… » ne marche pas).

### Étape 4 · Écrire

Le tableau de chaque vidéo :

```
## <PRODUIT · angle · format · registre>
Angle : <une ligne> · Vient de : <gagnant maison / concurrent / voix du client> · Voix : <âge, sexe, ton, accent>

| Segment | Durée | Dit (texte exact) | Mots | Texte à l'écran | Ce qu'on voit |
|---|---|---|---|---|---|
| T1 accroche | 10 s | ... | 26 | ... | personne, selfie |
| T2 | 10 s | ... | 25 | ... | produit + personne en petit |
| T3 fin | 10 s | ... Appuyez sur le bouton ci-dessous pour le télécharger. | 24 | APPUYEZ SUR LE BOUTON CI-DESSOUS 👇 | personne |

Mentionné du produit : <quoi> → <où il est>
```

- **L'accroche (0 à 3 s)** arrête le pouce : une phrase [V] de la voix du client, une affirmation concrète, un contraste visible. Pas de logo ni d'introduction dans les 3 premières secondes.
- **La colonne « Texte à l'écran » ne contient que le texte littéral qu'on verra.** La taille ou l'insistance vont dans « Ce qu'on voit » (si vous écrivez « ÉNORME » pour indiquer la taille, l'IA le dessine).
- **Vous êtes sorti de votre marché** si des mots comme « entrepreneur », « scaler », « liberté financière » apparaissent dans un produit dont le public ne parle pas ainsi.
- La même voix et la même description de la personne dans tous les segments d'une même vidéo.

### Étape 5 · Vérifier avant de livrer

La liste de contrôle de la dernière section, une par vidéo. Ce qui n'a pas pu s'écrire se dit avec la raison ; ça ne se perd pas en silence.

## G2 · Le texte de la publicité

- **Regarde d'abord quel texte vend aujourd'hui** pour ce produit. S'il y en a un, pars de lui (relu par rapport à l'offre du jour). Sinon, la formule :
  - Première ligne : le nom du produit à l'impératif + un bénéfice, avant « voir plus ». Rien de tiède et pas de questions du type « vous voulez… ? ».
  - Le problème raconté en général (l'après-midi qui file, l'argent que quelqu'un d'autre empoche), sans jamais affirmer quelque chose sur la personne.
  - La solution avec ce qu'elle comprend vraiment : liste ✅, les cadeaux, le total.
  - La ligne de confiance : « 💳 Paiement unique · ⚡ Accès immédiat · 🛡️ Garantie 7 jours » (adaptée à votre vraie offre).
  - Fin : « 👉 Appuyez sur le bouton ci-dessous pour… ».
- Titre : jusqu'à 40 caractères. Texte principal : l'accroche dans les 125 premiers.
- **Attention :** pas de prix ; pas de `**` (les plateformes ne les mettent pas en forme) ; urgence seulement si elle est réelle ; preuve sociale seulement avec un chiffre réel ; pas de tics d'IA (« Ce n'est pas X, c'est Y », « Le résultat ? », « passer au niveau supérieur ») ; les variantes d'une série ne commencent pas de la même façon.
- **Le lien de la publicité** mène à la page de vente, pas au téléchargement.

## G3 · Vers un autre registre ou une autre langue

- En français, choisissez vouvoiement ou tutoiement selon la fiche, et gardez-le sur tout le contenu. La France, la Belgique et la Suisse n'emploient pas toujours les mêmes mots (septante et nonante en Belgique et en Suisse, par exemple) : adaptez au pays visé.
- En espagnol, du voseo au tuteo neutre : tenés → tienes, tocá → toca, tené → ten, vení → ven. « Cada peso » → « hasta el último centavo ».
- Si une version existe déjà dans ce registre, on la reprend mot pour mot.
- L'espagnol d'Espagne utilise tú, « pulsa », « ordenador » ; l'espagnol neutre est celui d'Amérique latine sans argot local.
- Ce qui n'est pas du texte s'adapte aussi : devises, prénoms, villes, outils qu'on utilise là-bas.
- Le `traductor-nativo` relit ; le genre des mots comme « guide » ou « formation » reste cohérent dans toute la vidéo quand la langue en a un.

| Langue | Forme d'adresse | Appel à l'action parlé |
|---|---|---|
| Français (France) | vous | Appuyez sur le bouton ci-dessous pour le télécharger. |
| Argentine | vos | Tocá el botón de abajo para descargarla. |
| Espagnol neutre | tú sans argot | Toca el botón de abajo para descargarla. |
| Espagne | tú | Pulsa el botón de abajo para descargarla. |
| Anglais | you | Tap the button below to download it. |
| Portugais (BR) | você | Toque no botão abaixo para baixar. |

## Liste de contrôle (cochée par vidéo)

- [ ] Angle avec sa source ; aucun n'en répète un autre dans la série.
- [ ] Structure du gagnant du produit (ou un des 5 modèles, en disant lequel).
- [ ] Environ 24 à 27 mots par segment de 10 s en français (28 à 31 en espagnol, 25 à 28 en anglais) ; les nombres en lettres.
- [ ] Accroche en 3 s, tirée d'une vraie phrase de client ; pas de logo au début.
- [ ] Objection de compétence levée ; transformation et méthode ; voix jamais institutionnelle.
- [ ] Chaque promesse existe dans le produit. Rien d'inventé.
- [ ] Texte à l'écran avec le texte littéral ; appel à l'action exact à la fin et rien après.
- [ ] Pas de prix, pas de « paiement unique » ni d'« accès immédiat » dans la vidéo (oui dans le texte de la publicité).
- [ ] Un seul registre. Rien qui affirme la situation du spectateur.
- [ ] Texte de publicité : nom + bénéfice en première ligne, pas de prix, pas de `**`, lien vers la page.
