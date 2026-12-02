# Skills nach Beruf

Ein Skill pro Beruf mit dem, was diese Person jeden Tag mit ihrem Assistenten macht: Nachrichten, Angebote, Termine, Zahlungen, die typischen Dokumente und was gesetzlich oder berufsethisch nicht erlaubt ist. Er wird nur einmal mit `empezar` eingeschaltet (das wird in `contexto/profesion.md` und in `AGENTS.md` eingetragen), und der Assistent liest ihn, wenn es um die tägliche Arbeit geht.

Jeder liegt in `.claude/skills/profesion-<nombre>/SKILL.md` (und seine Kopie für Codex in `.agents/skills/`). Wenn Ihr Beruf nicht dabei ist, wählen Sie den ähnlichsten: Was nicht passt, wird ignoriert, und mit `entrevistame` ergänzt der Assistent, was fehlt.

| # | Beruf | Skill | Für wen |
|---|---|---|---|
| 1 | Steuerberater, Steuerkanzlei | `profesion-contador` | Steuerberater, Buchhalter, Lohnbuchhalter |
| 2 | Anwalt, Kanzlei | `profesion-abogado` | Anwälte, Notare, Mediatoren |
| 3 | Arzt, Gesundheitsberuf | `profesion-medico` | Ärzte, Physiotherapeuten, Pflegekräfte, Praxen |
| 4 | Psychologe, Therapeut | `profesion-psicologo` | Psychologen, Psychotherapeuten, Heilpraktiker für Psychotherapie, Coaches |
| 5 | Zahnarzt | `profesion-odontologo` | Zahnärzte, Kieferorthopäden, Zahnarztpraxen |
| 6 | Ernährungsberater | `profesion-nutricionista` | Ernährungsberater, Diätassistenten, Ökotrophologen |
| 7 | Architekt, Bauunternehmer | `profesion-arquitecto` | Architekten, Bauunternehmen, Innenarchitekturbüros |
| 8 | Händler, Laden | `profesion-comerciante` | Läden, Onlineshops, Großhändler |
| 9 | Immobilienbüro, Makler | `profesion-inmobiliaria` | Immobilienbüros, Makler, Hausverwaltungen |
| 10 | Gastronomie | `profesion-gastronomia` | Restaurants, Cafés, Bäckereien, Catering, Lieferdienste |
| 11 | Lehrkraft, Trainer | `profesion-docente` | Lehrkräfte, Nachhilfe, Trainer, Akademien |
| 12 | Designer, Kreative | `profesion-disenador` | Grafikdesign, Web, Fotografie, Video, soziale Netzwerke |
| 13 | Berater | `profesion-consultor` | Berater, Unternehmensberater, Mentoren, Projektdienstleistungen |
| 14 | Marketing und soziale Netzwerke | `profesion-marketing` | Community-Manager, kleine Agenturen, Marketing-Freiberufler |
| 15 | Personal | `profesion-recursos-humanos` | Personalvermittlung, Personalberatungen, Personalabteilungen |
| 16 | Handwerk | `profesion-oficios` | Elektriker, Installateure, Heizungsbauer, Maler, Techniker, Gärtner |
| 17 | Unternehmer, kleines Geschäft | `profesion-emprendedor` | wer alles macht: Verkauf, Verwaltung, Kundendienst, Inhalte |
| 18 | Tierarzt | `profesion-veterinario` | Tierarztpraxen, Hundesalons, Zoofachhandel mit Praxis |

**Was alle gemeinsam haben:** Daten von Kunden oder Patienten werden anonymisiert, bevor sie an den Assistenten gehen (erfundene Namen, Beträge verändert, wenn sie nicht gebraucht werden); der Assistent bereitet Entwürfe und Material vor, **die fachliche Entscheidung und die Unterschrift sind Ihre**; und was Gesetz oder Berufskammer regeln (Schweigepflicht, Einwilligung, Werbung, Diagnose, Abrechnung), gilt vor jeder Bitte.
