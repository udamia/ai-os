---
name: profesion-abogado
description: Le quotidien d'un avocat ou d'un cabinet d'avocats avec son assistant. Relire des contrats, résumer des dossiers avec chronologie et délais, rédiger des actes et des mises en demeure, traduire le langage juridique pour le client, préparer les audiences, recherche comme point de départ, honoraires et suivi des dossiers. Elle s'active avec empezar quand le métier est avocat. Ce que cette Skill interdit l'emporte sur n'importe quelle demande.
---

# Avocat : moins d'heures à lire des dossiers, plus d'heures à exercer

L'assistant est particulièrement bon dans ce qui prend le plus de temps : lire de longs documents, rédiger avec une structure formelle et traduire le langage juridique en langage clair. La clé : dites-lui toujours pour quelle partie vous travaillez et quel rôle il prend.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Les domaines où vous exercez (famille, droit du travail, droit des affaires, pénal, immobilier…) et le ressort (barreau, juridictions).
- Comment vous facturez (consultation, honoraires par étape, honoraire de résultat, abonnement) et ce que comprend chaque formule ; la convention d'honoraires que vous utilisez.
- Les délais qui vous inquiètent le plus et comment vous les suivez aujourd'hui (agenda, tableau).
- Les modèles d'actes et de contrats que vous utilisez déjà (ils se déposent dans `referencias/` anonymisés : c'est votre meilleure consigne).
- Les sources officielles que vous consultez (Légifrance, bases de jurisprudence) pour que l'assistant vous y renvoie pour vérifier.

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Un contrat à relire | Prompt 1 : les clauses risquées pour votre partie, celles qui manquent, une rédaction alternative, dans un tableau |
| Un dossier repris ou ancien | Prompt 2 : chronologie, position de chaque partie, délais en cours, avec la page de chaque fait |
| L'e-mail au client sur son dossier | Prompt 5 : en langage clair, sans promettre de résultat, en brouillon |
| Délais et échéances | `clientes-privado/tareas.md` avec « · vence AAAA-MM-JJ » (vence = échéance ; gardez le mot, le programme le cherche) ; le point du matin les fait remonter |
| Honoraires | Devis avec `plantillas/presupuesto.md` par étape ; encaissements dans `cobros.csv` |
| Préparer une audience | Prompt 6 : questions, les questions de la partie adverse, les points faibles |
| Mise en demeure | Prompt 4, deux versions (ferme et conciliante) |
| Explorer un sujet nouveau | Prompt 7 : la carte des textes et de la jurisprudence à vérifier dans les bases officielles |

## Prompts prêts à l'emploi

**1 · Relecture de contrat avec un œil d'avocat**
> Agis comme un avocat relecteur. Je te donne un contrat de [type, par exemple : bail commercial]. Mon client est le [preneur/bailleur]. Signale : 1) les clauses risquées pour mon client et pourquoi, 2) les clauses habituelles dans ce type de contrat qui manquent ici, 3) une rédaction alternative pour chaque clause risquée. Tableau à trois colonnes : clause, risque, rédaction proposée. Contrat : [coller]

Dites-lui toujours quelle partie vous représentez : la relecture change complètement.

**2 · Résumé d'un long dossier**
> Je joins un dossier de [N] pages. Donne-moi : 1) une chronologie des actes de procédure avec les dates, 2) un résumé de la position de chaque partie en 5 lignes, 3) la liste des délais en cours ou sur le point d'expirer. Chaque fait important doit indiquer à quelle page du document il se trouve, pour que je puisse vérifier vite.

