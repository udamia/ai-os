# Votre page de vente, construite avec l'IA en un après-midi

Une seule page qui explique ce que vous faites, pour qui, pourquoi vous faire confiance et comment vous contacter. Sans programmer : votre assistant la remplit à partir de la fiche de votre activité, vous la regardez sur votre téléphone et vous la publiez gratuitement en faisant glisser un dossier.

## Ce qu'il y a ici

| Fichier | Ce que c'est |
|---|---|
| `plantilla.html` | La page vide, avec la structure de vente qui marche : promesse, problème, solution, preuves, offre, garantie, bouton. L'assistant remplace les `{{champs}}` |
| `publicar.md` | Comment la mettre en ligne gratuitement, pas à pas, avec trois options |
| `../herramientas/revisar_landing.py` | La vérification avant de publier : aucun champ non rempli, des boutons qui mènent quelque part, un lien WhatsApp bien écrit |

## Les 4 étapes

### 1 · Demandez-la (10 minutes)

À votre assistant : **« Fais ma page de vente »** (Skill `landing-de-venta`). Il vous posera 5 questions (à qui vous parlez, quel problème vous leur résolvez, la prestation principale que vous voulez vendre, quelles preuves vous avez, quelle garantie vous donnez) et il écrira la page dans `trabajos/landing/index.html` avec vos informations de la fiche de l'activité.

### 2 · Regardez-la sur votre téléphone (10 minutes)

L'assistant vous laisse des captures de chaque section. Si vous voulez la voir « en vrai » : ouvrez `trabajos/landing/index.html` d'un double-clic sur votre ordinateur, ou publiez-la en brouillon (l'étape 4 avec Netlify Drop prend 1 minute) et ouvrez-la depuis votre téléphone. Presque tous vos clients la verront sur un téléphone : jugez-la là.

Dites-lui quoi changer par numéro de bloc : « B2 plus court », « B5 retire le deuxième témoignage ». Recommencez jusqu'à ce qu'elle vous plaise.

### 3 · Faites-la relire par quelqu'un qui ne l'a pas écrite (5 minutes)

« Passe le relecteur sur la landing » → le sous-agent `revisor-de-landing` lance `herramientas/revisar_landing.py` et la regarde avec du recul : une promesse claire, rien d'inventé, un seul bouton d'action, des prix qui viennent seulement de la fiche de l'activité. Il répond VALIDÉ ou REFUSÉ avec la liste. On ne publie qu'avec VALIDÉ.

### 4 · Publiez-la gratuitement (10 minutes)

`publicar.md`. Le plus simple : **Netlify Drop**, vous faites glisser le dossier et vous avez une adresse publique avec un cadenas (https) en une minute. Plus tard, si vous voulez, votre propre nom de domaine.

## Ce que la page contient et ce qu'elle ne contient pas

**Elle contient :** un titre qui promet quelque chose de précis, le problème que vous résolvez avec les mots de vos clients, comment vous le résolvez en 3 étapes, des preuves (de vrais témoignages avec autorisation, des réalisations, des années d'expérience, un nombre de clients s'il est réel), l'offre (ce qui est inclus, prix de départ ou « devis gratuit »), la garantie ou l'engagement, les questions fréquentes de votre fiche et **un bouton vers votre WhatsApp** répété en haut, au milieu et à la fin.

**Elle ne contient pas :** de faux compteurs, de « plus que 3 places », de témoignages inventés, de logos de médias où vous n'êtes jamais passé, de prix absents de la fiche de l'activité, de promesses de résultats que vous ne pouvez pas tenir. Si vous n'avez pas encore de témoignages, la section dit « Ce qu'en disent ceux qui ont déjà travaillé avec moi » avec la place pour les trois premiers, et elle reste masquée en attendant.

## Les vidéos de chaque étape (enregistrées plus tard)

- 📹 **« Demandez votre page »** (45 s) : la conversation avec l'assistant, les 5 questions, le fichier qui apparaît. *[à venir]*
- 📹 **« Regardez-la et corrigez-la par blocs »** (45 s) : ouvrir le HTML, la vue sur le téléphone, « B3 plus court ». *[à venir]*
- 📹 **« Publiez-la en une minute »** (60 s) : Netlify Drop, faire glisser le dossier, le lien, le test sur le téléphone. *[à venir]*
- 📹 **« Votre propre nom de domaine »** (60 s) : acheter le domaine, les deux enregistrements DNS, l'attente. *[à venir]*

## Une fois qu'elle tourne

- Chaque changement : « change le prix de X sur la landing » → l'assistant modifie le HTML, lance le relecteur et vous dit de refaire glisser le dossier (ou le fait tout seul si vous utilisez GitHub Pages avec le dépôt).
- Pour savoir si elle marche : combien de personnes vous ont écrit sur WhatsApp en disant « j'ai vu votre page ». Ajoutez-les dans `clientes-privado/seguimiento.csv` avec la note « landing ». Au bout d'un mois, demandez « combien sont venus par la page ? ».
- Publicité : une page comme celle-ci, c'est ce qu'il faut avant de payer de la publicité. Avant de lancer des annonces, demandez à l'assistant « relis la landing pour la publicité » (Skill `evaluar-landing`) : il vérifie ce que les plateformes publicitaires refusent.
