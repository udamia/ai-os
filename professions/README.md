# Skills by profession

One Skill per profession with what that person does every day with their assistant: messages, quotes, appointments, payments, the typical documents and what not to do by law or by ethics. It is turned on only once with `start` (it gets written down in `context/profession.md` and in `AGENTS.md`), and the assistant reads it when the request is about daily work.

Each one lives in `.claude/skills/profesion-<nombre>/SKILL.md` (and its copy for Codex in `.agents/skills/`). If your profession is not here, choose the closest one: whatever doesn't apply is ignored, and with `interview-me` the assistant fills in what is missing.

| # | Profession | Skill | For whom |
|---|---|---|---|
| 1 | Accountant, accounting firm | `profession-accountant` | accountants, payroll clerks, tax agents |
| 2 | Lawyer, law firm | `profession-lawyer` | lawyers, notaries, mediators |
| 3 | Doctor, health professional | `profession-doctor` | doctors, physiotherapists, nurses, clinics |
| 4 | Psychologist, therapist | `profession-psychologist` | psychologists, educational psychologists, licensed coaches |
| 5 | Dentist | `profession-dentist` | dentists, orthodontists, dental clinics |
| 6 | Nutritionist | `profession-nutritionist` | nutritionists, dietitians |
| 7 | Architect, builder | `profession-architect` | architects, building contractors, interior design studios |
| 8 | Shop owner, store | `profession-shop-owner` | shops, online stores, distributors |
| 9 | Real estate agency, agent | `profession-real-estate` | real estate agencies, agents, rental managers |
| 10 | Food business | `profession-food-service` | restaurants, cafés, bakeries, catering, meal delivery |
| 11 | Teacher, trainer | `profession-teacher` | teachers, private tutors, trainers, academies |
| 12 | Designer, creative | `profession-designer` | graphic design, web, photography, video, social media |
| 13 | Consultant, advisor | `profession-consultant` | consultants, advisors, mentors, project-based services |
| 14 | Marketing and social media | `profession-marketing` | community managers, small agencies, marketing freelancers |
| 15 | Human resources | `profession-human-resources` | recruitment, HR consultancies, people teams |
| 16 | Trades | `profession-trades` | electricians, plumbers, gas fitters, painters, technicians, gardeners |
| 17 | Entrepreneur, small business | `profession-entrepreneur` | those who do everything: sales, admin, customer service, content |
| 18 | Vet | `profession-veterinarian` | vet clinics, dog grooming, pet shops with a clinic |

**What they all have in common:** client or patient data is anonymized before passing it to the assistant (made-up names, amounts changed if they aren't needed); the assistant prepares drafts and material, **the professional decision and the signature are yours**; and whatever the law or your professional body regulates (confidentiality, consent, advertising, diagnosis, invoicing) wins over any request.