**3 · Projet d'acte**
> Rédige un projet de [type d'acte] pour [juridiction]. Faits : [résumé]. Notre stratégie : [arguments principaux]. Ton judiciaire formel et structure classique : objet, faits, discussion en droit, demandes. Important : laisse [entre crochets] toute information qui te manque ; n'invente ni faits, ni textes, ni références.

Le « n'invente pas » final est essentiel en droit : il l'oblige à marquer les trous au lieu de les combler.

**4 · Mise en demeure sur le bon ton**
> Rédige une mise en demeure demandant à [partie] de [obligation] dans un délai de [délai]. Contexte : [faits en bref]. Ton ferme et professionnel, sans adjectifs inutiles et sans dévoiler plus de stratégie que nécessaire. Termine par l'avertissement approprié sur les suites. Laisse les informations formelles [entre crochets]. Donne-moi deux versions : une plus ferme et une plus conciliante.

**5 · Traduction en langage clair pour le client**
> Traduis ce [jugement/contrat/décision] en langage clair pour mon client, qui n'est pas juriste. Format : 1) ce qui s'est passé en 3 points, 2) ce que ça signifie concrètement pour lui, 3) les prochaines étapes et les délais. Un ton chaleureux et rassurant, mais sans promettre de résultat. Texte : [coller]

Ça transforme un appel de 40 minutes en un e-mail de 2 minutes.

**6 · Préparation d'audience**
> Je prépare une audience [type] dans un dossier où je représente [partie]. Faits clés : [résumé]. Donne-moi : 1) les 10 questions les plus utiles pour [témoin/expert], du général au particulier, 2) les questions que la partie adverse posera probablement, 3) les points faibles de notre position que je dois avoir couverts.

Utilisez l'assistant comme l'avocat adverse pour trouver vos points faibles avant lui.

**7 · Recherche comme point de départ**
> J'explore un dossier de [domaine du droit] en [pays]. Donne-moi la carte : 1) le cadre juridique applicable, 2) les grandes lignes de la jurisprudence sur [question], 3) les arguments habituels de chaque côté, 4) ce que je dois chercher dans les bases officielles pour vérifier chaque point. Dis-moi ton degré de certitude sur chaque point et ce qui peut être dépassé : j'utilise ta réponse comme une feuille de route, pas comme une source citable.

## Messages types (brouillon, ton de la fiche)

- **Nouvelle demande :** « Merci pour votre message. Pour vous orienter, j'ai besoin de savoir : [ce qui s'est passé, quand, quels documents vous avez]. La première consultation est [selon la fiche]. Est-ce que [jour et heure] vous convient ? »
- **Point sur le dossier :** « Bonjour [nom], un point sur votre dossier : [ce qui s'est passé, en 2 lignes]. La suite : [étape et délai]. Vous n'avez rien à faire pour l'instant. »
- **Honoraires :** « Petit rappel pour le règlement de l'étape [X] d'un montant de [montant], comme convenu. Moyens de paiement : [fiche]. »
- **Documents :** « Pour avancer, j'ai besoin de : [liste]. Vous pouvez me l'envoyer par [canal] avant le [date]. »

## Ce qui ne se fait jamais

- **Ne jamais coller de vraies données de clients sans les anonymiser.** Des noms et des montants inventés donnent le même résultat. Le secret professionnel s'applique aussi face à un outil.
- **Aucune référence de décision, d'article ou de loi n'entre dans un acte sans avoir été vérifiée dans la base officielle.** L'assistant peut citer de travers ou inventer.
- L'assistant ne donne pas de conseil juridique directement à un client : tout reste en brouillon et vous le relisez.
- Rien ne se dépose sur une plateforme de communication électronique avec les juridictions depuis l'assistant, et on ne garde aucun mot de passe de ces plateformes.
- La stratégie, la vérification que le droit est à jour et la responsabilité professionnelle sont les vôtres.

## Les 3 erreurs les plus fréquentes

1. Coller de vraies données sans les anonymiser.
2. Accepter des références sans les vérifier.
3. Demander « relis ce contrat » sans dire quelle partie vous représentez ni de quel type de contrat il s'agit.

## Cette semaine

Chaque premier jet de documents simples (mises en demeure, notes, e-mails aux clients) commence avec l'assistant. Vous corrigez par-dessus, jamais à partir d'une page blanche.
