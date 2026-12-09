---
name: profesion-inmobiliaria
description: Le quotidien d'une agence immobilière ou d'un agent avec son assistant. Annonces qui vendent, réponses aux demandes des portails et de WhatsApp, prise et confirmation des visites, suivi des prospects, comptes rendus au propriétaire, pièces d'une transaction en brouillon, gestion locative (échéances, révisions de loyer, réclamations des locataires). Elle s'active avec empezar quand le métier est l'immobilier.
---

# Immobilier : aucune demande sans réponse, aucune visite sans confirmation

Les affaires immobilières se perdent sur le temps de réponse : le prospect qui écrit à trois agences va chez celle qui a répondu la première et le mieux. L'assistant répond aux questions qui reviennent, organise les visites, suit chaque prospect et fait le compte rendu au propriétaire.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Ce que vous faites : transaction, location, gestion locative, estimations, programmes neufs.
- Secteurs et types de biens.
- Honoraires selon votre barème affiché et la loi, et ce que paie chaque partie.
- Les pièces que vous demandez pour louer (garant, revenus, dispositif Visale) et pour vendre (titre de propriété, diagnostics, charges de copropriété).
- Les portails où vous publiez et d'où arrivent les demandes.
- Combien de demandes par semaine et combien de visites se terminent en affaire.

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Une annonce | Prompt 1 : titre, description qui vend, données factuelles, quelles photos prendre |
| Demandes des portails et de WhatsApp | `whatsapp/mis-respuestas.md` : disponibilité, prix, charges, conditions, prise de visite |
| Visites | Confirmation la veille ; après la visite, le message de suivi |
| Suivi des prospects | `clientes-privado/seguimiento.csv` avec `proximo_paso` ; le point du matin vous dit à qui écrire |
| Compte rendu au propriétaire | Prompt 3 : demandes, visites, ce qu'ont dit les visiteurs, ce qu'il faut ajuster |
| Pièces | Prompt 4 : la liste de ce qui manque et le message au client |
| Location | Échéances et révisions de loyer dans `cobros.csv` ; réclamations des locataires avec la réponse type et l'avis au propriétaire |
| Estimation | Prompt 5 : la structure du rapport avec des références comparables que vous remplissez |

## Prompts prêts à l'emploi

**1 · L'annonce**
> Prépare l'annonce de [type de bien] à [secteur] : données factuelles [m², pièces, année, exposition, charges, état, classe énergie du DPE], et ce qui n'est pas dans le tableau [lumière, vue, quartier, ce qu'il y a autour]. Écris : 1) un titre de 60 caractères au plus qui met le meilleur en premier, 2) la description pour les portails (120 à 180 mots, pour qui, ce que c'est d'y vivre, pas d'adjectifs creux), 3) la version courte pour WhatsApp, 4) la liste des 10 photos à prendre et dans quel ordre les montrer. N'invente rien.

**2 · Répondre à un prospect**
> Un prospect demande « [coller, sans son nom] » à propos de [bien]. Réponds en 4 lignes : la réponse concrète (disponibilité, prix, charges, conditions de la fiche), une question pour qualifier (pour quand, combien de personnes, quel garant) et la proposition de visite avec deux créneaux.

**3 · Compte rendu au propriétaire**
> Avec ces données des 2 dernières semaines [demandes, visites, commentaires des visiteurs, prix de biens comparables], prépare le compte rendu pour le propriétaire de [bien] : ce qui s'est passé en chiffres, ce qu'ont dit les gens (regroupé, sans noms), où se situe le prix par rapport au marché, et une recommandation concrète (maintenir, ajuster le prix, refaire les photos, petits travaux). Ton honnête et respectueux, une page.

**4 · Les pièces d'une transaction**
> Pour la [location / vente] de [type de bien] en [France], liste les pièces habituellement demandées à chaque partie, et le message pour les demander au [locataire / acquéreur / propriétaire], avec les délais. Laisse [entre crochets] ce qui dépend de la réglementation, pour que je le vérifie.

**5 · Structure d'une estimation**
> Prépare la structure d'un avis de valeur pour [bien] : description, méthode (comparaison, avec le tableau où je saisis [N] biens similaires avec leurs données), ajustements, valeur proposée avec une fourchette, et hypothèses. Langage clair pour le propriétaire. Je remplis les chiffres.

**6 · Réclamation d'un locataire**
> Un locataire signale « [problème, par exemple : une fuite d'eau] ». Rédige : 1) la réponse au locataire (ce qui va être fait et quand), 2) l'avis au propriétaire avec la proposition (qui paie selon le bail, devis nécessaire), 3) le message à l'artisan si besoin. Un ton qui règle les choses.

## Messages types

- **Demande d'un portail :** « Bonjour ! Oui, [bien] est disponible. [Prix / loyer], charges [montant], [condition principale]. Pour quand en avez-vous besoin et combien de personnes seriez-vous ? Je peux vous le faire visiter [jour et heure] ou [jour et heure]. »
- **Confirmation de visite :** « Je confirme la visite au [adresse] demain, [jour] à [heure]. Rendez-vous devant la porte. Si vous ne pouvez pas venir, prévenez-moi ici. »
- **Après la visite :** « Qu'avez-vous pensé de [bien] ? S'il vous intéresse, je vous envoie la liste des pièces pour constituer le dossier ; sinon, dites-moi ce que vous cherchez et je vous préviens quand quelque chose de ce type arrive. »
- **Échéance de loyer :** « Bonjour [nom], petit rappel : le loyer de [mois] est dû le [jour]. Montant : [montant]. Moyens de paiement : [fiche]. »
- **Révision du loyer :** « Selon le bail, à partir de [mois] le loyer est révisé à [montant] ([indice ou clause, par exemple l'IRL]). Vous trouverez le détail en pièce jointe. »

## Ce qui ne se fait jamais

- **Ne jamais inventer de données sur un bien** (m², charges, année, état, diagnostics) : ce qui manque se demande ou reste vide.
- **Honoraires, garanties et contrats** suivent la loi et votre barème ; ce que rédige l'assistant est un brouillon, relu par le professionnel titulaire de la carte ou par le notaire.
- On ne promet pas un bien à deux prospects ; la réservation, c'est votre processus.
- Les données des locataires, propriétaires et garants, seulement dans `clientes-privado/`.
- Publicité : pas de photos d'autres biens, pas d'« affaire du siècle » si ce n'en est pas une, aucune discrimination dans les conditions (ce que la loi interdit est interdit). Les mentions obligatoires d'une annonce (honoraires, diagnostics) se vérifient selon la réglementation en vigueur.

## Cette semaine

Saisissez chaque prospect actif dans `seguimiento.csv` avec sa prochaine étape. Le point du matin vous dit chaque jour à qui écrire.
