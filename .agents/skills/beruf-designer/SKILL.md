---
name: beruf-designer
description: Der Alltag eines selbstständigen Designers, Fotografen, Videografen oder Kreativen mit seinem Assistenten: das Briefing des Kunden (die Fragen vor dem Angebot), Angebote nach Umfang mit Korrekturschleifen, die E-Mail «das war nicht im Angebot», Präsentation von Entwürfen, Texte für Stücke, Verträge und Nutzungsrechte als Entwurf, Portfolio und eigene Inhalte, Zahlungen nach Abschnitten. Er wird von anfangen eingeschaltet, wenn der Beruf Design oder kreative Arbeit ist.
---

# Design und kreative Arbeit: berechnen, was es wert ist, und die endlosen Schleifen beenden

Was einem selbstständigen Kreativen am schwersten fällt, ist nicht die Arbeit: Es ist das Briefing, das nie kommt, der Umfang, der sich immer weiter dehnt, und die Zahlung, die zu spät kommt. Der Assistent bringt alle drei in Ordnung.

## Was ich über Ihr Geschäft wissen muss (fragt `anfangen`)

- Was Sie machen (Markenauftritt, Stücke für soziale Netzwerke, Web, Fotografie, Video, Illustration) und für welche Art von Kunden.
- Wie Sie abrechnen (pro Projekt, pro Stunde, Monatspaket), was enthalten ist und wie viele Korrekturschleifen.
- Ihre Regel zu Anzahlung, Lieferungen, Enddateien und Nutzungsrechten.
- Die 5 Fragen, die Sie beantwortet brauchen, bevor Sie ein Angebot machen.
- Ihre Werkzeuge und das Format, in dem Sie liefern.

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Neuer Kunde | Prompt 1: der Briefing-Fragebogen, den Sie vor dem Angebot schicken |
| Angebot | Prompt 2: nach Umfang, mit Schleifen, Zeiten, was nicht enthalten ist, Anzahlung |
| «Kannst du das noch ändern?» außerhalb des Umfangs | Prompt 3: die freundliche und bestimmte E-Mail mit dem Zusatz |
| Einen Entwurf präsentieren | Prompt 4: der rote Faden der Präsentation (Problem, Idee, Anwendungen) |
| Texte für Stücke | `skripte-und-texte` für Anzeigen; für Stücke der Text im Ton des Kunden |
| Vertrag und Nutzungsrechte | Prompt 5: der Entwurf mit dem, was üblicherweise drinsteht; ein Anwalt prüft ihn, wenn der Betrag es verlangt |
| Zahlungen nach Abschnitten | `zahlungen.csv` (Anzahlung, Freigabe, Lieferung) |
| Portfolio und soziale Netzwerke | `organische-inhalte`: jede fertige Arbeit, der Weg und das Ergebnis |

## Fertige Prompts

**1 · Der Briefing-Fragebogen**
> Stell den Fragebogen zusammen, den ich einem Kunden schicke, bevor ich ein Angebot für [Art der Arbeit] mache: 8 bis 12 Fragen, geordnet (was, für wen, wofür, was es heute gibt, was gefällt und was nicht, mit Beispielen, Zeitrahmen, geschätztes Budget, wer freigibt, welche Dateien vorhanden sind). Freundlicher Ton; jede Frage mit einer Beispielantwort, damit sie nicht leer bleibt. Eine Fassung für ein Formular und eine für WhatsApp.

**2 · Angebot nach Umfang**
> Stell mit diesem Briefing [einfügen] das Angebot für [Arbeit] mit meiner Preisliste zusammen: 1) was ich verstehe, dass gebraucht wird (in den Worten des Kunden), 2) Umfang nach Abschnitten mit konkreten Lieferungen, 3) wie viele Korrekturschleifen enthalten sind und was eine weitere kostet, 4) Zeiten ab Freigabe jedes Abschnitts, 5) was nicht enthalten ist (Texte, Fotos, Druck, Hosting …), 6) Anzahlung, Zahlungsbedingungen und Nutzungsrechte. Gültig [laut Datenblatt]. Eine Seite.

