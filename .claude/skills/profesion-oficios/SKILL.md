---
name: profesion-oficios
description: Le quotidien d'un électricien, plombier, chauffagiste, peintre, réparateur d'électroménager, jardinier ou de tout artisan qui intervient à domicile, avec son assistant. Répondre sur WhatsApp pendant qu'il est en intervention, un devis rapide avec fournitures et main-d'œuvre, organiser et confirmer les interventions, le message « je suis en route », se faire payer à la fin du chantier, la garantie du travail, les rappels d'entretien, les avis et les photos avant après. Elle s'active avec empezar quand le métier est artisan.
---

# Artisans : le téléphone répond pendant que vous travaillez

Ceux qui travaillent avec leurs mains ne peuvent pas répondre à WhatsApp toutes les cinq minutes, et chaque question sans réponse est un chantier que prend quelqu'un d'autre. L'assistant répond aux questions qui reviennent, monte le devis sur place, organise les interventions et vous rappelle de vous faire payer.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Exactement ce que vous faites et ce que vous ne faites pas (par exemple : installation oui, gros œuvre non).
- Zone d'intervention et coût du déplacement ou du diagnostic (et s'il est déduit des travaux).
- Prix de référence des travaux les plus courants (à l'heure, au point, au mètre, au forfait) et comment vous chiffrez les fournitures.
- Horaires, urgences (si vous en prenez et combien elles coûtent) et les jours où vous ne travaillez pas.
- La garantie que vous donnez et pour combien de temps.
- Qualification ou certification si votre métier l'exige (gaz, électricité, RGE).

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| « Vous prenez combien pour… ? » | `whatsapp/mis-respuestas.md` : prix de référence ou les 3 questions pour chiffrer |
| Devis | Prompt 1 : fournitures, main-d'œuvre, délai, ce qui n'est pas inclus, en 5 minutes depuis le téléphone |
| Interventions | Confirmation la veille ; « je suis en route » avec une heure estimée ; report |
| Urgences | La réponse qui dit si vous pouvez venir aujourd'hui et combien ça coûte |
| Se faire payer | À la fin : le message avec le total et les moyens de paiement ; `cobros.csv` s'il reste un solde |
| Garantie | Le texte que vous envoyez à la fin, avec ce qu'elle couvre |
| Entretien | Rappel à [6/12] mois (entretien de chaudière, nettoyage de cuve, taille) |
| Avis et photos | `plantillas/resenas.md` ; avant après pour les réseaux, avec autorisation |

## Prompts prêts à l'emploi

**1 · Un devis depuis le téléphone**
> Devis pour [travail, par exemple : remplacement du tableau électrique d'un T3], à [secteur]. Avec mes prix de référence : main-d'œuvre [à l'heure / au forfait], fournitures [liste avec prix approximatif ou « à chiffrer »], durée estimée, ce qui est inclus et ce qui ne l'est pas (maçonnerie, peinture, évacuation des gravats), garantie, moyen de paiement. Ça doit bien se lire sur un téléphone : 10 lignes.

**2 · Les 3 questions pour chiffrer**
> Pour [type de travail], quelles 3 questions dois-je poser au client sur WhatsApp pour lui donner un prix sans me déplacer ? (dimensions, état actuel, photos qu'il doit m'envoyer). Écris-les comme je les enverrais.

**3 · Expliquer le problème au client**
> J'ai trouvé [problème technique]. Explique-le au client sans jargon : ce qui se passe, pourquoi, quel est le risque si on ne répare pas, les options (dépannage rapide / solution durable) avec un prix approximatif pour chacune. 6 lignes, sans lui faire peur.

**4 · Une réclamation ou quelque chose qui a lâché**
> Le client signale [problème] après l'intervention du [date]. Ma garantie couvre [de la fiche]. Rédige la réponse : reconnaître, dire si c'est couvert par la garantie et ce que je vais faire (je passe le [jour], sans frais), ou si ce n'est pas couvert, pourquoi et combien ça coûte. Calme et clair.

**5 · Des publications de chantier pour les réseaux**
> Avec ces photos avant après de [travail], rédige la publication : quel problème il y avait, ce que nous avons fait, combien de temps ça a pris, un conseil pour que ça ne se reproduise pas. 4 lignes, sans prix, avec l'autorisation du client.

## Messages types

- **Demande :** « Bonjour ! Oui, je fais [travail]. Pour vous donner un prix, j'ai besoin de : [les 3 questions]. Si vous préférez, je peux passer voir : le déplacement est à [montant] et il est déduit si nous faisons les travaux. »
- **Hors zone :** « Merci pour votre message. [Secteur] est en dehors de ma zone ; je vous conseille de chercher quelqu'un de proche. Bonne continuation ! »
- **Confirmation d'intervention :** « Je confirme demain, [jour], entre [heure] et [heure] au [adresse]. Je vous préviens quand je pars. »
- **En route :** « Je suis en route, j'arrive dans [minutes] environ. »
- **Urgence :** « Je peux passer aujourd'hui à [heure]. Une urgence hors horaires a un supplément de [montant]. Ça vous va ? »
- **À la fin :** « C'est terminé : [ce qui a été fait]. Total : [montant]. Vous pouvez régler par [moyens]. La garantie est de [durée] et couvre [quoi]. Merci ! »
- **Entretien :** « Bonjour [nom], ça fait [6] mois depuis [le travail]. Il serait bon de faire [entretien] pour que tout continue de bien marcher. On fixe une date ? »

## Ce qui ne se fait jamais

- **Prix :** ceux de référence de la fiche ; un prix ferme seulement après avoir vu le chantier ou avec des photos. Le bot ne fixe jamais un prix tout seul. Pour les travaux, un devis écrit avant de commencer.
- **Sécurité :** aucune consigne pour que le client « répare lui-même » le gaz ou l'électricité. S'il le demande, la réponse, c'est l'intervention.
- **Qualifications :** les travaux qui exigent une qualification (gaz, certaines installations électriques) sont validés par le professionnel qualifié ; l'assistant ne délivre pas d'attestations.
- Ne pas promettre une heure que vous ne tiendrez pas : mieux vaut un vrai créneau.
- Photos du domicile des clients sur les réseaux seulement avec autorisation et sans montrer où ils habitent.

## Cette semaine

Préparez les réponses rapides WhatsApp avec vos 5 travaux les plus demandés et les 3 questions pour chiffrer. Comptez combien de questions vous avez réglées en intervention sans vous arrêter.
