# Mes réponses WhatsApp

La Skill `whatsapp` la remplit à partir de `contexto/ficha-del-negocio.md`. Tout dans votre ton (`contexto/voz.md`). Chaque réponse est courte : 2 à 5 lignes, un émoji au plus. Si quelque chose change dans la fiche de l'activité, demandez « mets à jour mes réponses ».

## Profil professionnel

- **Nom :** [nom de l'activité]
- **Description (jusqu'à 139 caractères) :** [ce que vous faites et pour qui, en une phrase]
- **Catégorie :** [la plus proche dans la liste de WhatsApp]
- **Adresse :** [ou « service en ligne »]
- **Horaires :** [de la fiche de l'activité]
- **Site web ou réseaux sociaux :** [de la fiche de l'activité]

## Message d'accueil

> [Salutation habituelle]. Je suis [prénom], de [nom de l'activité]. Dites-moi comment je peux vous aider et je vous réponds au plus vite. Pour aller plus vite : 1️⃣ prix · 2️⃣ horaires et adresse · 3️⃣ prendre rendez-vous / demander un devis.

## Message d'absence

> Bonjour ! Merci pour votre message à [nom de l'activité]. Nous sommes fermés en ce moment ([horaires de la fiche de l'activité]). Laissez-moi votre question et je vous réponds [à la première heure le prochain jour ouvré]. Si c'est urgent : [que faire, ou « écrivez-nous quand même et nous regardons dès que possible »].

## Réponses rapides (raccourci → texte)

| Raccourci | Quand | Texte |
|---|---|---|
| `/precios` | On demande combien ça coûte | [Liste courte des prestations à prix « fixe » de la fiche de l'activité. Prix indicatifs : « à partir de ». Pour finir : « Voulez-vous que je vous prépare un devis personnalisé ? »] |
| `/horarios` | Les horaires | [horaires de la fiche de l'activité] |
| `/ubicacion` | Où vous êtes | [adresse + « je vous envoie la localisation » ou « nous travaillons en ligne / nous nous déplaçons dans le secteur X »] |
| `/turno` | On veut un rendez-vous ou une visite | [Demandez 2 ou 3 choix de jour et d'heure, ou votre lien de réservation si vous en avez un. « Je vous confirme dès que c'est noté. »] |
| `/presupuesto` | On demande un devis | [Les 3 questions dont vous avez besoin pour donner un prix. « Avec ça, je vous envoie le devis sous [délai]. »] |
| `/pago` | Comment payer | [moyens de paiement et acompte de la fiche de l'activité] |
| `/datos` | Coordonnées bancaires pour un virement | [IBAN, titulaire du compte ; seulement si vous avez l'habitude de les donner par WhatsApp] |
| `/faq1` | [question fréquente 1] | [réponse] |
| `/faq2` | [question fréquente 2] | [réponse] |
| `/faq3` | [question fréquente 3] | [réponse] |
| `/faq4` | [question fréquente 4] | [réponse] |
| `/faq5` | [question fréquente 5] | [réponse] |
| `/confirmo` | Vous confirmez un rendez-vous ou un travail | [« C'est noté : nous avons rendez-vous le [jour] à [heure] à [lieu]. Si quelque chose change, prévenez-moi [24 h] avant. »] |
| `/recordatorio` | La veille | [« Petit rappel : demain, [jour], à [heure], nous avons [rendez-vous/visite]. C'est toujours bon pour vous ? »] |
| `/cobro` | Un paiement arrive à échéance | [modèle de `plantillas/tareas.md`, adapté] |
| `/seguimiento` | Vous avez envoyé un devis sans réponse | [« Bonjour [nom], avez-vous pu regarder le devis ? Si vous avez des questions, nous pouvons en parler. Il est valable jusqu'au [date]. »] |
| `/gracias` | Vous avez terminé un travail | [remerciement + demande d'avis de `plantillas/resenas.md`] |
| `/nose` | Vous ne connaissez pas la réponse | [« Bonne question. Je vérifie et je vous réécris très vite, d'accord ? »] |
| `/reclamo` | Quelqu'un se plaint | [« Je suis désolé que cela se soit passé ainsi. Dites-moi exactement ce qui s'est passé et nous réglons ça aujourd'hui. » Et vous prenez la suite à la main.] |

Les raccourcis peuvent porter des noms en français si vous préférez (`/prix`, `/horaires`…) : changez-les ici et dans WhatsApp Business en même temps.

## Ce que l'assistant n'écrit pas ici

- Des prix absents de la fiche de l'activité.
- Des promesses de résultats, des délais qui ne dépendent pas de vous, des diagnostics.
- Des données de clients.