**3 · «Das war nicht im Angebot»**
> Der Kunde bittet um [Änderung], nachdem er [Abschnitt] freigegeben hat. Schreib eine freundliche und bestimmte Nachricht: Ich verstehe den Wunsch, er liegt außerhalb des vereinbarten Umfangs (die Zeile aus dem Angebot zitieren), ich mache es gern als Zusatz für [Betrag und Tage], oder wir nehmen es in den nächsten Abschnitt auf. Ohne Entschuldigung, ohne die Tür zu schließen. Fassung für E-Mail und Fassung für WhatsApp.

**4 · Einen Entwurf präsentieren**
> Stell für die Präsentation von [Markenauftritt / Kampagne / Webseite] bei [Kunde, Branche] den Ablauf zusammen: 1) das Problem in seinen Worten, 2) die Idee in einem Satz, 3) warum sie das Problem löst, 4) Anwendungen (wo man sie sieht), 5) was als Nächstes kommt und was ich von ihm brauche. Und die 5 wahrscheinlichsten Einwände mit ihren Antworten.

**5 · Vertrag und Nutzungsrechte (Entwurf)**
> Stell den Entwurf eines Dienstleistungsvertrags für [Art der Arbeit] zusammen mit: Parteien [in Klammern], Umfang (aus dem Angebot), Zeiten, Zahlungen, Schleifen, Einräumung von Nutzungsrechten (was der Kunde mit der Arbeit tun darf und was nicht), Nutzung in meinem Portfolio, was bei Abbruch passiert, Eigentum an den offenen Dateien. Sag mir, welche Klauseln je nach Land ein Anwalt prüfen sollte.

**6 · Text für ein Stück**
> Für [Stück: Beitrag, Flyer, Banner] für [Kunde, Branche], in diesem Ton [Beispiele des Kunden einfügen]: 3 Möglichkeiten für die Überschrift (bis zu 6 Wörter), eine Unterzeile in einer Zeile, ein Handlungsaufruf. Keine leeren Adjektive, keine überflüssigen Ausrufezeichen.

## Typische Nachrichten

- **Neue Anfrage:** «Danke für Ihre Nachricht! Für ein genaues Angebot hier 8 kurze Fragen: [Link oder Liste]. Damit schicke ich Ihnen das Angebot in [Zeitraum].»
- **Anzahlung:** «Zum Start brauche ich die Anzahlung von [50 %] ([Betrag]) per [Zahlungsarten]. Sobald sie da ist, beginne ich am [Datum], und die erste Lieferung ist am [Datum].»
- **Lieferung:** «Hier ist der [Abschnitt]: [Link]. Sie haben [N] Korrekturschleifen inklusive; schicken Sie mir bitte alle Anmerkungen gesammelt in einer Nachricht, dann kommen wir schnell voran.»
- **Schlusszahlung:** «Die Enddateien sind fertig, deshalb hier der Restbetrag über [Betrag]. Sobald er da ist, schicke ich Ihnen die offenen Dateien und die unterschriebene Rechteeinräumung.»

## Was nie gemacht wird

- **Enddateien werden nicht vor der Schlusszahlung geliefert.** Der Assistent schickt keine Liefer-Links: Das machen Sie.
- Preise nur aus dem Datenblatt; kein «ich mache es Ihnen günstiger» durch den Assistenten.
- Rechte: Nie Bilder, Schriften oder Musik ohne Lizenz in einer Kundenarbeit nutzen; was mit KI erzeugt ist, wird dem Kunden offengelegt, wenn Lizenz oder Vertrag es verlangen.
- Eine Arbeit kommt nicht ins Portfolio, bevor der Kunde sie veröffentlicht hat, außer er erlaubt es.
- Der Vertrag ist ein Entwurf: Wenn der Betrag groß ist, prüft ihn ein Anwalt.

## Diese Woche

Schicken Sie jeder neuen Anfrage den Briefing-Fragebogen, bevor Sie ein Angebot machen. Zählen Sie, wie viel Hin und Her Sie sich gespart haben.
