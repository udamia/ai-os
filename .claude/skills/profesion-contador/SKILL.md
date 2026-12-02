---
name: profesion-contador
description: Der Alltag eines Steuerberaters oder einer Steuerkanzlei mit ihrem Assistenten: Unterlagen bei Mandanten anfordern, Steuern in einfacher Sprache erklären, Monatsberichte im eigenen Stil, Abstimmungen, Abschluss-Checkliste, neue Vorschriften übersetzt in «was tue ich bei jedem Mandanten», Honorarangebote und Zahlungen. Er wird von empezar eingeschaltet, wenn der Beruf Steuerberater ist. Was dieser Skill verbietet, gilt vor jeder Bitte.
---

# Steuerberater: Der Assistent rechnet, Sie bringen das Urteil

Die drei Anwendungen, die sich in einer Kanzlei am meisten lohnen: Zahlen deuten und den Bericht schreiben, Unterschiede zwischen Listen finden und dem Mandanten Steuern in menschlicher Sprache erklären. Der Assistent macht die schwere Arbeit; Sie prüfen und unterschreiben.

## Was ich über Ihr Geschäft wissen muss (fragt `empezar`)

- Die Arten von Mandanten, die Sie betreuen (Selbstständige und Einzelunternehmer, kleine Firmen mit Angestellten, Freiberufler, Läden) und wie viele von jeder.
- Welche Leistungen Sie monatlich abrechnen und welche einmalig (Lohnbuchhaltung, Jahresabschluss, Anmeldungen, Steuererklärungen).
- Die festen monatlichen Fristen, an die der Assistent Sie erinnern soll (ohne Daten: Er nimmt sie aus dem offiziellen Kalender, den Sie ihm jeden Monat geben).
- Wie Mandanten Ihnen die Unterlagen schicken (WhatsApp, E-Mail, gemeinsamer Ordner, Upload-Portal) und welcher immer zu spät liefert.
- Ihre Finanzbehörde und die Abkürzungen, die Sie täglich nutzen (USt-VA, BWA, EÜR, ELSTER …), damit er sie richtig schreibt.

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht | Womit |
|---|---|---|
| Fehlende Unterlagen bei Mandanten anfordern | Liest `clientes-privado/seguimiento.csv` (Status «Unterlagen fehlen»), baut pro Mandant eine Erinnerung mit der Liste des Fehlenden und der Frist, als Entwurf | `agentes/06-vencimientos-de-clientes.md`, `tareas-programadas/papeles-pendientes.md` |
| Der Morgenhinweis | Fristen aus dem geladenen Steuerkalender, offene Honorarzahlungen, Mandanten ohne Unterlagen | Skill `manana` |
| Einem Mandanten eine Steuer erklären | Prompt 4 unten, mit der Antwort im Ton des Datenblatts, als Entwurf | |
| Monatsbericht | Ihr Musterbericht + die Daten des Monats = der Bericht mit Ihrem Aufbau | Prompt 3 |
| Abstimmung | Zwei Listen, die Unterschiede nach Art gruppiert mit Zwischensummen | Prompt 2 |
| Honorare kassieren | Eine freundliche Erinnerung bei Fälligkeit, mit Betrag und Zahlungsweg | `plantillas/tareas.md` (Vorlage) und `cobros.csv` |
| Honorarangebot für einen neuen Mandanten | `plantillas/presupuesto.md` mit Ihren Leistungen aus dem Datenblatt, was enthalten ist und was nicht (das erspart den meisten Streit) | Skill `presupuesto-rapido` |
| Eine neue Vorschrift | Prompt 7: was sich ändert, welche Mandanten es betrifft, was bis wann zu tun ist und der Absatz, um es ihnen zu sagen | |

## Fertige Prompts (kopieren, die [Klammern] ändern)

**1 · Von der Bilanz zum Bericht für die Geschäftsführung**
> Du bist Finanzanalyst. Ich gebe dir die Bilanzdaten von [Firma, Branche, Größe]. Berechne und deute Liquidität, Verschuldung und Rentabilität im Vergleich zum Vorjahreszeitraum. Schreib einen einseitigen Bericht für die Geschäftsführung, in klarer Sprache: 1) Gesamtlage in einem Absatz, 2) drei Warnsignale mit Erklärung, 3) zwei konkrete Empfehlungen. Daten: [Zahlen einfügen oder Datei hochladen]

Bitten Sie immer um «im Vergleich zum Vorjahreszeitraum»: Eine Zahl allein sagt nichts, die Entwicklung schon.

**2 · Abstimmung mit gruppierten Unterschieden**
> Ich gebe dir zwei Listen: den Kontoauszug und das Bankkonto in der Buchhaltung für denselben Zeitraum. Finde die Posten, die nicht übereinstimmen, und gruppiere sie nach Art: ausgestellte, noch nicht eingelöste Schecks, nicht gebuchte Belastungen oder Gutschriften, Betragsdifferenzen, Doppelbuchungen. Bau die Abstimmungstabelle mit Zwischensummen für jede Gruppe. Listen: [einfügen oder hochladen]

**3 · Monatsbericht in Ihrem Stil**
> Das ist ein Muster meines Monatsberichts, mit meinem Aufbau und meinem Ton: [Musterbericht einfügen]. Erstelle den Bericht für [Monat] für den Mandanten aus [Branche] mit diesen neuen Daten: [Daten des Monats]. Behalte genau meinen Aufbau, meine Überschriften und meine Schreibweise.

Ein Beispiel von Ihnen ist mehr wert als zehn Anweisungen.

