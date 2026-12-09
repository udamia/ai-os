---
name: whatsapp
description: Fait répondre WhatsApp avec les prix, les horaires et la façon de parler de la fiche de l'activité. Utilise-la quand quelqu'un dit « prépare mes réponses WhatsApp », « un WhatsApp qui répond tout seul », « message d'accueil », « réponses rapides », « je veux un bot WhatsApp », « prépare la fiche du scénario », « fais le prompt du bot ». Le niveau 1 écrit whatsapp/mis-respuestas.md ; le niveau 2, la fiche du scénario pour Make, Zapier ou n8n ; le niveau 3, le prompt du bot avec Claude. Elle ne connecte pas de comptes et ne manipule pas de jetons.
---

# Le WhatsApp qui répond

Lis d'abord `whatsapp/LEEME.md` (les trois niveaux) et `contexto/ficha-del-negocio.md`. Si la fiche a des [crochets] dans les prix, les horaires ou les questions fréquentes, arrête-toi et demande d'abord ces informations : un bot avec des trous invente.

## Niveau 1 · « Prépare mes réponses WhatsApp »

1. Lis `contexto/voz.md` (vouvoiement ou tutoiement, ton, salutation, mots qu'on n'utilise pas) et le vrai message qui y est collé.
2. Remplis tout `whatsapp/mis-respuestas.md` : profil, accueil, message d'absence et le tableau des réponses rapides. Règles :
   - Chaque réponse, 2 à 5 lignes. Elle se lit sur un téléphone. Un émoji au plus, et seulement si la voix en utilise.
   - **Prix :** seulement ceux de la fiche. Les « indicatifs » se donnent en « à partir de ». S'il n'y a pas de prix, `/precios` explique comment se font les devis et en combien de temps.
   - **Raccourcis :** un mot, sans accents ni espaces. Les questions fréquentes de la fiche remplacent `/faq1`… par un raccourci qui les nomme (`/parking`, `/mutuelle`).
   - Ce que la fiche passe à une personne n'a pas de réponse automatique autre que `/reclamo` ou `/nose`.
   - Pas de « cher client », pas de promesses, pas de diagnostics.
3. Montre l'accueil, le message d'absence et 3 réponses, et demande : « Est-ce que ça vous ressemble ? Dites-moi ce que vous changeriez. » Ajuste et enregistre.
4. Explique comment les coller (`whatsapp/LEEME.md`, niveau 1, étapes 1 à 7) en 5 lignes, et que la vidéo 1 le montre.
5. Note dans `decisiones/registro.md` : « [date] · Réponses WhatsApp v1 faites à partir de la fiche ».

## Niveau 2 · « Prépare la fiche du scénario »

Écris `whatsapp/flujos/ficha-del-flujo.md` avec :

1. **Le tableau des branches :** pour chaque réponse rapide, les mots-clés en minuscules et sans accents (au moins 5 par branche, avec les variantes que les gens utilisent : « combien », « prix ? », « c'est combien », « vous prenez combien »).
2. **Le texte exact** de chaque réponse (copié de `mis-respuestas.md`).
3. **La liste rouge :** les mots auxquels on ne répond pas automatiquement (reclamation, remboursement, arnaque, urgent, douleur, plainte…) et ce que fait le scénario (alerte urgente).
4. **Les champs du tableau :** les noms de colonnes de `plantillas/seguimiento-clientes.csv`, pour que le scénario écrive comme le point du matin.
5. **Quelle alerte reçoit le responsable** et où (Telegram, e-mail ou tableau), selon ce qu'il utilise déjà (`contexto/sobre-mi.md`).

Ensuite, s'il le demande, guide-le dans `whatsapp/flujos/flujo-faq.md` bloc par bloc. **Les jetons, identifiants et clés se collent dans Make, Zapier ou n8n ; s'il en colle un dans la conversation, dis-lui de l'effacer de là et de le changer dans Meta** (un jeton passé dans une conversation est considéré comme fuité).

## Niveau 3 · « Fais le prompt du bot »

1. Remplis `whatsapp/flujos/prompt-del-bot.md` avec la fiche. Le bloc « LES SEULES CHOSES QUE TU SAIS » ne contient que ce qui est dans la fiche, mot pour mot.
2. Teste-le toi-même : prends 15 messages de clients (inventés mais réalistes, sans noms), réponds comme le ferait le prompt et montre le tableau message → réponse ou DERIVAR (transférer à une personne). Ceux qui ne sont pas dans la fiche et les pièges doivent donner DERIVAR.
3. Explique la semaine en mode fantôme et la limite de dépense de la clé (`apis/LEEME.md`). Cet assistant ne demande pas la clé et elle ne se garde pas ici.

## Entretien

- « J'ai changé les prix » → mets d'abord à jour la fiche, puis régénère `mis-respuestas.md` et, s'ils existent, `ficha-del-flujo.md` et `prompt-del-bot.md`. Dis quelles réponses ont changé.
- Une fois par mois : « quelles nouvelles questions sont arrivées ? » → on les ajoute à la fiche et aux réponses.

## Ce que cette Skill ne fait pas

- Elle ne lit pas WhatsApp et n'envoie pas de messages : il n'y a pas de connecteur. C'est vous qui voyez ce qui arrive (ou le scénario du niveau 2 qui vous prévient).
- Elle ne crée pas de comptes chez Meta ou Make. Elle guide, elle n'opère pas.
- Elle n'invente ni prix ni conditions.
