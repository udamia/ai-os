---
name: configurar-instagram
description: Connecte le compte professionnel Instagram par l'API officielle de Meta et publie photos, carrousels et reels après avoir montré le résultat, avec le calendrier de la semaine. Montre aussi la façon de faire sans rien connecter, avec Meta Business Suite. S'utilise uniquement quand on tape la commande /configurar-instagram (dans Codex, $configurar-instagram). Parler d'Instagram dans une conversation ne l'active pas.
disable-model-invocation: true
---

# Votre Instagram, avec votre assistant

À la fin, la personne dit « publie la photo du travail du jour », voit le résultat et, avec son oui, elle sort sur son compte.

**Comment tu travailles :** une étape par message, en attendant son « c'est fait ». Commence par `python instagram/publicar.py --revisar` (sur Mac, `python3`) : si le compte est déjà connecté, va directement à « Publier ».

Dis-lui chaque façon en une ligne et continue avec celle qu'elle choisit :
- **Avec Meta Business Suite :** tu prépares la publication et elle la met en ligne ou la programme avec un jour et une heure. Quelques minutes.
- **Connecté :** tu la prépares, tu la lui montres et, avec son oui, tu la mets en ligne. Une demi-heure ou un peu plus, une seule fois.

## Avec Meta Business Suite

1. Sur l'ordinateur, qu'elle aille sur https://business.facebook.com avec le compte Facebook ou Instagram de son activité.
2. Tu laisses les photos et le texte dans `trabajos/instagram/`, prêts à copier (Skill `contenido-organico`).
3. **Planificateur > Créer une publication** : elle choisit Instagram, ajoute les photos, colle le texte et choisit **Publier** ou **Programmer** avec un jour et une heure.

## Connecté

### Étape 1 · Son compte
Dans Instagram : **Paramètres > Type de compte et outils > Passer à un compte professionnel** (Entreprise ou Créateur, c'est gratuit). Et que le compte soit **public**.

### Étape 2 · Son application Meta
Si elle ne l'a pas, suis `/configurar-meta` pour la partie Instagram et reviens. Pour publier sur son propre compte, cette application suffit, sans passer par l'examen de Meta.

### Étape 3 · La clé
1. Sur https://developers.facebook.com/apps, son application > **Instagram > API setup with Instagram login** > **Generate token** à côté de son compte > elle se connecte > accepte les autorisations > copie la clé.
2. Lance `python instagram/publicar.py --abrir-llave` : une fenêtre s'ouvre, elle la colle et appuie sur Entrée. Elle reste enregistrée sur son ordinateur, rien que pour elle. Ensuite, elle se renouvelle toute seule à chaque publication ; si deux mois passent sans publier, elle en génère une autre avec cette même étape.
3. `python instagram/publicar.py --revisar` affiche le nom de son compte.

Si la clé apparaît dans la conversation, qu'elle en génère une autre : ainsi, elle seule a celle qui marche.

## Publier (toujours dans cet ordre)

1. Prépare le texte avec la Skill `contenido-organico`, avec le ton de la fiche, et enregistre-le dans `trabajos/instagram/texto.txt`.
2. Les photos : d'abord les siennes. Verticales en 1080 × 1350 ou carrées en 1080 × 1080. Si une image ou une vidéo a été faite avec l'IA, ajoute `--ia` : Instagram l'indique sur la publication.
3. `python instagram/publicar.py preparar <photo, photos ou vidéo> --texto trabajos/instagram/texto.txt`. L'aperçu s'ouvre.
4. Demande : « Je la publie comme ça ? ». Si quelque chose change, tu corriges et tu prépares de nouveau.
5. **Seulement avec un oui à cet aperçu :** `python instagram/publicar.py publicar "<dossier>" --ok <code>`. Un oui vaut pour cette publication. Si quelque chose a changé ensuite, le programme demande de la regarder de nouveau.
6. Donne-lui le lien. La première fois, qu'elle ouvre son profil sur un autre téléphone et la voie publiée.

Pour la première fois, `ensayar "<dossier>"` envoie tout à Instagram et s'arrête juste avant de publier.

## Le calendrier de la semaine

« Prépare le contenu de la semaine » : la Skill `contenido-organico` remplit `plantillas/contenido-semanal.md` dans `trabajos/contenido/`. Chaque jour, le point du matin peut apporter la publication du jour : tu la lui montres et, avec son oui, elle sort. Ce qui est publié reste dans `trabajos/instagram/registro.csv`.

## Messages et commentaires

C'est la Skill `comentarios-y-dms` qui prépare les réponses. Pour qu'Instagram et Messenger répondent tout seuls à un premier message : **Meta Business Suite > Boîte de réception > Automatisations** (guide officiel : https://www.facebook.com/business/help/318238182723007).

Guide officiel de publication : https://developers.facebook.com/documentation/instagram-platform/content-publishing