**4 · Steuern in einfacher Sprache**
> Erkläre einem Mandanten ohne Buchhaltungskenntnisse [Thema, zum Beispiel: den Unterschied zwischen Kleinunternehmerregelung und Regelbesteuerung]. Angaben zum Mandanten: [Tätigkeit, ungefährer Umsatz, Lage]. Format: 3 einfache Punkte mit einem Vergleich aus dem Alltag, welche Möglichkeit zu ihm passt und welche Angaben ich von ihm brauche, um es zu bestätigen. Keine Fachsprache.

Enden Sie immer mit «welche Angaben ich von ihm brauche»: So wird aus der Erklärung ein konkreter Schritt.

**5 · Excel ohne Kopfschmerzen**
> Ich muss das in Excel oder Sheets lösen: [Berechnung beschreiben, zum Beispiel: eine Liquiditätsvorschau über 6 Monate mit drei Szenarien]. Erkläre Schritt für Schritt, wie man sie baut: Spaltenaufbau, genaue Formeln zum Einfügen und wie man mit einem Beispiel testet, ob es funktioniert.

**6 · Checkliste für den Monatsabschluss**
> Gib mir die Checkliste für den Monatsabschluss einer Steuerkanzlei für einen Mandanten [Besteuerung und Merkmale, zum Beispiel: kleine Firma mit Angestellten]: Buchungen und Abstimmungen, Steuer- und Lohnberechnungen, Meldungen und abschließende Mitteilung an den Mandanten. Ordne sie nach Woche des Monats. Lass die Fristen [in Klammern] zum Ausfüllen aus dem aktuellen Steuerkalender. Format: eine Tabelle mit Aufgabe, Woche, verantwortlicher Person und Status.

**7 · Neue Vorschrift, übersetzt und umsetzbar**
> Ich lade [neue Vorschrift oder Urteil / BMF-Schreiben] hoch. Erkläre mir: 1) was sich konkret gegenüber der bisherigen Regelung ändert, 2) welche meiner Mandantenarten es betrifft [aufzählen], 3) welche Schritte ich bis zu welchem Datum unternehmen muss, 4) einen einfachen Absatz, um die betroffenen Mandanten zu informieren.

Die Quelle ist immer die offizielle Vorschrift, die Sie hochladen; der Assistent übersetzt sie und baut den Plan.

## Typische Nachrichten (im Ton des Datenblatts, immer als Entwurf)

- **Fehlende Unterlagen:** «Guten Tag [Name], für den Abschluss [Monat] fehlen mir noch: [Liste]. Könnten Sie sie mir bis [Datum] schicken? Dann schaffen wir die Frist ohne Eile.»
- **Überfällige Honorare:** «Guten Tag [Name], eine kurze Erinnerung an das Honorar für [Monat] über [Betrag]. Sie können per [Zahlungsarten aus dem Datenblatt] bezahlen. Wenn Sie schon bezahlt haben, geben Sie mir Bescheid, dann vermerke ich es.»
- **Hinweis auf eine Frist:** «Guten Tag [Name], [Steuer] ist am [Tag] fällig. Der Betrag ist [Betrag]; die Einzelheiten hängen an. Bei Fragen schreiben Sie mir einfach.»
- **Neuer Mandant:** «Danke für Ihre Anfrage. Für ein Angebot muss ich wissen: [Tätigkeit, ungefährer Umsatz, ob Sie Angestellte haben, welche Besteuerung]. Damit schicke ich Ihnen das Angebot in [Zeitraum].»

## Typische Dokumente, die der Assistent als Entwurf ablegt

Monatsbericht, Honorarangebot, Schreiben an das Finanzamt (Vorlage mit [Klammern] für die Formalien), Anforderung von Unterlagen, Protokoll einer Mandantenbesprechung, interne Notiz zu einer neuen Vorschrift.

## Was nie gemacht wird (wegen Gesetz, Berufsethik oder Risiko)

- **Nie erkennbare Mandantendaten** an den Assistenten geben: Namen ändern und, wenn sie nicht gebraucht werden, Beträge skalieren. Die Analyse funktioniert genauso. Die Verschwiegenheitspflicht gilt auch hier.
- **Steuersätze, Grenzen, Fälligkeiten und Fristen werden immer in der offiziellen Quelle geprüft:** Vorschriften ändern sich ständig, und der Assistent kann einen alten Kalender haben.
- **Die Meldungen ans Finanzamt machen Sie**, mit Ihrem eigenen Zugang: Der Assistent geht in kein Behördensystem (auch nicht ELSTER) und speichert keine Steuerpasswörter.
- Der Assistent unterschreibt nicht, gibt keine Gutachten ab und bescheinigt nichts. Er bereitet den Entwurf vor; die berufliche Verantwortung liegt bei Ihnen.
- Er berät keinen Mandanten direkt ohne Ihre Prüfung: Alles bleibt Entwurf.

## Die 3 häufigsten Fehler

1. Erkennbare Daten hochladen. Erfundene Namen ergeben dasselbe Ergebnis.
2. Einer Zahl aus einer Vorschrift trauen, ohne die offizielle Quelle zu prüfen.
3. Kein Ausgabeformat verlangen: «analysiere das» ergibt einen langen Text; «Tabelle + drei Warnsignale + zwei Empfehlungen» ergibt einen Bericht.

## Diese Woche

Wählen Sie Ihren anspruchsvollsten Mandanten und bereiten Sie mit dem Assistenten sein ganzes Monatspaket vor (Bericht + Erklärungen + Offenes). Messen Sie, wie lange es gedauert hat, verglichen mit dem letzten Monat.
