# Skill per professione

Una Skill per ogni professione, con quello che quella persona fa ogni giorno con il suo assistente: messaggi, preventivi, appuntamenti, pagamenti, i documenti tipici e cosa non fare per legge o per deontologia. Si attiva una sola volta con `empezar` (viene annotata in `contexto/profesion.md` e in `AGENTS.md`) e l'assistente la legge quando la richiesta riguarda il lavoro di tutti i giorni.

Ognuna sta in `.claude/skills/profesion-<nombre>/SKILL.md` (e la sua copia per Codex in `.agents/skills/`). Se la tua professione non c'è, scegli la più vicina: quello che non serve si ignora, e con `entrevistame` l'assistente completa quello che manca.

| # | Professione | Skill | Per chi |
|---|---|---|---|
| 1 | Commercialista, studio contabile | `profesion-contador` | commercialisti, consulenti del lavoro, CAF e patronati |
| 2 | Avvocato, studio legale | `profesion-abogado` | avvocati, notai, mediatori |
| 3 | Medico, professionista sanitario | `profesion-medico` | medici, fisioterapisti, infermieri, ambulatori |
| 4 | Psicologo, terapeuta | `profesion-psicologo` | psicologi, psicoterapeuti, coach |
| 5 | Dentista | `profesion-odontologo` | dentisti, ortodontisti, studi dentistici |
| 6 | Nutrizionista | `profesion-nutricionista` | nutrizionisti, dietisti |
| 7 | Architetto, impresa edile | `profesion-arquitecto` | architetti, geometri, imprese edili, studi di interior design |
| 8 | Negoziante, negozio | `profesion-comerciante` | negozi, e-commerce, distributori |
| 9 | Agenzia immobiliare, agente | `profesion-inmobiliaria` | agenzie immobiliari, agenti, gestori di affitti |
| 10 | Ristorazione | `profesion-gastronomia` | ristoranti, bar, panifici e pasticcerie, catering, consegne a domicilio |
| 11 | Insegnante, formatore | `profesion-docente` | insegnanti, ripetizioni private, formatori, scuole e accademie |
| 12 | Designer, creativo | `profesion-disenador` | grafica, web, fotografia, video, social |
| 13 | Consulente | `profesion-consultor` | consulenti, advisor, mentori, servizi a progetto |
| 14 | Marketing e social | `profesion-marketing` | social media manager, piccole agenzie, freelance del marketing |
| 15 | Risorse umane | `profesion-recursos-humanos` | selezione del personale, consulenze HR, uffici del personale |
| 16 | Mestieri | `profesion-oficios` | elettricisti, idraulici, caldaisti, imbianchini, tecnici, giardinieri |
| 17 | Imprenditore, piccola attività | `profesion-emprendedor` | chi fa tutto: vendite, amministrazione, assistenza clienti, contenuti |
| 18 | Veterinario | `profesion-veterinario` | ambulatori veterinari, toelettature, negozi per animali con ambulatorio |

**Cosa hanno in comune tutte:** i dati di clienti o pazienti si anonimizzano prima di passarli all'assistente (nomi inventati, importi cambiati se non servono); l'assistente prepara bozze e materiale, **la decisione professionale e la firma sono tue**; e quello che regolano la legge (privacy e GDPR, segreto professionale, consenso, pubblicità) o il tuo ordine professionale vale più di qualsiasi richiesta.
