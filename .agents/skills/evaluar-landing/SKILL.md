---
name: evaluar-landing
description: Relit une page de vente comme le ferait quelqu'un qui ne l'a pas écrite, avec une grille fixe, et répond VALIDÉ ou REFUSÉ avec les corrections. Utilise-la quand quelqu'un dit « évalue la landing », « relis ma page », « elle est prête à publier ? », « relis la landing pour la publicité », « passe-lui le relecteur », avant de publier toute page nouvelle ou modifiée et avant de payer de la publicité qui envoie du trafic vers elle. C'est le sous-agent revisor-de-landing ou une nouvelle conversation qui la lance ; jamais celui qui l'a écrite.
---

# L'évaluateur de pages de vente

**Celui qui écrit ne peut pas juger ce qu'il a écrit.** Cette Skill est lancée par quelqu'un d'autre : le sous-agent `revisor-de-landing`, ou une autre conversation. Il ne reçoit que trois choses : le HTML (ou l'adresse publiée), la fiche de l'activité et cette grille. Il ne reçoit pas la conversation où la page a été construite.

L'évaluateur **ne corrige pas :** il mesure, regarde et rend le rapport. Celui qui l'a écrite fait les corrections et toute la nouvelle version est évaluée à nouveau.

## Étape 1 · Les contrôles automatiques

```
python herramientas/revisar_landing.py <archivo.html> --ficha contexto/ficha-del-negocio.md
```

S'il dit REFUSÉ, le verdict est déjà REFUSÉ : liste ses points et continue quand même avec l'étape 2 pour tout rendre ensemble.

## Étape 2 · Les critères bloquants (si l'un échoue, REFUSÉ)

| Code | Ce qu'il vérifie |
|---|---|
| E1 | **Une promesse concrète dans le titre :** il dit ce que le client obtient, pour qui et (si possible) en combien de temps. « Des solutions globales » ne passe pas |
| E2 | **Rien d'inventé qui puisse se vérifier :** témoignages, nombre de clients, années, logos, prix, « vu dans ». S'il n'y a pas de source réelle, on retire |
| E3 | **Seulement les prix de la fiche,** et ce que la page promet comme inclus correspond à ce que comprend la prestation |
| E4 | **Un seul registre** (vouvoiement ou tutoiement) du début à la fin, y compris dans le `<title>` et dans le texte prérempli de WhatsApp |
| E5 | **Pas d'urgence ni de rareté inventées :** comptes à rebours, « plus que 3 », « aujourd'hui seulement » |
| E6 | **Un seul appel à l'action,** répété, qui mène à WhatsApp (ou à l'agenda de réservation) et qui marche |
| E7 | **La garantie est vraiment tenue** et elle est écrite comme dans la fiche |
| E8 | **Aucune promesse que la loi ou les plateformes publicitaires refusent :** résultats garantis en santé, argent, physique ; affirmations sur la situation personnelle du lecteur (« vos dettes », « votre douleur ») ; comparaisons nominatives avec des concurrents |
| E9 | **Pas de données de tiers :** noms complets de clients sans autorisation, photos de personnes sans autorisation |
| E10 | **Elle se lit bien sur un téléphone :** titres qui ne se coupent pas bizarrement, boutons qui tiennent, texte de 16 px ou plus (vérifie à 390 px de large si tu peux faire une capture) |

## Étape 3 · Les critères souples (signalés, ils ne bloquent pas)

- B1 Le premier écran se comprend en 3 secondes sans faire défiler.
- B2 Le problème est raconté avec les mots du client, pas ceux du professionnel.
- B3 Les 3 étapes sont des actions, pas des adjectifs.
- B4 Il y a une preuve sociale ou un engagement qui la remplace honnêtement.
- B5 Les questions fréquentes répondent aux vraies objections (prix, délai, et si ça ne marche pas, où).
- B6 Une seule idée par bloc et aucun bloc de plus de 120 mots.
- B7 Le pied de page a le nom, la ville, le contact et les mentions légales.

## Étape 4 · Le verdict

```
Page de vente · [nom] · [date]
VERDICT : VALIDÉ / REFUSÉ
Automatique : VALIDÉ / REFUSÉ (N points)
Bloquants : 10/10 (ou lesquels ont échoué, avec leur code et une ligne)
Souples : B1 à B7 au vert (ou lequel et pourquoi)
À corriger avant de publier :
1. E3 : le « à partir de 180 € » de B5 n'est pas dans la fiche
2. ...
Suggestions (ne bloquent pas) :
1. B2 : ...
```

On ne publie (ni ne fait de publicité) qu'avec VALIDÉ. Si ce qui échoue est une décision que le responsable a exprimée (« je veux le prix quand même »), on la note comme sa décision dans `decisiones/registro.md` et on publie.

## Pour la publicité (quand on demande « relis-la pour la publicité »)

Ajoute : E8 se vérifie de près (les plateformes refusent les promesses sur la santé, l'argent et les attributs personnels) ; la page se charge vite (pas d'images de plus de 300 Ko) ; ce que dit la publicité, la page le dit aussi au premier écran ; et le bouton WhatsApp a un texte prérempli pour savoir qu'ils viennent de la publicité.
