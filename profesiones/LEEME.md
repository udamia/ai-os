# Skills por profesión

Una Skill por profesión con lo que esa persona hace todos los días con su asistente: mensajes, presupuestos, turnos, cobros, los documentos típicos y qué no hacer por ley o por ética. Se activa una sola vez con `empezar` (queda anotada en `contexto/profesion.md` y en `AGENTS.md`), y el asistente la lee cuando el pedido es del trabajo diario.

Cada una vive en `.claude/skills/profesion-<nombre>/SKILL.md` (y su copia para Codex en `.agents/skills/`). Si tu profesión no está, elegí la más parecida: lo que no aplica se ignora, y con `entrevistame` el asistente completa lo que falta.

| # | Profesión | Skill | Para quién |
|---|---|---|---|
| 1 | Contador, estudio contable | `profesion-contador` | contadores, liquidadores de sueldos, gestores impositivos |
| 2 | Abogado, estudio jurídico | `profesion-abogado` | abogados, escribanos, mediadores |
| 3 | Médico, profesional de la salud | `profesion-medico` | médicos, kinesiólogos, enfermería, consultorios |
| 4 | Psicólogo, terapeuta | `profesion-psicologo` | psicólogos, psicopedagogos, coaches con matrícula |
| 5 | Odontólogo | `profesion-odontologo` | odontólogos, ortodoncistas, clínicas dentales |
| 6 | Nutricionista | `profesion-nutricionista` | nutricionistas, dietistas |
| 7 | Arquitecto, constructor | `profesion-arquitecto` | arquitectos, maestros mayores de obra, estudios de diseño de interiores |
| 8 | Comerciante, tienda | `profesion-comerciante` | locales, tiendas online, distribuidores |
| 9 | Inmobiliaria, corredor | `profesion-inmobiliaria` | inmobiliarias, corredores, administradores de alquileres |
| 10 | Gastronomía | `profesion-gastronomia` | restaurantes, cafeterías, pastelería, catering, viandas |
| 11 | Docente, formador | `profesion-docente` | docentes, profesores particulares, capacitadores, academias |
| 12 | Diseñador, creativo | `profesion-disenador` | diseño gráfico, web, fotografía, video, redes |
| 13 | Consultor, asesor | `profesion-consultor` | consultores, asesores, mentores, servicios por proyecto |
| 14 | Marketing y redes | `profesion-marketing` | community managers, agencias chicas, freelancers de marketing |
| 15 | Recursos humanos | `profesion-recursos-humanos` | selección, consultoras de RR.HH., áreas de personas |
| 16 | Oficios | `profesion-oficios` | electricistas, plomeros, gasistas, pintores, técnicos, jardineros |
| 17 | Emprendedor, pyme | `profesion-emprendedor` | quien hace todo: ventas, administración, atención, contenido |
| 18 | Veterinario | `profesion-veterinario` | veterinarias, peluquería canina, pet shops con consultorio |

**Lo que tienen en común, en todas:** los datos de clientes o pacientes se anonimizan antes de pasárselos al asistente (nombres inventados, montos cambiados si no hacen falta); el asistente prepara borradores y material, **la decisión profesional y la firma son tuyas**; y lo que la ley o tu colegio profesional regulan (secreto, consentimiento, publicidad, diagnóstico, facturación) manda sobre cualquier pedido.
