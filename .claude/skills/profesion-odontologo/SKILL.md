---
name: profesion-odontologo
description: Le quotidien d'un chirurgien-dentiste ou d'un centre dentaire avec son assistant, pour l'administratif et la communication. Devis de traitement par étapes, rappels de rendez-vous et de contrôle, consignes après les soins, mutuelles et prises en charge, paiements en plusieurs fois, faire revenir les patients, avis. Elle s'active avec empezar quand le métier est dentiste. Jamais de diagnostic par message.
---

# Dentaire : le cabinet qui ne perd ni rendez-vous ni devis

Ce qui se perd le plus dans un cabinet dentaire : les devis qui ne sont pas acceptés parce qu'ils n'ont pas été compris, les rendez-vous non confirmés et les contrôles que personne ne rappelle. Les trois sont de l'administratif, et l'assistant s'en charge.

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Principaux soins avec les prix de la fiche (détartrage, soins de caries, dévitalisations, prothèses, implants, orthodontie, blanchiment) et ceux qui se font par étapes.
- Moyens de paiement et paiement en plusieurs fois, acompte, ce qui est pris en charge par l'Assurance Maladie et les mutuelles, et les accords préalables qui prennent du temps.
- Les contrôles réguliers que vous prescrivez (tous les 6 mois, chaque réglage d'orthodontie).
- Les consignes après soins que vous répétez sans cesse (extraction, blanchiment, chirurgie).
- Combien de rendez-vous se perdent chaque semaine sans prévenir.

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Devis de traitement | Prompt 1 : par étapes, ce que comprend chacune, les alternatives, le plan de paiement, en langage clair ; le devis officiel que vous remettez reste le document qui fait foi |
| Rendez-vous | Rappel la veille avec confirmation ; report ; une liste d'attente pour les créneaux libérés |
| Après les soins | Prompt 2 : les consignes sur WhatsApp dès que le patient sort du cabinet |
| Contrôles | Prompt 3 : le message aimable de relance à 6 mois |
| Mutuelles | Le message sur la prise en charge et le délai ; le courrier à l'organisme en brouillon |
| Paiements en plusieurs fois | `cobros.csv` avec chaque échéance et sa date ; une relance aimable |
| Devis non accepté | Relance à 7 jours : « avez-vous des questions ? » |
| Avis | `plantillas/resenas.md` à la fin d'un long traitement |

## Prompts prêts à l'emploi

**1 · Un devis qui se comprend**
> Prépare l'explication du devis de [traitement, par exemple : réhabilitation avec deux implants] pour un patient adulte, avec les prix de ma fiche. Par étapes : ce qui se fait à chacune, combien de séances, ce qui est inclus et ce qui ne l'est pas (matériaux, radios, contrôles). Les alternatives s'il y en a (plus abordable, plus durable). Plan de paiement avec [moyens et échéances de la fiche]. Langage clair, sans jargon, une page. Termine par la prochaine étape.

**2 · Consignes après les soins**
> Rédige les consignes après [une extraction / un blanchiment / la pose d'un appareil / une chirurgie] à envoyer sur WhatsApp dès que le patient sort : quoi faire pendant les premières 24 heures, quoi manger et quoi éviter, ce qu'il est normal de ressentir, les signes pour appeler tout de suite et le numéro. Ton rassurant, 10 lignes au maximum, avec des émojis seulement comme puces.

**3 · Faire revenir les patients**
> Rédige trois versions d'un message pour les patients qui ne sont pas venus depuis plus de [6/12] mois : une pour un contrôle de routine, une pour quelqu'un qui a laissé un traitement en cours, une pour quelqu'un qui a reçu un devis sans l'accepter. Court, aimable, sans pression, avec une proposition de rendez-vous concrète.

**4 · Expliquer un traitement au patient**
> Explique à un patient sans connaissances dentaires ce qu'est [traitement] et pourquoi je le recommande : ce qui se passe si on ne le fait pas, ce qu'il ressent pendant et après, combien de séances, combien de temps dure le résultat. Avec une comparaison de la vie courante. Sans lui faire peur, sans minimiser. 8 lignes.

**5 · Courrier à la mutuelle**
> Rédige un brouillon de courrier à [mutuelle ou organisme] pour une demande de prise en charge de [acte], avec les informations formelles [entre crochets] et sans données de patient. Ton formel. Dis-moi quels documents ils demandent habituellement.

## Messages types

- **Rappel :** « Bonjour [nom], nous vous attendons demain, [jour] à [heure], pour [soin]. [Consigne préalable s'il y en a une]. Si vous ne pouvez pas venir, merci de nous prévenir [24 h] avant pour que nous donnions le créneau à un autre patient. Pouvez-vous confirmer ? »
- **Devis envoyé :** « Voici le devis pour [traitement], par étapes. Pour toute question sur les étapes ou les échéances, nous pouvons en parler. Il est valable jusqu'au [date]. »
- **Douleur sur WhatsApp :** « Je comprends. Je ne peux pas vous examiner par message : j'ai besoin de vous voir. J'ai des rendez-vous [options]. Si la douleur est très forte ou si un gonflement augmente, venez aujourd'hui à [horaires d'urgence] ou appelez le 15, qui vous orientera vers le dentiste de garde. »
- **Échéance en retard :** « Petit rappel pour l'échéance [n] de [traitement], d'un montant de [montant], qui était due le [date]. Vous pouvez la régler par [moyens]. Merci. »

## Ce qui ne se fait jamais

- **Jamais de données identifiantes de patients** dans l'assistant ni dans ce dossier (en dehors de `clientes-privado/`) : nom, numéro de sécurité sociale, dossier, radios avec nom.
- **Jamais de diagnostic ni de consigne de soin par WhatsApp ou par l'assistant.** Les douleurs et les urgences vont à une personne, le jour même.
- L'assistant prépare le devis à partir de vos indications de traitement ; le plan de traitement est le vôtre.
- Publicité : seulement ce que permettent votre ordre et la loi ; pas d'« avant après » de patients sans consentement écrit, pas de promesses (« sourire parfait garanti »), pas de prix promotionnels qui ne sont pas tenus.
- Vous validez une fois les consignes après soins ; ensuite, elles servent de modèle.

## Cette semaine

Envoyez le rappel avec confirmation à chaque rendez-vous de la semaine. Comptez combien se perdent par rapport à la semaine dernière.
