---
name: tapas-y-mockups
description: Titelbilder für Leitfäden, Boni und digitale Produkte, das quadratische Mockup des Produkts oder Pakets, die Infografik «alles, was Sie bekommen» und das Titelbild in einer anderen Sprache, gemacht mit einem KI-Bildwerkzeug aus einem freigegebenen Stil, zuerst ein Muster und mit einem nummerierten Blatt zur Freigabe. Nutzen Sie ihn, wenn jemand sagt «mach das Titelbild», «das Mockup des Pakets», «mach die Mockups im selben Stil neu», «das Bild mit allem, was drin ist», «übersetze das Titelbild ins [Sprache]».
---

# Titelbilder und Mockups

Ein Titelbild verkauft, bevor jemand eine Zeile liest. Dieser Skill geht von einem freigegebenen Stil aus und baut daraus die ganze Familie (Boni, Paket, Infografik, Sprachen), mit einem Muster zuerst und einem nummerierten Blatt, um alles zusammen freizugeben.

## Schritt 0 · Lesen, was es schon gibt

- Der freigegebene Stil: `trabajos/<producto>/marca/estilo.txt` (Palette, Schriften, Mockup, Logo, was verboten ist). Wenn es ihn nicht gibt, zuerst bauen (unten, «Die Stildatei»).
- Das Haupttitelbild, das echte Logo und, wenn es ein Shop ist, der schon verkauft, die aktuellen Mockups als Bezug.
- **Messen, bevor gefragt wird**, wenn das Bild an einen Ort kommt, der schon gebaut ist: in welcher Größe es gezeigt wird, welche Palette es umgibt, wo es beim Scrollen auf dem Handy landet. Ohne das fragen Sie aufgrund einer Vermutung.

## Die Stildatei (einmal pro Produkt)

`marca/estilo.txt`: Mockup-Format (quadratisch 1:1 mit dem Buch aufrecht, ganz und mit Luft), Palette (3 Farben mit ihren Codes), Schriften (eine für Überschriften, eine für Text), Umgang mit dem Logo (das echte Bild angehängt und in Worten beschrieben, denn die KI erfindet Buchstaben, wenn sie nur das Bild sieht), wiederkehrendes Bildelement und was verboten ist: weiße Kärtchen mit Symbolen («sieht nach KI aus»), «Bestseller», Zahlen, Preise, Logos anderer Marken, erkennbare Gesichter, Wasserzeichen, Geldscheine und Währungszeichen, wenn das Thema Geld ist.

Sie wird am Haltepunkt P3 von `ebook-de-cero` gebaut: ein Bild mit 3 Möglichkeiten A, B, C und einer Zeile pro Möglichkeit. Eine wird gewählt. **Jedes spätere Bild geht von dieser Datei aus**, auch wenn es in einem anderen Chat oder an einem anderen Tag ist.

## Schritt 1 · Der Auftrag für jedes Stück

Jeder Auftrag an das Bildwerkzeug enthält, in dieser Reihenfolge:

1. **Format:** «EIN einziges quadratisches Bild 1:1», mit dem rechteckigen Buch aufrecht (A4), ganz und mit Luft. Nie eine Collage. «Stell keine Fragen.»
2. **Familie:** Bezugsbild = das Haupttitelbild. «Mach ein WEITERES Buch derselben Reihe»: gleiches Mockup, gleiche Schriften, gleiche Rangordnung, gleiches Logo und gleicher Buchrücken; ändere das große Wort, den Untertitel, die Palette und das Bildelement, **klar anders** als das Hauptbuch.
3. **Genaue Texte, Buchstabe für Buchstabe,** in der Sprache und Anrede des Marktes. Thema oder Ziel ist das größte Element und in einer Handyvorschau lesbar.
4. **Das echte Logo** als Bild und in Worten beschrieben.
5. **Was verboten ist**, aus der Stildatei.

**Jede Möglichkeit nach einem echten Vorbild** (ein Titelbild, das in Ihrer Branche verkauft): Übernehmen Sie Aufbau und Mechanik, nie seine Marke, sein Logo oder seine Bilder.

## Schritt 2 · Zuerst ein Muster (🛑)

- Machen Sie **ein** Titelbild, prüfen Sie es und schicken Sie es allein. Mit dem OK der Rest ohne Pause.
- Wenn es nicht gefällt, die Gestaltung **innerhalb des freigegebenen Stils** neu machen, nicht den Stil wechseln.
- Bei Zweifeln zur Gestaltung 3 Möglichkeiten auf einem einzigen Blatt. Nie weniger als 3, wenn um einen Vergleich gebeten wird.

## Schritt 3 · Paket-Mockups und Infografik

