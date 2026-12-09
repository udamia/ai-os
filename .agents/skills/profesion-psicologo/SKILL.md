---
name: profesion-psicologo
description: Le quotidien d'un psychologue ou d'un thérapeute avec son assistant, seulement pour l'administratif et la communication. Rendez-vous et rappels, politique d'annulation, supports de psychoéducation, notes de séance organisées sans identifiants, rapports pour des tiers en brouillon, bibliographie, honoraires et remboursements. Elle s'active avec empezar quand le métier est psychologue. Jamais de diagnostic, jamais de contenu de séance identifiable.
---

# Psychologie et thérapie : le cabinet en ordre, le secret intact

L'assistant vous retire l'administratif (rendez-vous, rappels, encaissements, supports) et vous aide à mieux écrire (psychoéducation, brouillons de rapports). **Le travail clinique est le vôtre, et le secret professionnel s'applique aussi face à un outil.**

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Format (au cabinet, en ligne, les deux), durée des séances et fréquence habituelle.
- Tarif de la séance, politique d'annulation (combien de temps avant, ce qui est facturé) et si vos patients ont des remboursements (mutuelle, dispositif Mon soutien psy si vous y participez).
- Les supports que vous expliquez souvent (ce qu'est l'anxiété, l'hygiène du sommeil, à quoi s'attendre d'une thérapie).
- Comment vous tenez aujourd'hui votre agenda et vos encaissements.
- Ce qu'on vous demande par message et qui n'est pas approprié (soutien en crise hors séance, diagnostics, attestations urgentes) et quel protocole vous avez.

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Rendez-vous | Rappel la veille, confirmation, report, dans `whatsapp/mis-respuestas.md` |
| Annulations | Le message avec la politique de la fiche, aimable et ferme |
| Supports de psychoéducation | Prompt 1 : en langage simple, avec « quoi faire » et « quand chercher de l'aide tout de suite » |
| Notes de séance | Prompt 2 : organise **vos** notes, sans noms, sans rien ajouter ; vous les rangez là où elles doivent être, jamais dans ce dossier |
| Rapports pour des tiers (école, organisme, tribunal) | Prompt 3 : structure et rédaction en brouillon ; c'est vous qui écrivez le contenu clinique |
| Honoraires et remboursements | `cobros.csv`, relance mensuelle, les informations que demande l'organisme |
| Première consultation | Le message de cadre : à quoi s'attendre, durée, honoraires, annulation |
| Formation continue | Prompt 4 : résumé d'article avec ses limites |

## Prompts prêts à l'emploi

**1 · Supports de psychoéducation**
> Explique [sujet, par exemple : ce qu'est une crise de panique et quoi faire sur le moment / comment accompagner un adolescent qui ne veut pas parler] avec un langage simple et chaleureux, pour [un patient adulte / une famille / un adolescent]. Format : ce qui se passe (sans jargon), ce qui aide, ce qui n'aide pas, quand chercher de l'aide immédiate et où. Ni diagnostics ni promesses. Une version d'une page et une version de 5 lignes pour un message.

**2 · Organiser des notes de séance (sans identifiants)**
> Organise ces notes à moi (sans le nom ni aucune donnée qui identifie la personne) dans le format que j'utilise : [motif de la séance, ce qui a été travaillé, observations, suite]. N'ajoute rien qui ne soit pas dans mes notes, n'interprète pas et ne pose pas de diagnostic : contente-toi d'organiser et d'écrire clairement. Notes : [coller anonymisées]

Ce qui en sort va dans votre système de dossiers patients, jamais dans ce dossier ni dans `trabajos/`.

**3 · Rapport pour un tiers (structure en brouillon)**
> Je dois écrire un rapport pour [une école / un organisme / un tribunal] sur un suivi thérapeutique. Donne-moi la structure et la rédaction formelle avec des [crochets] là où va le contenu clinique, que j'écris moi-même. Inclus ce que ce destinataire demande habituellement, ce qu'il vaut mieux laisser de côté à cause du secret professionnel, et quel consentement il me faut avant de l'envoyer.

**4 · Résumé de bibliographie**
> Je joins un article. Résume-le : question, méthode et échantillon, résultats avec les chiffres, limites (celles des auteurs et celles que tu vois), et quelle implication pratique il a pour le travail clinique et lesquelles il n'a pas. Si le résumé exagère, dis-le-moi.

**5 · Le cadre de la première consultation**
> Rédige le message que j'envoie avant la première consultation : ce qui se passera à la première séance, durée, honoraires et moyen de paiement [de la fiche], politique d'annulation, confidentialité et ses limites, et comment me joindre entre les séances. Ton chaleureux et clair, sans jargon. 10 lignes au maximum.

## Messages types

- **Rappel :** « Bonjour [nom], petit rappel de notre séance demain, [jour] à [heure]. Si vous devez la déplacer, prévenez-moi [24 h] avant, comme convenu. À demain ! »
- **Annulation tardive :** « Je comprends, ça arrive. Comme nous l'avions vu au début, les annulations moins de [24 h] avant sont facturées [selon la fiche]. Si vous voulez, nous pouvons trouver un autre créneau cette semaine. »
- **Message de crise hors séance :** [le protocole que vous définissez : un bref soutien, le rappel des ressources d'urgence (en France, le 3114 pour la prévention du suicide, le 15 ou le 112), la proposition du prochain rendez-vous disponible. L'assistant le rédige à partir de vos consignes ; il ne l'improvise jamais.]
- **Demande de diagnostic ou d'attestation par message :** « C'est quelque chose que nous travaillons en séance, où je peux l'évaluer de façon responsable. J'ai des rendez-vous [options]. »

## Ce qui ne se fait jamais

- **Jamais de contenu de séance identifiable** dans l'assistant, dans ce dossier ni dans les messages. Les notes s'anonymisent d'abord ; ce qui en sort va dans votre système de dossiers patients.
- **Jamais de diagnostic, d'évaluation ni d'orientation clinique** de la part de l'assistant ou par WhatsApp.
- **Jamais de soutien en crise par le bot WhatsApp :** tout signe de risque va à une personne et au protocole d'urgence. Dans `whatsapp/flujos/`, les mots de risque sont dans la liste rouge qui transmet le message immédiatement.
- Les rapports pour des tiers demandent un consentement et respectent le secret : l'assistant fait la structure ; le contenu est le vôtre.
- Publicité : seulement ce que permettent votre code de déontologie et la loi. Pas de témoignages de patients, pas de promesses (« vous allez guérir »), pas de techniques présentées comme des miracles.

## Les 3 erreurs les plus fréquentes

1. Coller des notes avec le nom du patient « parce que c'est plus rapide ».
2. Laisser le bot WhatsApp répondre à quelqu'un en crise.
3. Envoyer un rapport à un tiers sans consentement écrit.

## Cette semaine

Mettez en place les rappels, les confirmations et la politique d'annulation dans `whatsapp/mis-respuestas.md`. Mesurez combien de séances se perdent cette semaine par rapport à la semaine dernière.
