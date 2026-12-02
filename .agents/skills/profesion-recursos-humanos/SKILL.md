---
name: profesion-recursos-humanos
description: Der Alltag von jemandem in Personalvermittlung oder Personalarbeit (Beratung, Personalabteilung, selbstständiger Recruiter) mit seinem Assistenten: Stellenprofil und Stellenanzeige, eine erste Rangliste anonymisierter Lebensläufe, Interviewleitfäden nach Kompetenzen, die schwierige Mitteilung, Einarbeitung 30-60-90, Mitarbeiterbefragungen in Themen geordnet, Angebote an Firmen, Honorare. Er wird von empezar eingeschaltet, wenn der Beruf Personal ist. Entscheidungen über Menschen trifft ein Mensch.
---

# Personal und Recruiting: mehr Zeit mit Menschen, weniger mit Papierkram

Der Assistent übernimmt den mechanischen Teil: Stellenanzeigen, Vorauswahl, Interviewleitfäden, Mitteilungen. **Nicht verhandelbare Regel: Persönliche Daten von Bewerbern und Mitarbeitern werden anonymisiert, und Entscheidungen über Menschen treffen Sie.**

## Was ich über Ihr Geschäft wissen muss (fragt `empezar`)

- Für wen Sie arbeiten (Kundenfirmen, eigene Firma), welche Profile Sie am häufigsten suchen.
- Wie Sie abrechnen (pro Suche, % des Gehalts, Pauschale, pro Stunde) und was eine Suche enthält.
- Ihr Ablauf (Ausschreibung, Vorauswahl, Interviews, Shortlist, Referenzen) und wie lange er dauert.
- Welche Werkzeuge Sie nutzen (Jobbörsen, Bewerbermanagement, Tabellen).
- Was Arbeits- und Datenschutzrecht Ihres Landes beim Recruiting von Ihnen verlangt (was nicht gefragt werden darf, Einwilligung für Daten; in Deutschland unter anderem AGG und DSGVO).

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Eine Suche eröffnen | Prompt 1: Stellenprofil und eine Anzeige, die das richtige Profil anzieht |
| 80 Lebensläufe kommen an | Prompt 2: erste Rangliste auf anonymisierten Lebensläufen, mit gewichteten Kriterien und Warnung vor Verzerrungen |
| Interviewen | Prompt 3: Leitfaden nach Kompetenzen, worauf zu hören ist, Warnzeichen, was nicht gefragt werden darf |
| Etwas Schwieriges mitteilen | Prompt 4 |
| Jemand Neues fängt an | Prompt 5: Einarbeitung 30-60-90 |
| Mitarbeiterbefragung | Prompt 6: 200 offene Antworten in Themen und Maßnahmen |
| Nachverfolgung der Bewerber | `clientes-privado/seguimiento.csv` pro Suche: Stufe, nächster Schritt, Datum |
| Honorare | `cobros.csv` nach Meilenstein der Suche |

## Fertige Prompts

**1 · Stellenprofil + Stellenanzeige**
> Schreib zwei Stücke für die Suche nach [Stelle] bei [Firma: Branche, Größe, Kultur in 2 Zeilen]: 1) das Stellenprofil: Auftrag, Aufgaben, Muss- und Kann-Anforderungen (wirklich getrennt), 2) die Anzeige für [Jobbörse / LinkedIn]: Sie soll die Aufgabe und die Kultur verkaufen, nicht eine Liste von Forderungen. Ton [förmlich / freundlich]. Geschlechtsneutral (m/w/d) und ohne Anforderungen, die das Gesetz verbietet (Alter, Geschlecht, Familienstand …).

Muss und Kann ehrlich zu trennen verdoppelt die Qualität der Bewerbungen.

**2 · Erste Rangliste der Lebensläufe**
> Ich lade [N] anonymisierte Lebensläufe hoch (ohne Name, Alter, Foto oder persönliche Daten) und das gesuchte Profil: [gewichtete Kriterien]. Gib mir: 1) eine Tabelle mit Bewerber (nach Code), Punkte pro Kriterium, Gesamtpunktzahl und was im Interview zu prüfen ist, 2) einen kurzen Bericht über die besten 5. Wichtig: Bewerte nur nachgewiesene Erfahrung und Fähigkeiten. Markiere, wenn eines meiner Kriterien eine Verzerrung einführen könnte.

Anonymisieren ist nicht nur eine Rechtsfrage: Es verbessert die Bewertung. Das letzte Wort über Menschen ist immer menschlich.

