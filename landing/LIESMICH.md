# Ihre Verkaufsseite, mit KI an einem Nachmittag gebaut

Eine einzige Seite, die erklärt, was Sie tun, für wen, warum man Ihnen vertrauen kann und wie man Sie erreicht. Ohne Programmieren: Ihr Assistent füllt sie aus Ihrem Geschäftsdatenblatt aus, Sie sehen sie sich auf dem Handy an und veröffentlichen sie kostenlos, indem Sie einen Ordner hineinziehen.

## Was hier liegt

| Datei | Was es ist |
|---|---|
| `vorlage.html` | Die leere Seite mit dem Verkaufsaufbau, der funktioniert: Versprechen, Problem, Lösung, Beweis, Angebot, Garantie, Knopf. Der Assistent ersetzt die `{{felder}}` |
| `veroeffentlichen.md` | Wie Sie sie kostenlos hochladen, Schritt für Schritt, mit drei Möglichkeiten |
| `../werkzeuge/landing_pruefen.py` | Die Prüfung vor dem Veröffentlichen: dass kein Feld leer geblieben ist, dass die Knöpfe irgendwohin führen, dass der WhatsApp-Link richtig geschrieben ist |

## Die 4 Schritte

### 1 · Bestellen Sie sie (10 Minuten)

Bei Ihrem Assistenten: **«Bau meine Verkaufsseite»** (Skill `verkaufsseite`). Er stellt Ihnen 5 Fragen (an wen Sie sich wenden, welches Problem Sie lösen, welche Hauptleistung Sie verkaufen möchten, welche Beweise Sie haben, welche Garantie Sie geben) und schreibt die Seite in `arbeiten/landing/index.html` mit Ihren Daten aus dem Geschäftsdatenblatt.

### 2 · Auf dem Handy ansehen (10 Minuten)

Der Assistent legt Ihnen Bildschirmfotos jedes Abschnitts hin. Wenn Sie sie «echt» sehen möchten: Öffnen Sie `arbeiten/landing/index.html` mit Doppelklick auf Ihrem Computer, oder veröffentlichen Sie sie als Entwurf (Schritt 4 mit Netlify Drop dauert 1 Minute) und öffnen Sie sie vom Handy aus. Fast alle Ihre Kunden sehen sie auf dem Handy: Beurteilen Sie sie dort.

Sagen Sie ihm, was er ändern soll, mit der Blocknummer: «B2 kürzer», «B5 die zweite Kundenstimme raus». Wiederholen, bis sie Ihnen gefällt.

### 3 · Von jemandem prüfen lassen, der sie nicht geschrieben hat (5 Minuten)

«Lass den Prüfer über die Landingpage laufen» → Der Subagent `landingpage-pruefer` führt `werkzeuge/landing_pruefen.py` aus und schaut mit Urteilsvermögen darauf: ein klares Versprechen, nichts Erfundenes, ein einziger Handlungsknopf, Preise nur aus dem Geschäftsdatenblatt. Er gibt BESTANDEN oder DURCHGEFALLEN mit der Liste zurück. Veröffentlicht wird nur mit BESTANDEN.

### 4 · Kostenlos veröffentlichen (10 Minuten)

`veroeffentlichen.md`. Am einfachsten: **Netlify Drop**, Sie ziehen den Ordner hinein und haben in einer Minute eine öffentliche Adresse mit Schloss (https). Später, wenn Sie möchten, eine eigene Domain.

## Was die Seite hat und was nicht

**Sie hat:** eine Überschrift, die etwas Konkretes verspricht, das Problem, das Sie lösen, in den Worten Ihrer Kunden, wie Sie es in 3 Schritten lösen, Beweise (echte Kundenstimmen mit Erlaubnis, erledigte Arbeiten, Jahre, Zahl der Kunden, wenn sie echt ist), das Angebot (was enthalten ist, Preis ab oder «kostenloses Angebot»), die Garantie oder Zusage, häufige Fragen aus Ihrem Geschäftsdatenblatt und **einen Knopf zu Ihrem WhatsApp**, wiederholt oben, in der Mitte und am Ende.

**Sie hat nicht:** falsche Zähler, «nur noch 3 Plätze», erfundene Kundenstimmen, Logos von Medien, in denen Sie nie vorkamen, Preise, die nicht im Geschäftsdatenblatt stehen, Ergebnisversprechen, die Sie nicht halten können. Wenn Sie noch keine Kundenstimmen haben, heißt der Abschnitt «Was Menschen sagen, die schon mit mir gearbeitet haben», mit Platz für die ersten drei, und bleibt so lange verborgen.

## Die Videos zu jedem Schritt (werden später aufgenommen)

- 📹 **«Bestellen Sie Ihre Seite»** (45 s): das Gespräch mit dem Assistenten, die 5 Fragen, die Datei, die erscheint. *[Platzhalter]*
- 📹 **«Ansehen und blockweise korrigieren»** (45 s): das HTML öffnen, die Ansicht auf dem Handy, «B3 kürzer». *[Platzhalter]*
- 📹 **«In einer Minute veröffentlichen»** (60 s): Netlify Drop, den Ordner hineinziehen, der Link, auf dem Handy testen. *[Platzhalter]*
- 📹 **«Ihre eigene Domain»** (60 s): die Domain kaufen, die zwei DNS-Einträge, warten. *[Platzhalter]*

## Wenn sie läuft

- Jede Änderung: «ändere den Preis von X auf der Landingpage» → Der Assistent bearbeitet das HTML, lässt den Prüfer laufen und sagt Ihnen, dass Sie den Ordner erneut hineinziehen sollen (oder macht es selbst, wenn Sie GitHub Pages mit dem Repository nutzen).
- Um zu wissen, ob sie wirkt: wie viele Menschen Ihnen auf WhatsApp «ich habe Ihre Seite gesehen» geschrieben haben. Tragen Sie es in `kunden-privat/nachfassen.csv` mit der Notiz «landing» ein. Nach einem Monat fragen Sie «wie viele kamen über die Seite?».
- Werbung: Eine Seite wie diese brauchen Sie, bevor Sie für Werbung bezahlen. Bevor Sie Anzeigen schalten, bitten Sie den Assistenten «prüfe die Landingpage für Anzeigen» (Skill `landingpage-bewerten`): Er prüft, was Werbeplattformen ablehnen.
