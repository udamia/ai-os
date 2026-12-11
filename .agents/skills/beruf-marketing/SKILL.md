---
name: beruf-marketing
description: Der Alltag eines Community-Managers, Marketing-Freiberuflers oder einer kleinen Agentur mit seinem Assistenten: ein Redaktionsplan pro Marke, die Stimme jeder Marke nachgebildet, Auswertungen von Anzeigen und Beiträgen, Reel-Skripte, Angebote an Kunden, Monatsberichte, die der Kunde versteht, Wettbewerbsanalyse, Freigaben und Zahlungen. Er wird von anfangen eingeschaltet, wenn der Beruf Marketing oder soziale Netzwerke ist.
---

# Marketing und soziale Netzwerke: ein Monat Inhalte an einem Nachmittag, in der Stimme jeder Marke

Der Assistent ist Ihr Kreativteam auf Abruf: Redaktionspläne, Skripte, Anzeigen und Berichte. Der Unterschied zwischen allgemeinen Inhalten und Inhalten, die verkaufen, liegt darin, ihm die Stimme der Marke und die Daten zu dem zu geben, was vorher funktioniert hat.

## Was ich über Ihr Geschäft wissen muss (fragt `anfangen`)

- Wie viele Marken Sie betreuen und in welchen Branchen; was Sie für jede machen (Inhalte, Anzeigen, beides).
- Wie Sie abrechnen (monatliche Pauschale pro Paket, pro Kampagne, % des Werbebudgets) und was jedes Paket enthält (Stücke, Reels, Berichte, Anzeigenbetreuung).
- Ihr Freigabeablauf mit dem Kunden (wann, über welchen Kanal, wie viele Schleifen).
- Die Werkzeuge, die Sie nutzen (Planung, Gestaltung, Berichte).
- Ein Beispiel eines Monatsberichts und eines Angebots, die für Sie funktioniert haben.

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Der Redaktionsplan des Monats pro Marke | Prompt 1, am 25. |
| Die Stimme jeder Marke | Prompt 2, einmal pro Marke; sie bleibt in `referenzen/ton-<marke>.md` |
| Stücke und Skripte | `organische-inhalte` (der Maßstab) und `skripte-und-texte`; `viralitaet` für die Reel-Vorlage |
| Anzeigen | Prompt 3: Auswertung dessen, was lief, und 5 neue mit der DNA der Gewinner |
| Monatsbericht | Prompt 4: damit der Kunde ihn versteht und verlängert |
| Angebot an einen neuen Kunden | Prompt 5 |
| Wettbewerb | Prompt 6: die Lücke, die niemand füllt |
| Freigaben und Zahlungen | `nachfassen.csv` (Stück geschickt, freigegeben), `zahlungen.csv` (Monatspauschale) |

## Fertige Prompts

**1 · Der Redaktionsplan des Monats**
> Stell den Plan für [Monat] für [Marke] zusammen: Branche [Branche], Publikum [Beschreibung], Ziel des Monats [Verkäufe / Reichweite / Community]. [N] Stücke, gemischt aus lehrreich (40 %), Unterhaltung oder Trends (30 %), Belege von anderen (15 %) und Direktverkauf (15 %). Tabelle: Datum, Format (Reel, Karussell, Story, Beitrag), Aufhänger des Stücks, Handlungsaufruf. Jedes Stück kommt aus etwas Echtem der Marke (eine häufige Frage, eine Arbeit, eine Saison).

Neues Konto: mehr lehrreich; warmes Publikum: mehr Verkauf.

**2 · Die Stimme der Marke, nachgebildet**
> Das ist die Stimme von [Marke]. Echte Beispiele, wie sie schreibt: [3 Texte einfügen]. Liste zuerst die Regeln auf, die du erkennst (Ton, Anrede, Länge, Wörter, die sie nutzt, Wörter, die sie nicht nutzt, Emojis). Dann schreib diese Texte in genau dieser Stimme um: [einfügen]. Speichere die Regeln, damit sie wiederverwendet werden können.

Der Schritt «zuerst die Regeln auflisten» macht die Nachahmung doppelt so genau.

**3 · Auswertung von Anzeigen**
> Hier sind die Texte und Kennzahlen meiner letzten [N] Anzeigen auf [Plattform]: [Text + Reichweite, CTR, Kosten pro Ergebnis für jede]. 1) Welche Muster siehst du bei den Gewinnern? (Aufhänger, Länge, Blickwinkel, Handlungsaufruf) 2) Was haben die Verlierer gemeinsam? 3) Schreib 5 neue Anzeigen nach der DNA der Gewinner, mit Blickwinkeln, die sich voneinander unterscheiden, ohne Preis.