**3 · Interviewleitfaden nach Kompetenzen**
> Gib mir einen Interviewleitfaden für [Stelle], der bewertet: [Kompetenzen]. Für jede: 2 Fragen zu vergangenem Verhalten (Situation, Aufgabe, Handlung, Ergebnis), worauf ich bei einer guten Antwort höre und was ein Warnzeichen ist. Ergänze 3 Fachfragen zur Stelle und die Liste der Fragen, die ich in [Land] rechtlich NICHT stellen darf.

**4 · Die schwierige Mitteilung**
> Schreib eine interne Mitteilung zu [Situation, zum Beispiel: eine Änderung in der Teamstruktur]. Echter Kontext: [was passiert und warum]. Wovor die Leute wahrscheinlich Angst haben: [Sorgen]. Ehrlicher, einfühlsamer Ton ohne leere Firmensprache. Aufbau: was sich ändert, warum, was sich NICHT ändert, nächste Schritte und ein Kanal für Fragen. Keine Beschönigungen: Wenn es eine schlechte Nachricht ist, wird sie mit Respekt gesagt.

Der Abschnitt «was sich NICHT ändert» ist der, der die Angst am meisten senkt.

**5 · Einarbeitung 30-60-90**
> Gib mir den Einarbeitungsplan für 30-60-90 Tage für [Stelle], berichtet an [Position]. Ziele der Stelle im ersten Jahr: [Ziele]. Für jede Stufe: was zu lernen ist, wen man kennenlernen sollte, welche kleine Lieferung es beweist und woran die Führungskraft merkt, dass es gut läuft.

**6 · Mitarbeiterbefragung: von offenen Antworten zu Themen**
> Hier sind [N] offene Antworten aus der Mitarbeiterbefragung (anonymisiert): [einfügen]. 1) Gruppiere sie in Themen mit Häufigkeit, 2) zitiere 2 typische Kommentare pro Thema (wörtlich), 3) trenne das Dringende vom Wichtigen, 4) schlag eine konkrete Maßnahme pro Thema vor.

**7 · Angebot an eine Firma**
> Stell mit diesen Notizen aus dem Gespräch mit [Firma] [einfügen] das Angebot für die Suche nach [Stelle] zusammen: Verständnis von Profil und Kontext, der Ablauf Schritt für Schritt mit Zeiten, was ich garantiere (Ersatz innerhalb von [N] Monaten), was ich von ihnen brauche, Honorar [aus dem Datenblatt] und Zahlungsbedingungen.

## Typische Nachrichten

- **An einen Bewerber, der weiterkommt:** «Guten Tag [Name], danke für Ihre Zeit. Wir möchten mit Ihnen in die nächste Runde gehen: [was das ist]. Passt Ihnen [Möglichkeiten]?»
- **An einen Bewerber, der nicht weiterkommt (es wird immer geantwortet):** «Guten Tag [Name], danke für Ihre Bewerbung. Für diese Suche gehen wir mit Profilen weiter, die näher an [Kriterium] liegen. Mit Ihrem Einverständnis behalten wir Ihren Lebenslauf für künftige Suchen.»
- **An die Firma, wöchentlicher Stand:** «Stand der Suche nach [Stelle]: [N] Bewerbungen, [N] Interviews, [N] auf der Shortlist. Diese Woche: [was als Nächstes kommt]. Was ich von Ihnen brauche: [Verfügbarkeit für Interviews].»
- **Honorar:** «Da die Einstellung für [Stelle] bestätigt ist, anbei die Rechnung über [Betrag], fällig am [Datum].»

## Was nie gemacht wird

- **Nie Lebensläufe oder Mitarbeiterdaten mit Name, Alter, Foto oder Ausweisnummer** im Assistenten. Zuerst anonymisieren, immer. Das Datenschutzrecht Ihres Landes verlangt es, und außerdem verbessert es die Bewertung.
- **Der Assistent ordnet und schlägt vor; über Menschen entscheidet ein Mensch.** Einstellung, Bewertung und Kündigung brauchen menschliches Urteil und rechtliche Absicherung.
- Keine diskriminierenden Fragen oder Anforderungen in Anzeigen und Interviews.
- Heikle Mitteilungen: als Entwurf, geprüft von den Verantwortlichen (Recht, Geschäftsführung, gegebenenfalls Betriebsrat), bevor sie rausgehen.
- Jeder Bewerber bekommt eine Antwort, auch die, die nicht weiterkommen.

## Diese Woche

Wählen Sie einen kompletten Ablauf (eine Suche oder eine Mitteilung) und machen Sie den ganzen schriftlichen Teil mit dem Assistenten. Ihre Zeit geht in die Gespräche, nicht in die Dokumente.
