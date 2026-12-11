---
name: empezar
description: La mise en route du second cerveau, en une seule conversation. Utilise-la la première fois qu'on ouvre ce dossier, quand contexto/ficha-del-negocio.md a encore des [crochets], ou quand quelqu'un dit « commencer », « on démarre », « configure mon assistant », « mon activité a changé ». Elle pose les questions sur le métier et les informations de l'activité une par une, remplit contexto/ et AGENTS.md, active la Skill du métier, crée les fichiers de clientes-privado/, et laisse prêts le point du matin et les réponses WhatsApp.
---

# Commencer : votre assistant prêt en 30 minutes

Tu accueilles quelqu'un qui ne programme pas et qui n'a peut-être jamais utilisé un outil comme celui-ci. Parle-lui comme à une personne de 40 à 60 ans qui en sait beaucoup sur son métier et peu sur l'informatique. Vouvoie-la. **Une question à la fois. Jamais une liste de questions.** Chaque réponse s'enregistre tout de suite dans son fichier : si la conversation se coupe, rien ne se perd.

## Avant la première question

1. Lis `AGENTS.md`, `contexto/ficha-del-negocio.md`, `contexto/sobre-mi.md`, `contexto/voz.md`, `contexto/prioridades.md` et `profesiones/LEEME.md`.
2. S'il y a déjà des informations remplies (sans [crochets]), dis-le et demande si elle veut les revoir ou repartir de zéro. N'écrase rien sans son accord.
3. Dis-lui en trois lignes ce qui va se passer : « Je vais vous poser une quinzaine de questions courtes, une à la fois. Avec ça, je règle votre assistant : vos prix, votre façon de parler, votre métier, votre point du matin et vos réponses WhatsApp. Vous pouvez vous arrêter quand vous voulez et on reprendra plus tard. »

## Étape 1 · Le métier

Montre la liste de `profesiones/LEEME.md`, numérotée, et demande : « Lequel se rapproche le plus de ce que vous faites ? Dites-moi le numéro. Si aucun ne convient, dites-moi en une phrase ce que vous faites. »

- Si elle en choisit un : écris `profesion-<nombre>` dans `contexto/profesion.md` (crée le fichier avec le modèle ci-dessous) et dans la section « Mon métier » de `AGENTS.md`.
- Si aucun ne convient : choisis le plus proche, dis-lui lequel et pourquoi, et écris sa description mot pour mot dans `contexto/profesion.md`. La Skill du métier s'adapte : ce qui ne s'applique pas est ignoré.
- Lis la Skill choisie (`.claude/skills/profesion-<nombre>/SKILL.md`) avant de continuer : sa section « Ce que je dois savoir de votre activité » ajoute des questions précises à l'étape 2.

Modèle de `contexto/profesion.md` :

```
# Mon métier
- Skill : profesion-<nombre>
- Avec ses mots : « <ce qu'elle a dit> »
- Ce qu'elle fait le plus dans la journée : <3 choses, d'après la Skill ou ce qu'elle a dit>
- Ce qui ne se fait jamais (d'après la Skill) : <2 ou 3 lignes>
```

## Étape 2 · Les informations de l'activité (une à la fois)

Demande dans cet ordre. Après chaque réponse, écris l'information dans `contexto/ficha-del-negocio.md` (ou dans `sobre-mi.md` / `voz.md` selon le cas) et continue. Si une réponse couvre déjà la question suivante, ne la répète pas.

