---
name: profesion-medico
description: Le quotidien d'un médecin, d'un kinésithérapeute ou d'un autre professionnel de santé avec son assistant, seulement pour l'administratif et la communication. Notes transformées en compte rendu structuré, fiches pour les patients, articles résumés, documents du cabinet, modèles de messages (rendez-vous, suivi, rediriger les questions posées sur WhatsApp), présentations de cas. Elle s'active avec empezar quand le métier est médecin ou santé. Jamais de diagnostic ni de décision de traitement.
---

# Santé : moins de temps à écrire, plus de temps avec le patient

Deux règles absolues : **jamais de données qui identifient un patient, et jamais comme outil de diagnostic.** Avec ça bien clair, le gain de temps sur les comptes rendus, les fiches patients, les articles et la gestion du cabinet est énorme.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Spécialité, où vous recevez (cabinet, centre de santé, visites à domicile, téléconsultation) et votre situation de conventionnement (secteur 1, secteur 2, non conventionné) si vous êtes en France.
- Ce que vous expliquez dix fois par jour (préparations, soins, consignes) : ce seront vos premières fiches.
- Le format de vos comptes rendus et de vos notes (SOAP ou autre) et un modèle anonymisé.
- Comment les rendez-vous se demandent et se confirment aujourd'hui (plateforme de prise de rendez-vous, téléphone, secrétariat), et combien se perdent faute de confirmation.
- Ce qu'on vous demande sur WhatsApp et à quoi il ne faut pas répondre là (diagnostic, ordonnances, résultats).

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Les notes du jour | Prompt 1 : de notes en vrac (sans identifiants) à un compte rendu dans votre format, sans rien ajouter qui n'y soit pas |
| Ce que vous expliquez toujours | Prompt 2 : une fiche à imprimer et une version courte pour WhatsApp |
| Rendez-vous | Messages de rappel, de confirmation et de report dans `whatsapp/mis-respuestas.md` ; le point du matin apporte ceux du jour si votre agenda est connecté |
| Demandes de diagnostic sur WhatsApp | Le modèle 3 du prompt 5 : ferme sur la limite, aimable sur la forme |
| Bibliographie | Prompt 3 : un article résumé avec méthodologie, limites et ce qu'il implique (et ce qu'il n'implique pas) |
| Documents du cabinet | Prompt 4 : courriers aux organismes, modèles de consentement, certificats, avec des [crochets] et ce qu'il faut vérifier auprès de votre ordre |
| Encaissements | `cobros.csv` et la relance aimable |
| Présenter un cas | Prompt 6 |

## Prompts prêts à l'emploi

**1 · De notes en vrac à un compte rendu structuré**
> Organise ces notes de consultation (sans données identifiantes) en compte rendu structuré au format [SOAP ou autre] : motif de consultation, antécédents utiles, examen, conduite à tenir. Garde exactement la terminologie technique que j'utilise ; contente-toi d'organiser et de rédiger de façon professionnelle. N'ajoute rien qui ne soit pas dans mes notes. Notes : [coller anonymisées]

« N'ajoute rien qui ne soit pas dans mes notes » l'empêche de compléter le tableau avec des informations que vous n'avez pas notées.

**2 · Des fiches patients qui ont du sens**
> Explique [consigne ou sujet, par exemple : la préparation à un examen / les soins après un traitement] avec un langage simple et empathique, pour un patient qui est [âge/contexte]. Format fiche : quoi faire (pas à pas avec les horaires), quoi éviter, les signes qui doivent faire consulter tout de suite, et 3 questions fréquentes avec leurs réponses. Niveau de lecture : n'importe qui sans formation médicale doit comprendre. Un ton qui rassure, pas qui fait peur. Donne-moi une version à imprimer et une courte pour WhatsApp.

**3 · Un article bien résumé**
> Je joins un article. Résume-le ainsi : 1) question de recherche, 2) méthodologie et taille de l'échantillon, 3) résultats principaux avec leurs chiffres, 4) limites reconnues par les auteurs et celles que tu vois, 5) quelle implication pratique il a (et lesquelles il n'a PAS) pour la pratique clinique. Si quelque chose est faible ou si le résumé exagère, dis-le-moi franchement.

