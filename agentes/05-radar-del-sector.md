# Agent 05 · La veille du secteur

Pour tous les professionnels · **Type :** Réveil · **Application et offre minimale :** ChatGPT, Claude ou Gemini payant

## Le profil

| | |
|---|---|
| Ce qu'il regarde | Des sites publics fiables, en commençant par les vôtres. |
| Jamais | il n'invente d'actualités ni ne donne de conseil fiscal ou juridique. |
| Où il laisse le résultat | 5 actualités avec leurs liens. |
| Quand il demande votre accord | Avant d'envoyer, publier, créer ou modifier quoi que ce soit |

## La consigne (changez les [crochets])

```
Chaque lundi à 8 h, cherche les actualités de la semaine dernière sur [votre secteur] en [France], en commençant par [les sites officiels ou professionnels que vous suivez, par exemple service-public.fr, impots.gouv.fr, urssaf.fr]. Choisis les 5 plus utiles pour [qui vous êtes, par exemple : un cabinet comptable]. Pour chacune : un titre, 2 lignes sur ce qui change pour moi et le lien vers la source. Si une actualité n'est pas confirmée par une source officielle, écris « à vérifier ». S'il n'y a rien d'important, dis-le-moi : ne remplis pas pour remplir.
```

## Où le programmer

À heure fixe. Dans Claude : une tâche planifiée depuis la conversation ou dans Claude Code (Planifié > Nouvelle tâche, ou un nom similaire). Dans ChatGPT : une nouvelle conversation avec l'horaire écrit dans la consigne. Dans Gemini : les actions programmées ou Task. Voir `tareas-programadas/LEEME.md`.

**D'abord, un essai à la main :** collez la consigne dans une conversation et remplacez l'horaire par « maintenant » (ou « prends le dernier e-mail »). Si le résultat vous sert pendant une semaine, alors seulement programmez-le.

Vous obtiendrez : chaque lundi, 5 actualités avec leur lien. Avant d'agir, ouvrez toujours la source.