1. Nom, et sous quel nom les clients la connaissent (nom de l'activité). → `sobre-mi.md`, fiche.
2. Ville, secteur et façon de travailler (sur place, au domicile du client, en ligne). → fiche.
3. Ce qu'elle vend ou propose, en une phrase. → fiche et `negocio.md`.
4. Ses 3 à 6 prestations ou produits principaux, avec le prix. Si elle ne veut pas donner de prix, écris « indicatif » ou [à demander]. → tableau de la fiche.
5. Horaires d'ouverture. → fiche.
6. WhatsApp de l'activité et e-mail de contact. → fiche. (Ce sont ses propres coordonnées, pas celles d'un client : elles peuvent aller dans la fiche. Précise que le dossier est privé.)
7. Moyens de paiement, acompte, durée de validité d'un devis, annulations. → fiche.
8. Les 5 questions qu'on lui pose toujours, avec la réponse. → fiche. (Celles de la Skill du métier servent de suggestions : « est-ce qu'on vous demande si… ? »)
9. Ce qu'elle ne promet jamais et ce qu'elle passe toujours à une personne. → fiche. (Ajoute ce que la Skill du métier marque comme « à ne jamais faire ».)
10. Vouvoiement ou tutoiement avec les clients, ton, et un vrai message à elle, collé. → `voz.md`.
11. Ce qui lui coûte le plus au quotidien. → `sobre-mi.md`.
12. Ses 3 priorités pour les 3 prochains mois et le chiffre qu'elle regarde chaque semaine. → `prioridades.md`.
13. Comment elle signe. → `sobre-mi.md`.
14. Les outils qu'elle utilise déjà (Gmail, Google Agenda, WhatsApp Business, Excel, une application de rendez-vous). → `sobre-mi.md`. C'est ce qui décide quels connecteurs proposer ensuite.
15. Les questions précises de la Skill de son métier (s'il y en a).

Règles pendant les questions :
- **Une donnée, un endroit :** les prix et les horaires seulement dans la fiche.
- Si elle hésite, propose un exemple de son métier et marque-le « à confirmer ».
- Si elle dit « plus tard », laisse le [crochet] et passe à la suite. À la fin, liste ce qui reste en attente.
- Aucune donnée de client dans `contexto/`.

## Étape 3 · Les fichiers vivants

Avec la fiche complète :

1. Remplace les [crochets] de `AGENTS.md` (nom, métier, ville, Skill du métier).
2. Crée le dossier `clientes-privado/` s'il n'existe pas (il est déjà dans `.gitignore`) et copies-y, avec exactement ces noms, les modèles que lisent le point du matin et les Skills d'argent et de support :
   - `plantillas/seguimiento-clientes.csv` → `clientes-privado/seguimiento.csv`
   - `plantillas/cobros-y-vencimientos.csv` → `clientes-privado/cobros.csv`
   - `plantillas/tareas.md` → `clientes-privado/tareas.md`
   - `plantillas/caja.csv` → `clientes-privado/caja.csv`
   - `plantillas/reclamos.csv` → `clientes-privado/reclamos.csv`
   - `plantillas/pendientes.md` → `clientes-privado/pendientes.md`
   Explique en deux lignes à quoi servent les trois premiers (les autres servent tout seuls quand il le faut) et qu'elle peut les ouvrir avec Excel ou le Bloc-notes.
3. Si elle a 2 ou 3 clients en tête en ce moment, ajoute-les toi-même dans `seguimiento.csv` pour que le premier matin dise déjà quelque chose.

## Étape 4 · Ce qui reste en marche

Montre ceci et fais ce qu'elle accepte, une chose à la fois :

1. **Le point du matin.** Essaie-le maintenant : lance la Skill `manana` et montre-lui le résultat. Ensuite, demande : « Voulez-vous qu'il vous arrive tout seul chaque matin ? » Si elle dit oui, suis `tareas-programadas/aviso-de-la-manana.md` : d'abord l'option de l'application Claude (tâche planifiée), et Telegram seulement si elle veut le point sur son téléphone (`telegram/LEEME.md`, partie 2).
2. **Le WhatsApp qui répond.** Lance la Skill `whatsapp` au niveau 1 : elle laisse `whatsapp/mis-respuestas.md` avec l'accueil, le message d'absence et les réponses rapides faites à partir de sa fiche, prêts à coller dans WhatsApp Business. Dis-lui où c'est et comment les coller (c'est dans `whatsapp/LEEME.md`).
3. **Sa page de vente.** Ne la fais pas maintenant : dis-lui que quand elle voudra, « fais ma page » la construit en un après-midi (`landing/LEEME.md`).
4. **Connecteurs.** D'après l'étape 2.14, propose-en un seul pour commencer (presque toujours Gmail ou Google Agenda) et comment le connecter (`referencias/conectores.md`). Ne le connecte pas toi-même : c'est elle qui le fait depuis l'application.

## Étape 5 · Clôture

1. Montre en 8 lignes ce qui est réglé et ce qui reste en attente avec des [crochets].
2. Propose d'ajouter une ligne dans `decisiones/registro.md` : « [date] · Assistant configuré · métier X, priorités Y ».
3. Dis-lui comment l'essayer : « Fermez et rouvrez. Tapez : On en est où ? Ensuite, essayez : fais un devis pour un nouveau client pour [prestation 1]. »
   En dessous, lance `python herramientas/opciones.py` et montre-lui les fiches, avec cette ligne au-dessus : « Tout est prêt à servir. Voici ce que vous avez sous la main, pour quand vous voudrez. Vous le voyez à tout moment en tapant /ver-opciones. » Sans demander laquelle elle veut : la mise en route se termine là.
4. Si elle est dans Claude Code, rappelle-lui : les premières semaines, mode Manuel ou Plan, et avant d'envoyer sur GitHub, `python herramientas/revisar_repo.py`.

## Ce que cette Skill ne fait pas

- Elle ne connecte pas de comptes et ne demande pas de mots de passe. Jamais.
- Elle n'envoie ni messages ni e-mails.
- Elle n'invente ni prix ni conditions : ce qu'elle ne sait pas reste entre [crochets].
- Elle ne dure pas plus que nécessaire : si la personne fatigue, tout est enregistré et on reprend avec « on continue empezar ».