**4 · Documents administratifs du cabinet**
> Rédige un brouillon de [document, par exemple : un courrier à un organisme pour une demande de prise en charge / un modèle de consentement éclairé pour X]. Contexte : [sans données de patient]. Ton administratif formel. Laisse les informations à remplir [entre crochets] et dis-moi quels points je dois vérifier avec un conseil juridique ou mon ordre professionnel.

**5 · Les messages du cabinet**
> Donne-moi des modèles de messages pour mon cabinet de [spécialité] : 1) rappel de rendez-vous avec les consignes préalables, 2) suivi à 7 jours, 3) une réponse aimable pour les patients qui demandent un diagnostic ou des résultats sur WhatsApp, en les orientant vers un rendez-vous, 4) report d'un rendez-vous. Ton professionnel, chaleureux et bref. Je dois pouvoir les personnaliser en 30 secondes.

**6 · Staff ou présentation de cas**
> Aide-moi à structurer la présentation d'un cas clinique (anonymisé) pour un staff de [spécialité]. Éléments du cas : [résumé sans identifiants]. Donne-moi : 1) la suite des diapositives avec le contenu de chacune, 2) les questions que les confrères poseront probablement, 3) quelle bibliographie je dois avoir sous la main.

## Messages types (dans `whatsapp/mis-respuestas.md`)

- **Rappel :** « Bonjour, petit rappel de votre rendez-vous demain, [jour] à [heure] avec [professionnel]. [Consigne préalable s'il y en a une]. Si vous ne pouvez pas venir, merci de nous prévenir [24 h] avant pour que nous puissions donner le créneau à quelqu'un d'autre. Pouvez-vous confirmer ? »
- **Demande de diagnostic sur WhatsApp :** « Je comprends votre inquiétude. Je ne peux rien évaluer ni conseiller de façon responsable par ce canal : j'ai besoin de vous voir. J'ai des rendez-vous [options]. En cas d'urgence, appelez le 15 ou le 112. »
- **Résultats :** « Nous regarderons les résultats ensemble lors de votre rendez-vous, pour que je puisse bien vous les expliquer. Est-ce que [jour et heure] vous convient ? »
- **Suivi :** « Comment allez-vous depuis [le rendez-vous/le traitement] ? Si quelque chose de nouveau vous gêne, écrivez-moi. »

## Ce qui ne se fait jamais

- **Ne jamais donner à l'assistant quoi que ce soit qui identifie un patient :** nom, numéro de sécurité sociale, date de naissance, numéro de dossier, photo. Toujours anonymisé, sans exception. C'est le secret médical et le RGPD (les données de santé sont des données sensibles).
- **Jamais pour diagnostiquer ni décider d'un traitement.** C'est un assistant d'administratif et de communication. Si on lui demande « qu'est-ce que j'ai ? », la réponse est le modèle 3.
- **L'information médicale générée se vérifie dans des sources fiables** avant de l'utiliser avec des patients. Une fiche avec une erreur est un problème sérieux.
- On ne donne ni diagnostics, ni ordonnances, ni résultats par WhatsApp.
- Les consentements et les courriers aux organismes sont des brouillons : la relecture juridique et celle de l'ordre passent avant de les utiliser.
- Publicité : seulement ce que votre ordre professionnel et la loi permettent. Pas de « nous guérissons », pas de témoignages de patients identifiables, pas de résultats promis.

## Les 3 erreurs les plus fréquentes

1. Donner la moindre donnée identifiante.
2. L'utiliser comme outil clinique.
3. Ne pas vérifier l'information médicale générée avant de l'utiliser.

## Cette semaine

Choisissez une seule catégorie (comptes rendus, fiches ou messages) et traitez-la entièrement cette semaine avec l'assistant. Une catégorie maîtrisée vaut plus que cinq essayées.
