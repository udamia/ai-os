---
name: manana
description: Le point du matin, ce qu'il y a à faire aujourd'hui. Utilise-la quand quelqu'un dit « on en est où ? », « qu'est-ce qu'il y a aujourd'hui », « on commence », « le point du matin », ou quand une tâche programmée la déclenche. Elle rassemble les encaissements et les échéances, les suivis de clients, les tâches et, s'il y a des connecteurs, les e-mails sans réponse et l'agenda du jour. Elle laisse le détail dans trabajos/ et, si c'est réglé, envoie un court message sur Telegram.
---

# Le point du matin

Objectif : en 2 minutes, vous savez ce qui compte aujourd'hui, sans ouvrir cinq choses. L'urgent d'abord. Rien n'est envoyé aux clients : tout est seulement préparé.

## Étape 1 · Ce qu'il y a déjà dans le dossier (toujours)

Lance :

```
python herramientas/aviso_manana.py
```

(Sur Mac, `python3`.) Il lit `clientes-privado/cobros.csv`, `clientes-privado/seguimiento.csv` et `clientes-privado/tareas.md`, et prépare :

- 🔴 En retard : les encaissements avec une date passée et l'état pendiente.
- 🟡 À échéance aujourd'hui ou demain.
- 📞 Les suivis avec `fecha_proximo` aujourd'hui ou avant.
- ☐ Les tâches ouvertes qui arrivent à échéance cette semaine.
- ⏰ Les rappels du jour, si elle en a enregistré (`/configurar-recordatorios`).

S'il manque un des trois fichiers, le script le dit : copie le modèle de `plantillas/` avec le nom qu'il indique (c'est dans la Skill `empezar`, étape 3). N'invente pas de données pour combler le trou.

## Étape 2 · Ce qui vient de l'extérieur (seulement s'il y a des connecteurs)

Si Gmail ou Google Agenda (ou leur équivalent) sont connectés dans la session, ajoute :

- **Les e-mails des dernières 24 h qui demandent une réponse** et n'en ont pas : expéditeur (seulement le nom), objet et ce qu'il demande, en une ligne chacun. Marque [URGENT] s'il y a une date ou de la colère. N'ouvre pas les e-mails promotionnels.
- **L'agenda du jour :** heure, avec qui et ce qu'il faut préparer (cherche les derniers e-mails avec cette personne si besoin).
- **Les messages WhatsApp :** on ne les lit pas d'ici. Si la personne utilise WhatsApp Business, le dossier `whatsapp/` a les réponses prêtes ; le point du matin rappelle seulement d'aller regarder.

S'il n'y a pas de connecteurs, ne le répète pas tous les jours : une seule fois, propose de connecter Gmail (`referencias/conectores.md`).

## Étape 3 · Le rapport

Format fixe, dans la conversation et enregistré dans `trabajos/manana-AAAA-MM-JJ.md` :

```
☀️ Aujourd'hui, [jour] [date]

En premier :
1. [le plus urgent, avec la prochaine étape sur la même ligne]
2. ...
3. ...

💰 Encaissements : [N en retard · N à échéance aujourd'hui] (détail plus bas)
📞 Suivis : [N pour aujourd'hui]
☐ Tâches : [N ouvertes cette semaine]
📧 E-mails sans réponse : [N, ou « pas de connecteur »]
📅 Agenda : [N rendez-vous, le premier à HH:MM]

Brouillons prêts à relire : [N, dans trabajos/borradores/]
```

En bas, toujours, la ligne qu'apporte le script : « Tapez /ver-opciones pour voir tout ce que vous pouvez ajouter. »

En dessous, le détail par bloc, une ligne par élément. 25 lignes au maximum en tout : s'il y en a plus, regroupe (« et 6 autres encaissements de moins de [montant] »).

## Étape 4 · Ce que tu prépares sans qu'on te le demande

Pour les 3 éléments les plus urgents, laisse le brouillon prêt dans `trabajos/borradores/AAAA-MM-JJ-<cliente>.md` :

- Encaissement en retard : une relance de paiement courte et aimable, avec le montant et le moyen de paiement de la fiche (`plantillas/tareas.md` a le texte modèle).
- Suivi : le message de la prochaine étape qu'indique `seguimiento.csv`.
- E-mail urgent : une réponse courte dans le ton de la personne (`contexto/voz.md`).

Toujours en brouillon. Rien ne part jamais d'ici.

## Étape 5 · Le message sur le téléphone (facultatif)

Si le bot d'alertes est réglé (`telegram/LEEME.md`, partie 2), envoie le résumé court, sans noms de clients :

```
python herramientas/aviso_manana.py --telegram
```

Il n'envoie que les chiffres et « le détail est dans trabajos/manana-<fecha>.md ». Si la personne veut les noms sur son téléphone, ajoute `--con-nombres` (c'est sa décision : ils restent dans son Telegram).

## Règles

- Lecture seule sur les e-mails, l'agenda et les fichiers. On n'écrit que le rapport et les brouillons dans `trabajos/`.
- Données de clients : elles se lisent dans `clientes-privado/` et restent là et dans `trabajos/`, qui est aussi à la personne. Par Telegram, seulement les chiffres, sauf si elle demande `--con-nombres`.
- Si un chiffre ne colle pas (un encaissement qui apparaît à la fois payé et en retard), dis-le ; ne le corrige pas de toi-même.
- Si c'est une tâche programmée qui la déclenche, ne pose pas de questions : avec ce qu'il y a, le rapport part quand même et ce qui est douteux est marqué « [à vérifier] ».
