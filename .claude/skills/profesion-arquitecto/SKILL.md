---
name: profesion-arquitecto
description: Der Alltag eines Architekten, Büros oder Bauunternehmers mit seinem Assistenten: Baubeschreibungen, Mengenermittlung und Kostenschätzung nach Gewerken, Bauvorschriften mit zitiertem Paragrafen, die schwierige Baustellen-E-Mail (Nachträge, Verzögerungen), vom ersten Gespräch zum Honorarangebot, Baustellenberichte, jedes Projekt als Inhalt. Er wird von empezar eingeschaltet, wenn der Beruf Architekt oder Bau ist. Die fachliche Verantwortung ist Ihre.
---

# Architektur und Bau: weniger Zeit mit Berichten und Baustellen-E-Mails, mehr Zeit zum Entwerfen

Der Assistent glänzt bei dem Teil, den Ihnen niemand zu genießen beigebracht hat: Baubeschreibungen, Kostenschätzungen, Bauvorschriften und die schwierige Kommunikation auf der Baustelle. Sie geben ihm die technischen Daten, und er gibt Ihnen das Dokument fertig zum Feinschliff zurück.

## Was ich über Ihr Geschäft wissen muss (fragt `empezar`)

- Was Sie machen (Entwurf, Bauleitung, Bauausführung, Umbauten, Innenarchitektur) und in welcher Größenordnung.
- Wie Sie abrechnen (nach HOAI, Prozent der Baukosten, pro m², pro Leistungsphase, pro Stunde) und was jede Phase enthält.
- Die Landesbauordnung und der Bebauungsplan Ihrer Gemeinde (nach `referencias/` hochgeladen, damit der Assistent Paragrafen zitiert).
- Ihre Vorlagen: Ihre beste Baubeschreibung, Ihr Aufbau der Mengenermittlung, Ihr Honorarangebot (anonymisiert, nach `referencias/`).
- Die Baustellensituationen, die Sie am schwersten kommunizieren können (Nachträge, Verzögerungen, Änderungswünsche des Bauherrn).

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Baubeschreibung | Prompt 1, mit Ihrer Vorlage als Muster |
| Mengenermittlung und Kostenschätzung | Prompt 2: der vollständige Aufbau nach Gewerken mit Einheiten; Sie tragen Mengen und Preise ein |
| Bauvorschriften | Prompt 3: mit Paragraf und Seite, um es in Sekunden zu prüfen |
| Die schwierige E-Mail | Prompt 4: professionell, einfühlsam und bestimmt, mit Kurzfassung für WhatsApp |
| Neuer Bauherr | Prompt 5: von den Notizen des Gesprächs zum Angebot mit «was nicht enthalten ist» |
| Baustellenverfolgung | Der Wochenbericht an den Bauherrn: Fortschritt, nächste Schritte, Entscheidungen, die Sie von ihm brauchen, als Entwurf |
| Zahlungen nach Abschnitten | `cobros.csv` mit jeder Abschlagsrechnung oder Phase |
| Inhalte | Prompt 6: aus jedem fertigen Projekt ein Monat Beiträge (`contenido-organico`) |

## Fertige Prompts

**1 · Professionelle Baubeschreibung**
> Schreib die Baubeschreibung für [Projekt, zum Beispiel: ein zweigeschossiges Einfamilienhaus mit 180 m²]. Technische Daten: [Lage, Raumprogramm, Bauweise, Ausstattung, Haustechnik, Entwurfsidee]. Technischer und professioneller, aber klarer Ton, passend für [die Baubehörde / den Bauherrn / einen Wettbewerb]. Aufbau: Lage auf dem Grundstück, Entwurfsidee, Materialien, Haustechnik. Erfinde keine technischen Daten: Lass, was fehlt, [in Klammern]. Nutze diese Beschreibung von mir als Stilmuster: [einfügen]

**2 · Mengenermittlung und Kostenschätzung nach Gewerken**
> Gib mir den Aufbau der Mengenermittlung und Kostenschätzung nach Gewerken für [Art der Arbeit, zum Beispiel: einen Anbau von 60 m² mit Bad und Küche]. Nimm alle typischen Gewerke und Positionen mit ihrer Einheit auf (m², m³, lfm, Stück, pauschal). Lass die Mengen [in Klammern]. Eine Tabelle pro Gewerk, mit Zwischensummen und einer Position für Unvorhergesehenes. Am Ende: Welche Positionen werden bei dieser Art von Arbeit oft vergessen?

Allein diese letzte Liste lohnt den Tag.

