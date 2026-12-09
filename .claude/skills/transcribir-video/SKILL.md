---
name: transcribir-video
description: Transforme une vidéo ou un audio (une réunion enregistrée, une note vocale, une vidéo de référence, un témoignage) en texte pour le résumer, en sortir le script ou le traduire. Utilise-la quand quelqu'un partage un fichier audio ou vidéo et demande « transcris ça », « qu'est-ce que ça dit ? », « sors le script », « résume la réunion », « traduis cette vidéo ». Elle utilise Whisper sur votre ordinateur s'il est installé ; sinon, elle vous guide pour l'installer ou pour utiliser la transcription de l'application.
---

# Transcrire une vidéo ou un audio

L'assistant n'écoute pas l'audio tout seul : un programme de reconnaissance vocale le transforme en texte, et ensuite il travaille avec le texte.

## Étape 1 · Le fichier

- Un fichier sur votre ordinateur (`.mp4`, `.mov`, `.m4a`, `.mp3`, `.ogg`, `.wav`) : donnez-lui le chemin.
- Une note vocale WhatsApp : exportez-la vers votre téléphone ou votre ordinateur (partager → enregistrer).
- Une vidéo d'internet : si elle est à vous ou publique, téléchargez-la avec `yt-dlp` (demandez à l'assistant de l'installer : `pip install yt-dlp`) ; jamais avec la connexion de vos réseaux sociaux.
- Une réunion en visio : presque toutes les applications (Meet, Zoom, Teams) transcrivent déjà toutes seules ; collez cette transcription ici et sautez l'étape 2.

## Étape 2 · Transcrire

**Option A · Whisper sur votre ordinateur (gratuit, privé, installé une seule fois) :**

```
pip install faster-whisper
```

et l'assistant écrit `herramientas/transcribir.py` dans votre dossier (20 lignes : ouvre le fichier, choisit le modèle `small` ou `medium`, la langue, et écrit le texte avec les horodatages). Il lit directement l'audio et la vidéo. La première fois, il télécharge le modèle (quelques minutes).

- **Toujours la vraie langue de l'audio.** Avec une autre langue, le programme traduit ou s'embrouille.
- `small` suffit pour savoir ce que ça dit ; `medium` pour un script qui sera réutilisé ou s'il y a de la musique forte ou plusieurs voix (il est 3 fois plus lent).
- Temps indicatifs : environ 20 secondes par minute d'audio avec `small` sur un ordinateur ordinaire.

**Option B · Sans rien installer :** l'application de notes de votre téléphone ou l'enregistreur de votre ordinateur transcrivent souvent ; la dictée du système aussi. Collez le texte.

**Option C · Un service en ligne :** il envoie le fichier à un tiers ; ne l'utilisez pas pour des réunions avec des données de clients.

## Étape 3 · Nettoyer avant d'utiliser

La reconnaissance vocale se trompe sur les noms, les marques et les tournures régionales. Corrigez avant de montrer :

- Les noms propres et les marques (comparez avec ce que vous savez du sujet).
- Les mots mal entendus ou collés.
- Les homophones, très fréquents en français (« a » / « à », « ces » / « ses », « et » / « est ») et les accords : relisez-les.
- Ce qui n'est pas évident ne se devine pas : ça reste tel quel, avec `[?]`.
- Avec les horodatages, recollez les segments coupés au milieu d'une phrase.
- Les phrases que le programme invente sur la musique ou le silence (« merci d'avoir regardé ») : on les retire.

## Étape 4 · Travailler avec le texte

- **Réunion :** `resumen-de-reunion` → compte rendu avec décisions et tâches (`plantillas/acta-de-reunion.md`).
- **Vidéo de référence :** `viralidad` (décorticage) ou `guiones-y-copys` (modèle).
- **Traduire :** d'abord transcrire dans la langue d'origine et nettoyer ; ensuite traduire le texte. Ne demandez jamais au programme la langue d'arrivée. Vers le français, selon le marché : France, Belgique ou Suisse, avec un seul registre (vouvoiement ou tutoiement).
- **Note vocale avec une demande :** répondez à la demande, ne montrez pas toute la transcription.

## Étape 5 · Livrer

- Court (une vidéo d'une minute) : le texte propre, directement.
- Long (plus d'une page) : dans `trabajos/transcripciones/AAAA-MM-JJ-<tema>.txt`, et dans la conversation la conclusion et les premières lignes.
- Si l'audio contient des données de clients (une réunion avec des noms et des montants) : le fichier va dans `clientes-privado/` et ne s'envoie ni par Telegram ni par e-mail.