- **Paket:** die echten Titelbilder als Bezugsbilder. Wenn das Werkzeug Titelbilder verzerrt oder erfindet, ist der sichere Weg, nur die leere Szene (Studio, Tisch) zu verlangen und die echten Titelbilder mit einem Bildskript (PIL/Pillow) einzufügen. Schlichter Hintergrund; kein Neon.
- **«Alles, was Sie bekommen»:** quadratisch, heller Hintergrund; oben «DAS IST ALLES, WAS SIE BEKOMMEN» (ALLES riesig); das Hauptprodukt auf einem Sockel; nummerierte Bonuskarten mit kleiner Vorschau; unten ein Streifen mit Symbolen. **Die Zahl vorn ist die Summe des Pakets**, Boni mitgezählt. Keine erfundenen Zahlen wie «2.500+ Kunden». Kundenstimmen nur, wenn echt oder gekennzeichnet.

## Schritt 4 · Titelbild in einer anderen Sprache

- Zuerst prüfen, ob es schon gemacht ist.
- **Geben Sie dem Werkzeug das ganze Titelbild, mit den genauen Texten in dieser Sprache, und lassen Sie es in der anderen Sprache machen.** Keine Textflicken über dem Bild.
- Neu gemacht wird bei echten Fehlern (falsch geschriebenes Wort, doppelte Buchstaben, falsches Logo), **nicht wegen eines fehlenden Akzents oder Umlautpunkts allein**. Die Korrektur: das erzeugte Titelbild als Bezug und der Auftrag, nur dieses Wort zu korrigieren.
- Örtliche Details werden angepasst (ein Werkzeug, das es dort nicht gibt, wird durch das ersetzt, das es gibt).

## Schritt 5 · Prüfung, Buchstabe für Buchstabe

- Jedes Stück in voller Größe: Titel, Untertitel, Buchrücken, Logo, Spiegelungen (dort erscheint Geistertext).
- **Vorschauprüfung bei 384 px Breite:** Das Thema wird zuerst gelesen; aller Text wird dort beurteilt, nicht am Monitor.
- **Auflösung:** mindestens das Doppelte der Breite, in der es gezeigt wird (Handys haben hochauflösende Bildschirme). Eine Produktkarte, die mit 300 px gezeigt wird, braucht 600 px oder mehr.
- Palette innerhalb der Farbfamilien des Stils; in seriösen Branchen Akzente mit wenig Sättigung.
- Typische Fehler: zusätzliche Finger, verzerrter Text, erfundene Buchstaben im Logo, erfundene Titelbilder im Mockup, erkennbare Gesichter.
- **Titelbilder werden nie von Hand geflickt:** Wenn eins nicht stimmt, wird das Ganze neu verlangt. Die einzige Ausnahme: die Fußzeile entfernen, die das Werkzeug manchmal hinzufügt, indem diese Ecke mit dem Hintergrund übermalt wird.
- Nichts Unvollständiges wird geschickt.

## Schritt 6 · Blatt und Freigabe (🛑)

Ein nummeriertes Blatt mit allen Stücken (ein Bildskript baut es in einer Minute), mit dem Bezug daneben, wenn es dieselbe Familie ist. Der Inhaber antwortet mit der Nummer: «OK», «3 und 5 neu».

## Schritt 7 · Speichern und hochladen

- Freigegeben: nach `trabajos/<producto>/productos/` **mit beschreibendem Namen** («mockup paket.png», «bonus 2 - vorlagen.png»), nie der Name, den das Werkzeug vergibt (er verrät, womit es gemacht wurde). Abgelehntes kommt nach `descartados/`.
- In einen Shop hochladen, der schon verkauft: mit ausdrücklichem Auftrag, eins nach dem anderen, nur das Bild (Titel, Preis und Datei werden nicht angefasst), und von außen prüfen, dass das neue erscheint.

## Checkliste

- [ ] Geht vom freigegebenen Stil aus; dieselbe Familie und zugleich anders.
- [ ] 1:1 mit dem Buch aufrecht, ganz und mit Luft.
- [ ] Genaue Texte, in Sprache und Anrede des Marktes.
- [ ] Thema oder Ziel das größte Element, lesbar bei 384 px.
- [ ] Auflösung 2× der Anzeigebreite.
- [ ] Jedes Bild geöffnet und angesehen, bevor es heißt, es ist fertig.
- [ ] Echtes Logo, keine erfundenen Buchstaben.
- [ ] Kein Preis, kein «Bestseller», keine erfundenen Zahlen, keine Symbolkärtchen, keine Logos anderer Marken oder erkennbare Gesichter.
- [ ] Kein Titelbild von Hand geflickt.
- [ ] Infografik mit der Summe des Pakets.
- [ ] Beschreibender Name beim Speichern.