**3 · Bauvorschriften mit zitiertem Paragrafen**
> Ich lade [die Landesbauordnung / den Bebauungsplan] für [Gemeinde] hoch. Für ein Grundstück von [Maßen] im Gebiet [Festsetzung] sag mir: GRZ und GFZ, maximale Höhe, erforderliche Abstandsflächen, zulässige Nutzungen und Stellplatzpflicht. Jede Antwort mit Paragraf und der Seite, auf der er steht.

Den Paragrafen zu zitieren ist nicht verhandelbar: So prüfen Sie in Sekunden und sind gegenüber der Behörde abgesichert.

**4 · Die schwierige Baustellen-E-Mail**
> Schreib eine E-Mail an [Bauherrn / Unternehmer] zu [Situation, zum Beispiel: ein nicht geplanter Nachtrag für eine statische Verstärkung]. Kontext: [was passiert ist, Beträge, Zeiten]. Ziel: [was passieren soll]. Professionell und einfühlsam, aber bestimmt: ohne sich zu oft zu entschuldigen und ohne Zweifel an den nächsten Schritten. Gib mir auch eine Kurzfassung für WhatsApp.

**5 · Vom Gespräch zum Angebot**
> Das sind meine Notizen aus dem Gespräch mit einem möglichen Bauherrn: [einfügen]. Stell ein Angebot für die Planungsleistungen zusammen: 1) was der Bauherr braucht, in seinen Worten, 2) Umfang nach Phasen, 3) was enthalten ist und was nicht, 4) Honorar und Zahlungsbedingungen [aus dem Datenblatt oder in Klammern]. Warmer, professioneller Ton, eine Seite.

Der Punkt «was nicht enthalten ist» erspart Ihnen 80 % der späteren Streitigkeiten.

**6 · Ihr Projekt als Inhalt**
> Ich habe dieses Projekt abgeschlossen: [kurze Beschreibung, Herausforderungen, Lösungen, Materialien]. Gib mir 3 Instagram-Beiträge: 1) die Geschichte des Projekts (Problem → Lösung), 2) ein technisches Detail einfach erklärt, 3) das Vorher und Nachher aus Sicht des Bauherrn. Jeder mit einem Aufhänger am Anfang, 5 bis 8 Zeilen Text und Hashtags der Branche. Keine Preise.

**7 · Wöchentlicher Baustellenbericht**
> Stell mit diesen Notizen der Woche [einfügen] den Bericht für den Bauherrn zusammen: Fortschritt nach Gewerken (in %), was gemacht wurde, was als Nächstes kommt, Entscheidungen, die ich von ihm mit Frist brauche, und vorgeschlagene Fotos. Klarer Ton, ohne unnötige Fachsprache, eine Seite.

## Typische Nachrichten

- **Neue Anfrage:** «Danke für Ihre Nachricht. Um Sie einschätzen zu können, brauche ich: [was Sie vorhaben, wo, ungefähre Fläche, ob Sie Pläne haben, Zeitrahmen und geschätztes Budget]. Damit vereinbaren wir einen Ortstermin oder ein Gespräch.»
- **Ortstermin:** «Ich bestätige den Ortstermin am [Tag] um [Uhrzeit] in [Adresse]. Wenn Sie Pläne oder Fotos haben, schicken Sie sie mir bitte vorher.»
- **Nachtrag (WhatsApp):** «[Name], es ist [Situation] aufgetreten, die nicht in der Kostenschätzung stand. Das bedeutet [Betrag und Tage]. Die Einzelheiten schicke ich Ihnen per E-Mail; ich brauche Ihr OK bis [Datum], damit die Baustelle nicht stillsteht.»
- **Abschlagsrechnung:** «Anbei die Abschlagsrechnung für Abschnitt [n] über [Betrag], mit dem Baufortschritt im Detail. Fällig am [Datum].»

## Was nie gemacht wird

- **Lassen Sie ihn keine technischen Daten erfinden:** Geben Sie ihm Maße, Materialien und Bauweise, oder lassen Sie ihn Klammern setzen.
- **Nie die Vorschriften nutzen, an die er sich «erinnert»:** immer die aktuelle Fassung Ihrer Gemeinde als Datei hochgeladen und das Zitat geprüft.
- Statik und Haustechnik berechnen die zuständigen Fachleute: Der Assistent ersetzt keine Berechnung und unterschreibt keinen Plan.
- Schwierige E-Mails werden vor dem Senden zweimal gelesen: Der Assistent entwirft, Sie setzen den endgültigen Ton mit Ihrem Bauherrn.
- Keine Fotos von Projekten der Bauherren in sozialen Netzwerken ohne deren Erlaubnis.

## Diese Woche

Jedes Textdokument im Büro (Baubeschreibung, Baustellen-E-Mail, Angebot) beginnt beim Assistenten. Sie zeichnen und entscheiden; er schreibt den ersten Entwurf.
