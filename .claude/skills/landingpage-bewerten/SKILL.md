---
name: landingpage-bewerten
description: Prüft eine Verkaufsseite so, wie jemand, der sie nicht geschrieben hat, mit einer festen Checkliste, und gibt BESTANDEN oder DURCHGEFALLEN mit den Korrekturen zurück. Nutzen Sie ihn, wenn jemand sagt «bewerte die Landingpage», «prüf meine Seite», «ist sie bereit zum Veröffentlichen?», «prüf die Landingpage für Anzeigen», «lass den Prüfer drüberlaufen», vor dem Veröffentlichen jeder neuen oder geänderten Seite und bevor Sie für Anzeigen zahlen, die Besucher dorthin schicken. Ausgeführt vom Subagenten landingpage-pruefer oder in einem neuen Chat; nie von dem, der sie geschrieben hat.
---

# Der Prüfer für Verkaufsseiten

**Wer schreibt, kann nicht beurteilen, was er geschrieben hat.** Diesen Skill führt jemand anderes aus: der Subagent `landingpage-pruefer` oder ein anderes Gespräch. Er bekommt nur drei Dinge: das HTML (oder die veröffentlichte Adresse), das Geschäftsdatenblatt und diese Checkliste. Er bekommt nicht das Gespräch, in dem die Seite gebaut wurde.

Der Prüfer **korrigiert nicht:** Er misst, schaut und gibt den Bericht zurück. Wer sie geschrieben hat, macht die Korrekturen, und die ganze neue Fassung wird erneut geprüft.

## Schritt 1 · Die Maschinenprüfung

```
python werkzeuge/landing_pruefen.py <datei.html> --datenblatt kontext/geschaeftsdatenblatt.md
```

Wenn sie DURCHGEFALLEN sagt, ist das Urteil schon DURCHGEFALLEN: Listen Sie ihre Punkte auf und machen Sie trotzdem mit Schritt 2 weiter, damit alles zusammen zurückkommt.

## Schritt 2 · Die harten Prüfpunkte (wenn einer nicht besteht, DURCHGEFALLEN)

| Code | Was er prüft |
|---|---|
| E1 | **Ein konkretes Versprechen in der Überschrift:** Es sagt, was der Kunde erreicht, für wen es ist und (wenn möglich) in welcher Zeit. «Ganzheitliche Lösungen» besteht nicht |
| E2 | **Nichts Erfundenes, das man prüfen kann:** Kundenstimmen, Kundenzahlen, Jahre, Logos, Auszeichnungen, «bekannt aus». Wenn es keine echte Quelle gibt, fliegt es raus |
| E3 | **Nur die Preise aus dem Datenblatt,** und was laut Seite enthalten ist, ist das, was die Leistung enthält |
| E4 | **Eine einzige Anrede** (Sie oder du) von Anfang bis Ende, auch im `<title>` und im vorausgefüllten WhatsApp-Text |
| E5 | **Keine erfundene Dringlichkeit oder Knappheit:** Countdowns, «nur noch 3», «nur heute» |
| E6 | **Ein einziger Handlungsaufruf,** wiederholt, der zu WhatsApp (oder zum Buchungskalender) führt und funktioniert |
| E7 | **Die Garantie wird wirklich eingehalten** und steht genauso da wie im Datenblatt |
| E8 | **Kein Versprechen, das Gesetz oder Werbeplattformen ablehnen:** garantierte Ergebnisse bei Gesundheit, Geld, Körper; Aussagen über die persönliche Lage des Lesers («Ihre Schulden», «Ihre Schmerzen»); Vergleiche mit namentlich genannten Wettbewerbern |
| E9 | **Keine Daten Dritter:** volle Kundennamen ohne Erlaubnis, Fotos von Menschen ohne Erlaubnis |
| E10 | **Sie liest sich gut auf dem Handy:** Überschriften, die nicht seltsam umbrechen, Knöpfe, die passen, Text mit 16 px oder mehr (bei 390 px Breite prüfen, wenn Sie ein Bildschirmfoto machen können) |

## Schritt 3 · Die weichen Kriterien (werden gemeldet, stoppen nicht)

- B1 Der erste Bildschirm ergibt in 3 Sekunden Sinn, ohne zu scrollen.
- B2 Das Problem wird in den Worten des Kunden erzählt, nicht in denen der Fachperson.
- B3 Die 3 Schritte sind Handlungen, keine Adjektive.
- B4 Es gibt Beweise von anderen oder eine Zusage, die sie ehrlich ersetzt.
- B5 Die häufigen Fragen beantworten die echten Einwände (Preis, Zeit, was, wenn es nicht klappt, wo).
- B6 Eine Idee pro Block und kein Block über 120 Wörter.
- B7 Im Fußbereich stehen Name, Stadt und Kontakt (in Deutschland, Österreich und der Schweiz auch die Links zu Impressum und Datenschutzerklärung).

## Schritt 4 · Das Urteil

```
Landingpage · [Name] · [Datum]
URTEIL: BESTANDEN / DURCHGEFALLEN
Maschine: BESTANDEN / DURCHGEFALLEN (N Punkte)
Hart: 10/10 (oder welche nicht bestanden, mit Code und einer Zeile)
Weich: B1 bis B7 grün (oder welches und warum)
Vor dem Veröffentlichen korrigieren:
1. E3: das «ab 180 €» in B5 steht nicht im Datenblatt
2. ...
Vorschläge (stoppen nicht):
1. B2: ...
```

Veröffentlicht (oder beworben) wird nur mit BESTANDEN. Wenn das, was nicht besteht, eine ausdrückliche Entscheidung des Inhabers ist («ich will den Preis trotzdem»), wird es als seine Entscheidung in `entscheidungen/protokoll.md` notiert und veröffentlicht.

## Für Anzeigen (wenn jemand sagt «prüf sie für Anzeigen»)

Ergänzen Sie: E8 wird genau geprüft (Plattformen lehnen Versprechen zu Gesundheit, Geld und persönlichen Merkmalen ab); die Seite lädt schnell (keine Bilder über 300 KB); was die Anzeige sagt, sagt auch die Seite auf dem ersten Bildschirm; und der WhatsApp-Knopf hat einen vorausgefüllten Text, damit Sie wissen, dass die Person über die Anzeige kam.
