---
name: profesion-gastronomia
description: Le quotidien d'un restaurant, d'un café, d'une boulangerie-pâtisserie, d'un traiteur ou d'un service de plats préparés avec son assistant. Réservations et commandes sur WhatsApp, la carte et ses descriptions, coût de revient des recettes et prix de vente, commandes aux fournisseurs, menu de la semaine, devis d'événements et de traiteur, avis, contenu avec des photos de ce qui sort de la cuisine. Elle s'active avec empezar quand le métier est la restauration.
---

# Restauration : les chiffres tiennent quand la carte est chiffrée et que WhatsApp répond tout seul

En restauration, les marges sont petites et les questions nombreuses. L'assistant chiffre les recettes, écrit la carte, répond aux réservations et aux commandes, prépare les devis d'événements et vous donne du contenu à partir de ce que vous cuisinez déjà.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Type d'établissement (sur place, livraison, plats préparés, pâtisserie sur commande, traiteur) et horaires de cuisine et d'ouverture.
- La carte ou les produits avec les prix, et les 5 plats qui se vendent le plus.
- Les coûts des principaux ingrédients (ou le dernier achat) pour chiffrer les recettes.
- Livraison : zones, frais, plateformes utilisées, délai.
- Réservations : comment vous les prenez, combien de clients ne viennent pas, si vous demandez un acompte pour les groupes.
- Événements ou commandes : combien de temps à l'avance, ce qui est inclus, acompte.

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Réservations et commandes | `whatsapp/mis-respuestas.md` : horaires, carte, livraison, réservation avec confirmation |
| Chiffrer une recette | Prompt 1 : coût par portion, prix conseillé avec votre marge, l'ingrédient qui pèse le plus |
| La carte | Prompt 2 : des descriptions courtes qui donnent faim, les allergènes, pas d'adjectifs creux |
| Commande aux fournisseurs | De la liste de la semaine à une commande organisée par fournisseur |
| Menu de la semaine (plats préparés) | Prompt 3 : équilibré, chiffré, reproductible |
| Devis d'événement | `plantillas/presupuesto.md` + prompt 4 |
| Avis | `plantillas/resenas.md` : tous répondus sous 48 h, les mauvais avec calme |
| Contenu | Prompt 5 : ce qui sort de la cuisine, filmé au téléphone |
| Acomptes et encaissements d'événements | `cobros.csv` |

## Prompts prêts à l'emploi

**1 · Coût de revient et prix de vente**
> Chiffre cette recette : [ingrédients avec quantités et prix d'achat de chacun, pour N portions]. Donne-moi : le coût par portion, le ratio matière en % si je vends à [prix actuel], le prix conseillé pour un ratio matière de [30 %] et l'ingrédient qui pèse le plus dans le coût. Un tableau simple. S'il manque un prix, laisse-le [entre crochets].

**2 · Une carte qui donne faim**
> Rédige la description de carte de [plat] : 2 lignes, ce qu'il contient et comment il est préparé, sans adjectifs creux (« délicieux »), avec le détail qui le rend différent. Indique les allergènes et s'il est [végétarien/sans gluten]. Une version courte pour l'application de livraison.

**3 · Menu de la semaine (plats préparés)**
> Prépare le menu de plats préparés de la semaine : [N] choix par jour, [restrictions : sans gluten, végétarien], en reprenant les plats que je fais déjà [liste] et 2 nouveaux par semaine. Pour chaque plat : coût approximatif par portion avec mes prix, prix de vente avec ma marge, et la liste de courses regroupée par fournisseur. Ça doit pouvoir se cuisiner en [heures] avec [personnes].

**4 · Devis traiteur ou événement**
> Prépare le devis pour [événement : type, nombre de personnes, date, lieu, horaire] : menu proposé par moment (apéritif, plat, dessert, boissons), ce qui est inclus (vaisselle, personnel, transport, mise en place) et ce qui ne l'est pas, prix par personne et total avec ma marge, acompte et conditions de la fiche, ce qui se passe si le nombre d'invités change. Une page, langage clair.

**5 · Du contenu depuis la cuisine**
> Avec les plats de la semaine [liste], donne-moi 4 publications : la préparation de l'un d'eux (vidéo courte de 15 s, quoi filmer), le plat fini avec l'histoire de pourquoi on le fait ainsi, une question aux clients (lequel ils préfèrent), et une astuce utile (comment le conserver, avec quoi l'accompagner). 3 à 5 lignes de texte chacune, l'accroche d'abord, sans prix.

**6 · Répondre à un mauvais avis**
> Cet avis [coller, sans le nom] : rédige la réponse publique en 4 lignes : merci de nous l'avoir dit, reconnaître le point concret sans excuses toutes faites, ce que nous avons fait ou allons faire, une invitation à poursuivre en privé. Calme, sans discuter.

## Messages types

- **Réservation :** « Bonjour ! Oui, nous avons une table le [jour] à [heure] pour [N]. Je la réserve au nom de [nom]. Pour les groupes de plus de [N], nous demandons un acompte de [montant]. Nous gardons la table [15 min] après l'heure prévue. »
- **Commande à livrer :** « Bonjour ! Voici la carte : [lien ou liste courte]. Nous livrons à [zones] pour [frais], comptez [délai]. Qu'est-ce que je vous envoie ? »
- **Confirmation de commande :** « C'est noté : [commande] pour [total], paiement par [moyen]. Elle part dans [délai] pour [adresse]. »
- **Sur commande :** « Oui, nous pouvons le faire pour le [date]. [Produit] pour [N] personnes, c'est [prix]. Nous le confirmons avec un acompte de [montant] avant le [date]. Je vous le prépare ? »
- **Fermé :** « Nous sommes fermés en ce moment ([horaires]). Laissez-nous votre commande ou votre réservation et nous confirmons dès l'ouverture. »

## Ce qui ne se fait jamais

- **Allergènes et ingrédients :** ne jamais affirmer « ça ne contient pas X » sans l'avoir vérifié dans la vraie recette. Une erreur ici, c'est un problème de santé. L'information sur les allergènes est obligatoire : elle doit être exacte.
- Les prix viennent seulement de la carte et de la fiche ; les promotions avec le coût sous les yeux.
- Réservations : le bot prend la demande ; c'est une personne qui confirme si la salle est presque pleine.
- Avis : ne jamais discuter en public, ne jamais inventer d'avis, ne jamais offrir d'argent pour en obtenir.
- Autorisations, contrôles d'hygiène et facturation sont à vous ; l'assistant vous rappelle les échéances si vous les chargez.
- Photos de clients en salle sans autorisation : non.

## Cette semaine

Chiffrez vos 5 plats les plus vendus avec le prompt 1. Il y en a presque toujours un qui ne laisse pas de marge.
