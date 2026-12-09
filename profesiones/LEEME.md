# Skilly podle profese

Jeden Skill na každou profesi, s tím, co daný člověk se svým asistentem dělá každý den: zprávy, cenové nabídky, termíny, platby, typické dokumenty a co se ze zákona nebo z etiky nedělá. Zapíná se jen jednou přes `empezar` (zapíše se do `contexto/profesion.md` a do `AGENTS.md`) a asistent ho čte, když se požadavek týká každodenní práce.

Každý žije v `.claude/skills/profesion-<nombre>/SKILL.md` (a jeho kopie pro Codex v `.agents/skills/`). Pokud tu vaše profese není, vyberte tu nejbližší: co se nehodí, se ignoruje, a přes `entrevistame` asistent doplní, co chybí.

| # | Profese | Skill | Pro koho |
|---|---|---|---|
| 1 | Účetní, účetní kancelář | `profesion-contador` | účetní, mzdové účetní, daňoví poradci |
| 2 | Advokát, advokátní kancelář | `profesion-abogado` | advokáti, notáři, mediátoři |
| 3 | Lékař, zdravotník | `profesion-medico` | lékaři, fyzioterapeuti, zdravotní sestry, kliniky |
| 4 | Psycholog, terapeut | `profesion-psicologo` | psychologové, školní psychologové, certifikovaní kouči |
| 5 | Zubař | `profesion-odontologo` | zubní lékaři, ortodontisté, zubní kliniky |
| 6 | Nutriční terapeut | `profesion-nutricionista` | nutriční terapeuti, poradci pro výživu |
| 7 | Architekt, stavitel | `profesion-arquitecto` | architekti, stavební firmy, studia interiérového designu |
| 8 | Obchodník, obchod | `profesion-comerciante` | obchody, e-shopy, distributoři |
| 9 | Realitní kancelář, makléř | `profesion-inmobiliaria` | realitní kanceláře, makléři, správci nájmů |
| 10 | Gastronomie | `profesion-gastronomia` | restaurace, kavárny, pekárny, catering, rozvoz jídla |
| 11 | Učitel, lektor | `profesion-docente` | učitelé, soukromí doučovatelé, lektoři, jazykové a vzdělávací školy |
| 12 | Designér, kreativec | `profesion-disenador` | grafický design, web, fotografie, video, sociální sítě |
| 13 | Konzultant, poradce | `profesion-consultor` | konzultanti, poradci, mentoři, služby na projekty |
| 14 | Marketing a sociální sítě | `profesion-marketing` | správci sociálních sítí, malé agentury, marketéři na volné noze |
| 15 | Personalistika (HR) | `profesion-recursos-humanos` | nábor, personální poradenství, HR týmy |
| 16 | Řemesla | `profesion-oficios` | elektrikáři, instalatéři, plynaři, malíři, technici, zahradníci |
| 17 | Podnikatel, malá firma | `profesion-emprendedor` | ti, kdo dělají všechno: prodej, administrativu, zákaznický servis, obsah |
| 18 | Veterinář | `profesion-veterinario` | veterinární ordinace, psí salony, chovatelské potřeby s ordinací |

**Co mají všechny společné:** údaje zákazníků nebo pacientů se před předáním asistentovi anonymizují (vymyšlená jména, změněné částky, pokud nejsou potřeba); asistent připravuje koncepty a podklady, **odborné rozhodnutí a podpis jsou vaše**; a co upravuje zákon nebo vaše profesní komora (mlčenlivost, souhlas, reklama, diagnóza, fakturace), má přednost před jakýmkoli požadavkem.
