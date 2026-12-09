---
name: landing-de-venta
description: Construit, corrige ou traduit la page de vente de l'activité en un après-midi, à partir de la fiche et du modèle de landing/. Utilise-la quand quelqu'un dit « fais ma page de vente », « fais ma landing », « je veux une page pour vendre X », « change [quelque chose] sur la landing », « traduis la landing en [langue] », « refais la page ». Elle écrit trabajos/landing/index.html, la vérifie avec herramientas/revisar_landing.py et le revisor-de-landing, et explique comment la publier (landing/publicar.md). Elle ne publie pas toute seule.
---

# La page de vente

Lis `landing/LEEME.md`, `landing/plantilla.html`, `contexto/ficha-del-negocio.md`, `contexto/voz.md` et `contexto/negocio.md`. Si la fiche a des [crochets] dans les prix ou les horaires, demande ces informations avant d'écrire.

## Les 3 règles non négociables

1. **Rien d'inventé :** ni témoignages, ni chiffres (« 500 clients et plus »), ni logos, ni urgence. S'il n'y a pas de donnée réelle, la section s'adapte ou se masque (`clase_testimonios` = `oculto`).
2. **Les prix viennent seulement de la fiche.** Les prix « indicatifs » se donnent en « à partir de » ou « devis gratuit ».
3. **Un seul appel à l'action,** répété : le bouton WhatsApp (`https://wa.me/<numéro>?text=<message prérempli>`), en haut, au milieu, dans l'offre, à la fin et flottant. Le texte du bouton dit ce qui se passe quand on appuie : « Demander un devis sur WhatsApp », pas « Envoyer ».

## Étape 1 · Les 5 questions (une à la fois)

1. À qui parlez-vous ? (une personne concrète : « des commerçants qui prennent du retard dans leurs papiers »)
2. Quel problème leur résolvez-vous, avec les mots que cette personne emploie quand elle vous appelle ?
3. Quelle est la prestation principale que vous voulez vendre avec cette page ? (une seule ; les autres vont dans les questions fréquentes)
4. Quelles preuves avez-vous ? (années, nombre réel de clients ou de chantiers, témoignages avec autorisation, photos de réalisations)
5. Quelle garantie ou quel engagement donnez-vous ? (d'après la fiche : remboursement, retouche gratuite, « si vous n'êtes pas satisfait… »)

Le reste vient de la fiche : nom, ville, horaires, prix, moyens de paiement, questions fréquentes, WhatsApp, e-mail, ton.

## Étape 2 · Écrire la page

Copie `landing/plantilla.html` dans `trabajos/landing/index.html` et remplace **tous** les `{{campos}}`. Guide par bloc :

| Bloc | Ce qu'on y met | Règle |
|---|---|---|
| B1 Promesse | `titulo_promesa` : résultat concret + pour qui + comment ou en combien de temps (« Votre comptabilité à jour, sans y penser »). `subtitulo` : une phrase qui précise. `etiqueta_arriba` : métier et secteur | Pas d'adjectifs creux (« le meilleur »). Ça doit se comprendre en 3 secondes |
| B2 Problème | 2 paragraphes courts avec les mots de la question 2. Raconté en général, jamais en affirmant quelque chose sur le lecteur | Ne pas faire peur : décrire, pas menacer |
| B3 Solution | 3 étapes : ce que fait le client, ce que vous faites, ce qu'il obtient | Des verbes simples |
| B4 Preuves | 3 chiffres **réels** (années, chantiers, secteur) et jusqu'à 3 témoignages avec prénom et métier, **avec autorisation**. S'il n'y en a pas, `clase_testimonios` = `oculto` et `nota_prueba` = « Nos premiers témoignages, bientôt » | Jamais inventé |
| B5 Offre | La prestation principale avec 4 choses qu'elle comprend ; `precio_texto` de la fiche (« À partir de X € », « Devis gratuit ») ; `condiciones_precio` (acompte, validité) | Ce qui n'est pas inclus va dans les questions fréquentes |
| B6 Garantie | Celle de la question 5, en 2 lignes | Seulement si elle est vraiment tenue |
| B7 Qui | Qui vous êtes, vos années d'expérience, pourquoi vous faites ce métier, à la première personne, 4 lignes | Pas de diplôme inventé |
| B8 Questions | Les 5 de la fiche | Exactement comme vous y répondez |
| B9 Conclusion | Reprend la promesse avec d'autres mots + bouton + horaires et secteur | |
| Couleurs | `color_marca` et `color_marca_oscuro` : s'il n'y a pas de marque, un bleu ou un vert sobre (`#1f5fbf` / `#174a94`) | Jamais un rouge criard pour une prestation professionnelle |
| `link_whatsapp` | `https://wa.me/XXXXXXXXXXX?text=Bonjour%2C%20j%27ai%20vu%20votre%20page%20et%20je%20voudrais%20des%20informations%20sur%20[prestation]` (le numéro de la fiche, seulement des chiffres avec l'indicatif du pays ; le texte encodé) | Le texte prérempli vous dit qu'il vient de la page |
| `pie_legal` | Les mentions légales : nom ou dénomination, adresse, numéro SIREN si vous en avez un, hébergeur du site | En France, un site professionnel doit les afficher |

Registre : celui de la fiche, **un seul sur toute la page.** En français, vouvoiement sur toute la page, sauf si votre fiche dit explicitement le contraire.

## Étape 3 · Regarder et corriger

1. Lance `python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md`. Corrige jusqu'à ce qu'il dise VALIDÉ.
2. Montre au responsable le texte de chaque bloc, numéroté de B1 à B9 (pas le HTML). Si tu peux capturer la page à la largeur d'un téléphone (390 px), c'est mieux : une image par bloc.
3. Les retours arrivent par numéro (« B2 plus court »). Applique-les, relance la vérification et montre seulement ce qui a changé.

## Étape 4 · Le relecteur qui ne l'a pas écrite

Avant de publier, lance le sous-agent `revisor-de-landing` avec le HTML, la fiche et la grille de `evaluar-landing`. On ne publie qu'avec **VALIDÉ**. S'il dit REFUSÉ, corrige et refais toute la revue.

## Étape 5 · Publier

Explique `landing/publicar.md` option 1 (Netlify Drop) en 4 lignes, ou l'option 2 s'il utilise déjà GitHub. **Publier, c'est le travail du responsable** (il fait glisser le dossier), sauf s'il te demande de faire le commit dans son dépôt GitHub Pages, avec son accord explicite.

## Changements et traductions

- « Change X » → modifie seulement ça, relance la vérification et dis-lui de refaire glisser le dossier. Garde la version précédente dans `archivo/landing-AAAA-MM-JJ.html`.
- « Traduis-la en [langue] » → copie dans `trabajos/landing/<idioma>/index.html`, traduis **tout** (y compris `<title>`, le texte prérempli de WhatsApp et les questions), adapte la devise et les expressions, et fais passer le résultat par le `traductor-nativo`. Aucun mot de la langue d'origine visible.
- « Pourquoi personne ne m'écrit ? » → avant de refaire la page, regarde si le blocage est ailleurs : est-ce que des gens arrivent (visites) ? L'offre est-elle claire ? Le prix est-il dans le marché ? Changer la page sans données, c'est du temps perdu. Propose une seule chose à tester à la fois.

## Ce qu'elle ne fait pas

- Elle n'invente ni preuve sociale ni urgence. Elle n'utilise pas de prix hors de la fiche. Elle ne publie pas toute seule. Elle n'ajoute ni pixels ni outils de mesure sauf si on le demande (et dans ce cas, avec le bandeau de consentement aux cookies que demande la CNIL).
