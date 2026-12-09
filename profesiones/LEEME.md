# Skills par métier

Une Skill par métier, avec ce que cette personne fait chaque jour avec son assistant : messages, devis, rendez-vous, encaissements, les documents types et ce qu'il ne faut pas faire selon la loi ou la déontologie. On l'active une seule fois avec `empezar` (c'est noté dans `contexto/profesion.md` et dans `AGENTS.md`), et l'assistant la lit quand la demande touche au travail de tous les jours.

Chacune vit dans `.claude/skills/profesion-<nombre>/SKILL.md` (et sa copie pour Codex dans `.agents/skills/`). Si votre métier n'est pas ici, choisissez le plus proche : ce qui ne s'applique pas est ignoré, et avec `entrevistame` l'assistant complète ce qui manque.

| # | Métier | Skill | Pour qui |
|---|---|---|---|
| 1 | Expert-comptable, cabinet comptable | `profesion-contador` | experts-comptables, gestionnaires de paie, conseils fiscaux |
| 2 | Avocat, cabinet d'avocats | `profesion-abogado` | avocats, notaires, médiateurs |
| 3 | Médecin, professionnel de santé | `profesion-medico` | médecins, kinésithérapeutes, infirmiers, cabinets médicaux |
| 4 | Psychologue, thérapeute | `profesion-psicologo` | psychologues, psychologues de l'éducation, coachs certifiés |
| 5 | Chirurgien-dentiste | `profesion-odontologo` | chirurgiens-dentistes, orthodontistes, centres dentaires |
| 6 | Diététicien-nutritionniste | `profesion-nutricionista` | diététiciens, nutritionnistes |
| 7 | Architecte, bâtiment | `profesion-arquitecto` | architectes, entreprises du bâtiment, studios d'architecture intérieure |
| 8 | Commerçant, boutique | `profesion-comerciante` | boutiques, sites de vente en ligne, distributeurs |
| 9 | Agence immobilière, agent | `profesion-inmobiliaria` | agences immobilières, agents, gestionnaires locatifs |
| 10 | Restauration | `profesion-gastronomia` | restaurants, cafés, boulangeries-pâtisseries, traiteurs, livraison de repas |
| 11 | Enseignant, formateur | `profesion-docente` | enseignants, professeurs particuliers, formateurs, écoles privées |
| 12 | Designer, créatif | `profesion-disenador` | graphisme, web, photo, vidéo, réseaux sociaux |
| 13 | Consultant, conseiller | `profesion-consultor` | consultants, conseillers, mentors, missions au projet |
| 14 | Marketing et réseaux sociaux | `profesion-marketing` | community managers, petites agences, indépendants du marketing |
| 15 | Ressources humaines | `profesion-recursos-humanos` | recrutement, cabinets RH, équipes RH |
| 16 | Artisans | `profesion-oficios` | électriciens, plombiers, chauffagistes, peintres, techniciens, jardiniers |
| 17 | Entrepreneur, petite entreprise | `profesion-emprendedor` | ceux qui font tout : ventes, administratif, service client, contenu |
| 18 | Vétérinaire | `profesion-veterinario` | cliniques vétérinaires, toilettage, animaleries avec cabinet vétérinaire |

**Ce qu'elles ont toutes en commun :** les données des clients ou des patients sont anonymisées avant d'être données à l'assistant (noms inventés, montants modifiés s'ils ne sont pas utiles) ; l'assistant prépare des brouillons et de la matière, **la décision professionnelle et la signature sont à vous** ; et ce que la loi ou votre ordre professionnel encadre (secret professionnel, consentement, publicité, diagnostic, facturation) l'emporte sur n'importe quelle demande.
