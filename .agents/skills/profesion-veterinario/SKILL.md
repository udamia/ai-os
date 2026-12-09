---
name: profesion-veterinario
description: Le quotidien d'une clinique vétérinaire, d'un salon de toilettage ou d'une animalerie avec cabinet vétérinaire, avec son assistant, pour l'administratif et la communication. Rendez-vous et rappels de vaccins et de vermifuges, consignes au propriétaire après la consultation, devis de chirurgie et de traitement par étapes, encaissements, réponses WhatsApp (urgences, horaires, prix), fiches pour les propriétaires, avis et contenu. Elle s'active avec empezar quand le métier est vétérinaire. Jamais de diagnostic par message.
---

# Clinique vétérinaire : des rappels qui font revenir les patients et un WhatsApp qui n'interrompt pas la consultation

Dans une clinique vétérinaire, l'agenda, c'est l'activité : vaccins, vermifuges, contrôles. L'assistant tient cet agenda, répond aux questions qui reviennent et prépare des devis que les propriétaires comprennent. **Le travail clinique est le vôtre : jamais de diagnostic sur WhatsApp.**

## Ce que je dois savoir de votre activité (demandé par `empezar`)

- Prestations et prix : consultation, vaccins, vermifuges, stérilisation et castration, chirurgies courantes, toilettage, hospitalisation, visites à domicile, identification.
- Horaires, gardes ou urgences (si vous en prenez et combien elles coûtent ; sinon, vers où vous orientez).
- Le protocole sanitaire que vous suivez (calendrier de vaccination par espèce et par âge) pour les rappels.
- Moyens de paiement, paiement en plusieurs fois pour les chirurgies, acompte.
- Les consignes après consultation que vous répétez le plus (après une chirurgie, antiparasitaires, alimentation).

## Le travail de tous les jours

| Tâche | Comment l'assistant la fait |
|---|---|
| Rappels de vaccins et de vermifuges | `clientes-privado/seguimiento.csv` par patient (nom de l'animal et du propriétaire) : `proximo_paso` = « vaccin X », `fecha_proximo` ; le point du matin les fait remonter et le message part en brouillon |
| Rendez-vous | Confirmation la veille ; toilettage avec heure de récupération |
| Après la consultation | Prompt 1 : des consignes claires pour le propriétaire, dès qu'il sort |
| Devis de chirurgie ou de traitement | Prompt 2 : par étapes, ce qui est inclus, plan de paiement |
| Urgences sur WhatsApp | Le modèle : quoi faire maintenant et où aller ; jamais de diagnostic |
| Fiches pour les propriétaires | Prompt 3 : une fiche par sujet (nouveau chiot, animal âgé, chaleurs, feux d'artifice) |
| Encaissements | `cobros.csv` |
| Avis et réseaux sociaux | `plantillas/resenas.md` ; `contenido-organico` avec les patients (avec l'autorisation du propriétaire) |

## Prompts prêts à l'emploi

**1 · Consignes après la consultation**
> Rédige les consignes pour le propriétaire après [stérilisation ou castration / vaccination / traitement X] de [espèce, âge] : quoi faire pendant les premières 24 à 48 heures, traitement avec les horaires [entre crochets, je les remplis], quoi donner à manger, ce qui est normal, les signes pour appeler tout de suite et le numéro. Ton rassurant, 10 lignes au maximum, pour WhatsApp.

**2 · Un devis que le propriétaire comprend**
> Prépare le devis de [intervention] pour [espèce, taille, âge] avec mes prix : ce qui est inclus (bilan préopératoire, anesthésie, hospitalisation, médicaments, contrôles), ce qui ne l'est pas, combien de visites, plan de paiement [de la fiche], et ce qui se passe si quelque chose survient pendant l'intervention. Langage clair, sans faire peur, sans minimiser. Une page.

**3 · Des fiches pour les propriétaires**
> Explique [sujet, par exemple : comment préparer la maison pour un chiot / s'occuper d'un chien âgé / le coup de chaleur / la peur des feux d'artifice] pour un propriétaire sans connaissances préalables : 5 conseils pratiques, 3 erreurs fréquentes, les signes d'alerte et quand venir consulter. Une fiche, ton sympathique. Pas de consignes de médicaments.

**4 · Plan de rappels**
> Avec le protocole sanitaire que je te donne [vaccins et vermifuges par espèce et par âge], fais le tableau des rappels : quoi, quand (semaines ou mois après le précédent), et le court message pour le propriétaire pour chacun. Je le charge dans seguimiento.csv par patient.

**5 · Faire revenir les patients**
> Rédige deux messages pour des propriétaires qui ne sont pas venus depuis plus de 12 mois : un pour le bilan annuel avec vaccin, un autre pour quelqu'un qui a laissé un traitement inachevé. Courts, avec de l'affection pour l'animal (utilise son nom), sans pression, avec une proposition de rendez-vous.

## Messages types

- **Rendez-vous :** « Bonjour ! Nous avons rendez-vous pour [nom de l'animal] le [jour] à [heure]. Merci de l'amener [à jeun / en laisse / dans sa caisse de transport]. Pouvez-vous confirmer ? »
- **Rappel de vaccin :** « Bonjour [nom], c'est le moment du vaccin [X] pour [animal] cette semaine. On prend rendez-vous ? C'est [prix]. »
- **Urgence sur WhatsApp :** « Si [animal] [symptôme grave], n'attendez pas : amenez-le maintenant au [adresse] ou allez à [clinique vétérinaire de garde]. Je ne peux pas l'examiner par message. En chemin : [une consigne générale et sans risque, comme le garder calme et au chaud]. »
- **Toilettage :** « [Animal] est prêt, vous pouvez venir le chercher à partir de [heure]. C'est [prix], paiement par [moyens]. »
- **Après la consultation :** « Voici les consignes pour [animal] : [prompt 1]. Si quelque chose vous semble anormal, écrivez-moi. »

## Ce qui ne se fait jamais

- **Jamais de diagnostic ni de médicament sur WhatsApp ou par l'assistant.** Doses, médicaments et traitements sont les vôtres, en consultation.
- **Les données des propriétaires seulement dans `clientes-privado/`.** Le nom de l'animal peut s'utiliser dans les messages ; le nom et l'adresse du propriétaire, pas sur les réseaux sociaux.
- Urgences : le bot les transmet immédiatement (la liste rouge de `whatsapp/flujos/` comprend « saigne », « ne respire pas », « convulsions », « empoisonné », « renversé par une voiture ») ; c'est une personne qui répond.
- Publicité : pas de photos de patients sans l'autorisation du propriétaire, pas de promesses de guérison.
- C'est vous qui signez les ordonnances et les certificats (vaccination, passeport européen pour voyager) ; l'assistant prépare le format.

## Cette semaine

Chargez dans `seguimiento.csv` les prochains vaccins des patients du mois. Le point du matin vous dit chaque jour qui relancer.
