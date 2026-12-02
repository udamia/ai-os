# Skills by profession

One Skill per profession with what that person does every day with their assistant: messages, quotes, appointments, payments, the typical documents and what not to do by law or by ethics. It is turned on only once with `empezar` (it gets written down in `contexto/profesion.md` and in `AGENTS.md`), and the assistant reads it when the request is about daily work.

Each one lives in `.claude/skills/profesion-<nombre>/SKILL.md` (and its copy for Codex in `.agents/skills/`). If your profession is not here, choose the closest one: whatever doesn't apply is ignored, and with `entrevistame` the assistant fills in what is missing.

| # | Profession | Skill | For whom |
|---|---|---|---|
| 1 | Accountant, accounting firm | `profesion-contador` | accountants, payroll clerks, tax agents |
| 2 | Lawyer, law firm | `profesion-abogado` | lawyers, notaries, mediators |
| 3 | Doctor, health professional | `profesion-medico` | doctors, physiotherapists, nurses, clinics |
| 4 | Psychologist, therapist | `profesion-psicologo` | psychologists, educational psychologists, licensed coaches |
| 5 | Dentist | `profesion-odontologo` | dentists, orthodontists, dental clinics |
| 6 | Nutritionist | `profesion-nutricionista` | nutritionists, dietitians |
| 7 | Architect, builder | `profesion-arquitecto` | architects, building contractors, interior design studios |
| 8 | Shop owner, store | `profesion-comerciante` | shops, online stores, distributors |
| 9 | Real estate agency, agent | `profesion-inmobiliaria` | real estate agencies, agents, rental managers |
| 10 | Food business | `profesion-gastronomia` | restaurants, cafés, bakeries, catering, meal delivery |
| 11 | Teacher, trainer | `profesion-docente` | teachers, private tutors, trainers, academies |
| 12 | Designer, creative | `profesion-disenador` | graphic design, web, photography, video, social media |
| 13 | Consultant, advisor | `profesion-consultor` | consultants, advisors, mentors, project-based services |
| 14 | Marketing and social media | `profesion-marketing` | community managers, small agencies, marketing freelancers |
| 15 | Human resources | `profesion-recursos-humanos` | recruitment, HR consultancies, people teams |
| 16 | Trades | `profesion-oficios` | electricians, plumbers, gas fitters, painters, technicians, gardeners |
| 17 | Entrepreneur, small business | `profesion-emprendedor` | those who do everything: sales, admin, customer service, content |
| 18 | Vet | `profesion-veterinario` | vet clinics, dog grooming, pet shops with a clinic |

**What they all have in common:** client or patient data is anonymized before passing it to the assistant (made-up names, amounts changed if they aren't needed); the assistant prepares drafts and material, **the professional decision and the signature are yours**; and whatever the law or your professional body regulates (confidentiality, consent, advertising, diagnosis, invoicing) wins over any request.
