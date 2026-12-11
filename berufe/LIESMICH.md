# Skills nach Beruf

Ein Skill pro Beruf mit dem, was diese Person jeden Tag mit ihrem Assistenten macht: Nachrichten, Angebote, Termine, Zahlungen, die typischen Dokumente und was gesetzlich oder berufsethisch nicht erlaubt ist. Er wird nur einmal mit `anfangen` eingeschaltet (das wird in `kontext/beruf.md` und in `AGENTS.md` eingetragen), und der Assistent liest ihn, wenn es um die tägliche Arbeit geht.

Jeder liegt in `.claude/skills/beruf-<name>/SKILL.md` (und seine Kopie für Codex in `.agents/skills/`). Wenn Ihr Beruf nicht dabei ist, wählen Sie den ähnlichsten: Was nicht passt, wird ignoriert, und mit `interviewe-mich` ergänzt der Assistent, was fehlt.

| # | Beruf | Skill | Für wen |
|---|---|---|---|
| 1 | Steuerberater, Steuerkanzlei | `beruf-steuerberater` | Steuerberater, Buchhalter, Lohnbuchhalter |
| 2 | Anwalt, Kanzlei | `beruf-rechtsanwalt` | Anwälte, Notare, Mediatoren |
| 3 | Arzt, Gesundheitsberuf | `beruf-arzt` | Ärzte, Physiotherapeuten, Pflegekräfte, Praxen |
| 4 | Psychologe, Therapeut | `beruf-psychologe` | Psychologen, Psychotherapeuten, Heilpraktiker für Psychotherapie, Coaches |
| 5 | Zahnarzt | `beruf-zahnarzt` | Zahnärzte, Kieferorthopäden, Zahnarztpraxen |
| 6 | Ernährungsberater | `beruf-ernaehrungsberater` | Ernährungsberater, Diätassistenten, Ökotrophologen |
| 7 | Architekt, Bauunternehmer | `beruf-architekt` | Architekten, Bauunternehmen, Innenarchitekturbüros |
| 8 | Händler, Laden | `beruf-haendler` | Läden, Onlineshops, Großhändler |
| 9 | Immobilienbüro, Makler | `beruf-immobilien` | Immobilienbüros, Makler, Hausverwaltungen |
| 10 | Gastronomie | `beruf-gastronomie` | Restaurants, Cafés, Bäckereien, Catering, Lieferdienste |
| 11 | Lehrkraft, Trainer | `beruf-lehrkraft` | Lehrkräfte, Nachhilfe, Trainer, Akademien |
| 12 | Designer, Kreative | `beruf-designer` | Grafikdesign, Web, Fotografie, Video, soziale Netzwerke |
| 13 | Berater | `beruf-berater` | Berater, Unternehmensberater, Mentoren, Projektdienstleistungen |
| 14 | Marketing und soziale Netzwerke | `beruf-marketing` | Community-Manager, kleine Agenturen, Marketing-Freiberufler |
| 15 | Personal | `beruf-personalwesen` | Personalvermittlung, Personalberatungen, Personalabteilungen |
| 16 | Handwerk | `beruf-handwerk` | Elektriker, Installateure, Heizungsbauer, Maler, Techniker, Gärtner |
| 17 | Unternehmer, kleines Geschäft | `beruf-unternehmer` | wer alles macht: Verkauf, Verwaltung, Kundendienst, Inhalte |
| 18 | Tierarzt | `beruf-tierarzt` | Tierarztpraxen, Hundesalons, Zoofachhandel mit Praxis |

**Was alle gemeinsam haben:** Daten von Kunden oder Patienten werden anonymisiert, bevor sie an den Assistenten gehen (erfundene Namen, Beträge verändert, wenn sie nicht gebraucht werden); der Assistent bereitet Entwürfe und Material vor, **die fachliche Entscheidung und die Unterschrift sind Ihre**; und was Gesetz oder Berufskammer regeln (Schweigepflicht, Einwilligung, Werbung, Diagnose, Abrechnung), gilt vor jeder Bitte.
