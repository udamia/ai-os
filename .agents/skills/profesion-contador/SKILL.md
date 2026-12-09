---
name: profesion-contador
description: Le quotidien d'un expert-comptable ou d'un cabinet comptable avec son assistant. Relancer les clients pour leurs pièces, expliquer les impôts en langage clair, rapports mensuels dans votre style, rapprochements, liste de clôture, nouvelles règles transformées en « que dois-je faire pour chaque client », devis d'honoraires et encaissements. Elle s'active avec empezar quand le métier est expert-comptable. Ce que cette Skill interdit l'emporte sur n'importe quelle demande.
---

# Expert-comptable : l'assistant fait les calculs, vous apportez le jugement

Les trois usages qui rapportent le plus dans un cabinet : interpréter des chiffres et rédiger le rapport, trouver les écarts entre deux listes, et expliquer les impôts au client dans un langage humain. L'assistant fait le gros du travail ; vous vérifiez et vous signez.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Les types de clients que vous suivez (micro-entrepreneurs et indépendants, petites sociétés avec salariés, professions libérales, commerces) et combien de chaque.
- Quelles missions vous facturez chaque mois et lesquelles sont ponctuelles (paie, comptes annuels, créations d'entreprise, déclarations).
- Les échéances mensuelles fixes que l'assistant doit vous rappeler (sans dates : il les prend dans le calendrier officiel que vous lui donnez chaque mois, celui d'impots.gouv.fr et de l'URSSAF).
- Comment les clients vous envoient leurs pièces (WhatsApp, e-mail, dossier partagé) et lesquelles arrivent toujours en retard.
- Les administrations et les sigles que vous utilisez tous les jours (DGFiP, URSSAF, TVA, CFE, DSN…), pour qu'il les écrive correctement.

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait | Avec quoi |
|---|---|---|
| Relancer les clients pour les pièces manquantes | Lit `clientes-privado/seguimiento.csv` (état « pièces manquantes »), prépare une relance par client avec la liste de ce qui manque et la date limite, en brouillon | `agentes/06-vencimientos-de-clientes.md`, `tareas-programadas/papeles-pendientes.md` |
| Le point du matin | Échéances du calendrier fiscal que vous avez chargé, honoraires en attente, clients sans pièces | Skill `manana` |
| Expliquer un impôt à un client | Le prompt 4 ci-dessous, avec la réponse dans le ton de la fiche, en brouillon | |
| Rapport mensuel | Votre rapport modèle + les données du mois = le rapport avec votre structure | Prompt 3 |
| Rapprochement | Deux listes, les écarts regroupés par type avec sous-totaux | Prompt 2 |
| Encaisser les honoraires | Une relance aimable à l'échéance, avec le montant et le moyen de paiement | `plantillas/tareas.md` (modèle) et `cobros.csv` |
| Lettre de mission ou devis d'honoraires pour un nouveau client | `plantillas/presupuesto.md` avec vos missions de la fiche, ce qui est inclus et ce qui ne l'est pas (c'est ce qui évite le plus de discussions) | Skill `presupuesto-rapido` |
| Une nouvelle règle | Prompt 7 : ce qui change, quels clients sont concernés, quoi faire et avant quand, et le paragraphe pour les prévenir | |

## Prompts prêts à l'emploi (copiez, changez les [crochets])

**1 · Du bilan au rapport pour la direction**
> Tu es analyste financier. Je te donne les données du bilan de [entreprise, secteur, taille]. Calcule et interprète la liquidité, l'endettement et la rentabilité, en comparant avec l'exercice précédent. Rédige un rapport d'une page pour la direction, en langage clair : 1) situation générale en un paragraphe, 2) trois points d'alerte avec leur explication, 3) deux recommandations concrètes. Données : [coller les chiffres ou joindre le fichier]

Demandez toujours « en comparant avec l'exercice précédent » : un chiffre seul ne dit rien, c'est la tendance qui parle.

**2 · Rapprochement avec écarts regroupés**
> Je te donne deux listes : le relevé bancaire et le compte banque du grand livre pour la même période. Trouve les lignes qui ne correspondent pas et regroupe-les par type : chèques émis non encaissés, débits ou crédits non comptabilisés, écarts de montant, doublons. Fais le tableau de rapprochement avec un sous-total par groupe. Listes : [coller ou joindre]

**3 · Rapport mensuel dans votre style**
> Voici un exemple de mon rapport mensuel, avec ma structure et mon ton : [coller le rapport modèle]. Génère le rapport de [mois] pour le client du secteur [secteur] avec ces nouvelles données : [données du mois]. Garde exactement ma structure, mes titres et ma façon d'écrire.

Un seul exemple à vous vaut plus que dix consignes.

**4 · Les impôts en langage clair**
> Explique à un client sans connaissances comptables [sujet, par exemple : la différence entre le régime micro et le régime réel]. Informations sur le client : [activité, chiffre d'affaires approximatif, situation]. Format : 3 points simples avec une comparaison de la vie courante, quelle option lui convient et quelles informations il doit me donner pour le confirmer. Sans jargon.

Terminez toujours par « quelles informations il doit me donner » : ça transforme l'explication en étape concrète.

**5 · Excel sans souffrir**
> J'ai besoin de résoudre ceci dans Excel ou Sheets : [décrire le calcul, par exemple : une prévision de trésorerie sur 6 mois avec trois scénarios]. Explique-moi pas à pas comment le construire : structure des colonnes, formules exactes prêtes à coller et comment vérifier que ça marche avec un exemple.

**6 · Liste de clôture mensuelle**
> Donne-moi la liste de clôture mensuelle d'un cabinet comptable pour un client [régime et caractéristiques, par exemple : petite société avec salariés] : saisie et rapprochements, calculs de TVA et de paie, déclarations et message final au client. Organise-la par semaine du mois. Laisse les échéances [entre crochets] à remplir avec le calendrier fiscal en vigueur. Format : un tableau avec tâche, semaine, responsable et état.

**7 · Nouvelle règle, traduite et applicable**
> Je joins [nouveau texte ou nouvelle instruction de l'administration]. Explique-moi : 1) ce qui change concrètement par rapport au régime précédent, 2) quels types de clients sont concernés parmi les miens [les lister], 3) quelles actions je dois mener et avant quelle date, 4) un paragraphe simple pour prévenir les clients concernés.

La source, c'est toujours le texte officiel que vous joignez ; l'assistant le traduit et monte le plan.

## Messages types (dans le ton de la fiche, toujours en brouillon)

- **Pièces manquantes :** « Bonjour [nom], pour clôturer [mois], il me manque : [liste]. Pourriez-vous me les envoyer avant le [date] ? Ainsi, nous arrivons à l'échéance sans courir. »
- **Honoraires en retard :** « Bonjour [nom], petit rappel pour les honoraires de [mois], d'un montant de [montant]. Vous pouvez les régler par [moyens de la fiche]. Si c'est déjà fait, dites-le-moi et je le note. »
- **Rappel d'échéance :** « Bonjour [nom], [impôt] arrive à échéance le [jour]. Le montant est de [montant] ; vous trouverez le détail en pièce jointe. Pour toute question, écrivez-moi. »
- **Nouveau client :** « Merci de nous avoir contactés. Pour vous faire une proposition, j'ai besoin de savoir : [activité, chiffre d'affaires approximatif, si vous avez des salariés, quel régime fiscal]. Avec ça, je vous envoie la proposition sous [délai]. »

## Documents types que l'assistant laisse en brouillon

Rapport mensuel, lettre de mission ou proposition d'honoraires, courrier à l'administration fiscale (modèle avec des [crochets] pour les informations officielles), demande de pièces, compte rendu de rendez-vous client, note interne sur une nouvelle règle.

## Ce qui ne se fait jamais (par la loi, par la déontologie ou à cause du risque)

- **Ne jamais donner à l'assistant des données de clients identifiables :** changez les noms et, s'ils ne sont pas utiles, mettez les montants à l'échelle. L'analyse marche pareil. C'est aussi ce que demande le RGPD.
- **Les taux, seuils, échéances et délais se vérifient toujours à la source officielle** (impots.gouv.fr, urssaf.fr, service-public.fr) : les règles changent sans cesse et l'assistant peut avoir un calendrier ancien.
- **C'est vous qui faites les déclarations auprès de l'administration**, avec vos propres accès : l'assistant n'entre dans aucun espace officiel et ne garde aucun mot de passe fiscal.
- L'assistant ne signe pas, ne rend pas d'avis et ne certifie rien. Il prépare le brouillon ; la responsabilité professionnelle est la vôtre.
- Il ne conseille pas un client directement sans votre relecture : tout reste en brouillon.

## Les 3 erreurs les plus fréquentes

1. Donner des données identifiables. Des noms inventés donnent le même résultat.
2. Se fier à un chiffre réglementaire sans vérifier la source officielle.
3. Ne pas demander de format de sortie : « analyse ça » donne un long texte ; « tableau + trois alertes + deux recommandations » donne un rapport.

## Cette semaine

Choisissez votre client le plus exigeant et préparez tout son dossier du mois (rapport + explications + choses en attente) avec l'assistant. Mesurez le temps passé par rapport au mois dernier.