Machen Sie das alle 15 Tage: Es ist die Optimierungsbesprechung, für die niemand Zeit hat.

**4 · Ein Monatsbericht, den der Kunde versteht**
> Daten von [Marke] für den Monat: [wichtigste Kennzahlen und Vergleich mit dem Vormonat]. Stell den Bericht zusammen: 1) die Zusammenfassung in 3 Sätzen ohne Fachsprache, 2) was funktioniert hat und warum (mit dem Stück), 3) was nicht und was wir anpassen, 4) Plan für den nächsten Monat, 5) was ich vom Kunden brauche. Der Kunde ist kein Techniker: «Reichweite» ja; «CPM» erklärt oder weggelassen.

**5 · Von Notizen zum Angebot**
> Notizen aus dem Gespräch mit einem möglichen Kunden: [einfügen]. Stell das Angebot zusammen: 1) Analyse in seinen eigenen Worten, 2) Arbeitsplan nach Monat, 3) konkrete Lieferungen (Anzahl Stücke, Reels, Berichte), 4) was ich von ihm brauche (Zugänge, Freigaben innerhalb von 48 h, Material), 5) Investition [aus dem Datenblatt]. Eine Seite, verkaufend ohne Füllstoff.

**6 · Wettbewerbsanalyse**
> Hier ist öffentliches Material der Wettbewerber von [Marke]: Text ihrer Webseiten, aktive Anzeigen (aus der Meta-Werbebibliothek) und letzte Beiträge [einfügen]. Analysiere: 1) das Kernversprechen, das jeder nutzt, 2) welche Blickwinkel und Einwände sie bearbeiten, 3) welche Lücke sie offen lassen, die [Marke, mit dem, was sie besonders macht] füllen kann, 4) 5 Kampagnenideen für diese Lücke.

**7 · Reel-Skripte, die fesseln**
> Schreib 5 Reel-Skripte mit [Länge] Sekunden für [Marke], Publikum [Beschreibung]. Jedes: ein Aufhänger in den ersten 2 Sekunden (Bild + Satz + Text im Bild), Mittelteil in 3 filmbaren Punkten, Abschluss. Aufhänger, die Neugier oder Wiedererkennung wecken, kein leerer Klickköder. Ohne Preis.

## Typische Nachrichten

- **Stücke zur Freigabe schicken:** «Hier sind die Stücke der nächsten Woche: [Link]. Wenn Sie mir bis [Tag] Ihr OK geben, gehen sie wie geplant raus. Änderungen bitte gesammelt in einer Nachricht.»
- **Kunde, der nicht rechtzeitig freigibt:** «Damit die Stücke am [Tag] rausgehen, brauche ich heute Ihr OK. Wenn es nicht kommt, verschiebe ich sie auf die Woche danach, und diese Woche veröffentlichen wir [Plan B].»
- **Monatspauschale:** «Anbei die Rechnung für [Monat] über [Betrag], fällig am [Datum]. Der Monatsbericht hängt an.»
- **Wunsch außerhalb des Pakets:** «Das gehört nicht zum Paket mit [N] Stücken; ich kann es als Zusatz für [Betrag] machen oder in den nächsten Monat aufnehmen. Was ist Ihnen lieber?»

## Was nie gemacht wird

- **Nie Inhalte ohne die Stimme der Marke oder ohne Daten zu dem, was funktioniert hat:** Ohne das gibt der Assistent Meinungen; mit Daten optimiert er.
- **Veröffentlichen ohne menschlichen Blick:** Der Assistent macht 90 %; Sie geben die letzten 10 % dazu (die Note, das örtliche Detail).
- **Plattformrichtlinien und Werberegeln** jedes Landes: keine Aussagen über persönliche Merkmale des Betrachters, keine Versprechen zu Gesundheit oder Geld, keine erfundenen Kundenstimmen, keine Zahlen ohne Quelle. `landingpage-bewerten` hat die Liste für Anzeigen.
- Zugang zu Kundenkonten: mit eigenem Benutzer und minimalen Berechtigungen; nie Passwörter in diesem Ordner oder im Chat.
- Ergebnisse: werden berichtet, wie sie sind; Kennzahlen werden nicht geschönt.

## Diese Woche

Wählen Sie eine Marke und machen Sie alle ihre Wocheninhalte mit dem Assistenten (Plan, Skripte, Texte). Messen Sie die Stunden gegen Ihre normale Woche.
