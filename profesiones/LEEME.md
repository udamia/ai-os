# Skills por profissão

Uma Skill por profissão com o que essa pessoa faz todo dia com o seu assistente: mensagens, orçamentos, horários, cobranças, os documentos de sempre e o que não fazer por lei ou por ética. É ligada uma vez só com o `empezar` (fica anotada em `contexto/profesion.md` e no `AGENTS.md`), e o assistente lê quando o pedido é sobre o trabalho do dia a dia.

Cada uma fica em `.claude/skills/profesion-<nombre>/SKILL.md` (e a cópia para o Codex em `.agents/skills/`). Se a sua profissão não estiver aqui, escolha a mais parecida: o que não se aplica é ignorado, e com o `entrevistame` o assistente completa o que faltar.

| # | Profissão | Skill | Para quem |
|---|---|---|---|
| 1 | Contador, escritório de contabilidade | `profesion-contador` | contadores, técnicos em contabilidade, departamento pessoal |
| 2 | Advogado, escritório de advocacia | `profesion-abogado` | advogados, tabeliães, mediadores |
| 3 | Médico, profissional de saúde | `profesion-medico` | médicos, fisioterapeutas, enfermeiros, clínicas |
| 4 | Psicólogo, terapeuta | `profesion-psicologo` | psicólogos, psicopedagogos, coaches com formação |
| 5 | Dentista | `profesion-odontologo` | dentistas, ortodontistas, clínicas odontológicas |
| 6 | Nutricionista | `profesion-nutricionista` | nutricionistas |
| 7 | Arquiteto, construção | `profesion-arquitecto` | arquitetos, engenheiros e construtoras, estúdios de interiores |
| 8 | Comerciante, loja | `profesion-comerciante` | lojas, lojas virtuais, distribuidores |
| 9 | Imobiliária, corretor | `profesion-inmobiliaria` | imobiliárias, corretores de imóveis, administradores de aluguel |
| 10 | Gastronomia | `profesion-gastronomia` | restaurantes, cafés, padarias, bufês, marmitas e delivery |
| 11 | Professor, instrutor | `profesion-docente` | professores, professores particulares, instrutores, cursos livres |
| 12 | Designer, criativo | `profesion-disenador` | design gráfico, web, fotografia, vídeo, redes sociais |
| 13 | Consultor, assessor | `profesion-consultor` | consultores, assessores, mentores, serviços por projeto |
| 14 | Marketing e redes sociais | `profesion-marketing` | social media, pequenas agências, freelancers de marketing |
| 15 | Recursos humanos | `profesion-recursos-humanos` | recrutamento e seleção, consultorias de RH, equipes de pessoas |
| 16 | Ofícios | `profesion-oficios` | eletricistas, encanadores, gasistas, pintores, técnicos, jardineiros |
| 17 | Empreendedor, pequeno negócio | `profesion-emprendedor` | quem faz de tudo: vendas, administração, atendimento, conteúdo |
| 18 | Veterinário | `profesion-veterinario` | clínicas veterinárias, banho e tosa, pet shops com clínica |

**O que todas têm em comum:** os dados de clientes ou pacientes são anonimizados antes de passar para o assistente (nomes inventados, valores trocados se não forem necessários); o assistente prepara rascunhos e material, **a decisão profissional e a assinatura são suas**; e o que a lei ou o seu conselho profissional regulam (sigilo, consentimento, publicidade, diagnóstico, nota fiscal) vale mais que qualquer pedido.
