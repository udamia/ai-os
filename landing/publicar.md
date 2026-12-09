# Publier votre page gratuitement

Trois façons. Toutes gratuites pour une page comme la vôtre et toutes avec un cadenas (https). Vérifié le 30/11/2026 ; si un bouton a changé de nom, cherchez le plus proche.

## Option 1 · Netlify Drop (la plus simple, 1 minute)

1. Sur votre ordinateur, mettez votre page seule dans un dossier, avec le fichier nommé **`index.html`** (c'est ainsi que votre assistant la laisse dans `trabajos/landing/`).
2. Allez sur **app.netlify.com/drop**.
3. **Faites glisser tout le dossier** sur la zone en pointillés. C'est fait : il vous donne une adresse du type `nom-bizarre-123.netlify.app`. Testez-la sur votre téléphone.
4. Pour qu'elle ne soit pas supprimée et pour pouvoir la renommer : **créez un compte** (avec votre e-mail ou Google) quand il vous le propose. Dans **Site configuration > Change site name**, donnez-lui un nom à vous : `votreactivite.netlify.app`.
5. **Mettre la page à jour :** dans le tableau de bord du site, onglet **Deploys**, refaites glisser le dossier.

Si vous ne touchez pas au site pendant longtemps, Netlify peut le mettre en pause : vous allez dans le tableau de bord et vous le réactivez. Ça n'arrive pas avec une activité vivante.

## Option 2 · GitHub Pages (si vous utilisez déjà GitHub pour votre cerveau)

Avantage : votre assistant peut la mettre à jour tout seul, avec un commit.

1. Sur GitHub, créez un nouveau dépôt **public** appelé `mi-pagina` (la page est publique de toute façon ; votre cerveau reste privé dans un autre dépôt).
2. Déposez `index.html` (bouton **Add file > Upload files**) ou demandez à votre assistant de le faire depuis le dossier `trabajos/landing/`.
3. Dans le dépôt : **Settings > Pages > Build and deployment > Source: Deploy from a branch > Branch: main / (root) > Save**.
4. En une ou deux minutes, la page est à l'adresse `https://votre-identifiant.github.io/mi-pagina/`.

Chaque changement de `index.html` est publié tout seul.

## Option 3 · Vercel ou Cloudflare Pages (si quelqu'un de technique vous aide)

Elles fonctionnent en connectant le dépôt GitHub de l'option 2. Elles sont excellentes, mais demandent quelques étapes de plus, et Vercel considère toute page d'entreprise comme un « usage commercial » (il peut demander une offre payante). Pour commencer, les options 1 ou 2 suffisent.

## Votre propre nom de domaine (votreactivite.fr)

1. Achetez le domaine où vous voulez (pour un `.fr`, les registraires français comme OVHcloud ou Gandi sont courants). Cela coûte peu par an.
2. Dans Netlify : **Domain management > Add a domain**. Il vous montre les deux enregistrements DNS à ajouter là où vous avez acheté le domaine (presque toujours un enregistrement `A` et un `CNAME` pour `www`). Dans GitHub Pages : **Settings > Pages > Custom domain**, et les enregistrements qu'il affiche.
3. Collez ces enregistrements dans le tableau de bord du domaine (cherchez « DNS » ou « Zone DNS »). Cela met de quelques minutes à une journée pour fonctionner.
4. Activez le cadenas (**HTTPS**) : dans Netlify, c'est automatique ; dans GitHub Pages, cochez **Enforce HTTPS** quand l'option apparaît.

Demandez à votre assistant « guide-moi pour connecter mon domaine dans [Netlify / GitHub Pages] » : il vous dit quel enregistrement va dans chaque champ, en lisant votre tableau de bord à partir de l'écran que vous lui décrivez. Ne lui donnez jamais le mot de passe de votre registraire.

## Avant de publier, toujours

```
python herramientas/revisar_landing.py trabajos/landing/index.html
```

(Sur Mac, `python3`.) Il doit afficher **VALIDÉ**. S'il affiche REFUSÉ, la liste vous dit quoi corriger (un champ non rempli, un bouton sans destination, un lien WhatsApp mal écrit). Et le `revisor-de-landing` la regarde avec un œil humain avant que vous l'envoyiez à quelqu'un pour la première fois.

En France, un site professionnel doit afficher des **mentions légales** (nom ou dénomination, adresse, contact, numéro SIREN si vous en avez un, hébergeur du site) : demandez à votre assistant de les ajouter en bas de page.

## Mesurer (facultatif, gratuit)

- **Clics vers WhatsApp :** le bouton contient déjà un texte prérempli (« Bonjour, j'ai vu votre page… ») : chaque message qui commence ainsi vient de là.
- **Visites :** Netlify affiche un comptage simple dans le tableau de bord. Si vous voulez plus (d'où viennent les gens, ce qu'ils regardent), demandez à votre assistant « ajoute Google Analytics ou Clarity à la landing » : il vous guide pour créer le compte et colle le code. En France, la CNIL demande un bandeau de consentement aux cookies pour ces outils de mesure : demandez-le aussi.
