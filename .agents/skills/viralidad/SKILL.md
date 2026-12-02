---
name: viralidad
description: Findet virale Videos zu einem Thema, zerlegt sie (Aufhänger von 0 bis 2 Sekunden, Aufbau, Tempo, Text im Bild, Ton, Schluss und warum es eingeschlagen hat) und baut den Nachbau Einstellung für Einstellung mit Ihrem eigenen Material, um ohne Bezahlung zu veröffentlichen. Nutzen Sie ihn, wenn jemand sagt «mach es viral», «such virale Videos zu X», «welches Format läuft gerade», «warum hat das eingeschlagen», «zerleg dieses Video», «bau dieses virale Video nach», und vor jedem Video für soziale Netzwerke. Danach misst er das Veröffentlichte, und das Gelernte fließt zurück in die Liste der Muster.
---

# Viralität: Radar, Zerlegung und Nachbau

**Ein Video wird nicht wegen seines Themas viral: Es wird viral, weil es Menschen zu etwas bringt** (bis zum Ende schauen, noch einmal schauen, speichern, an jemanden schicken, kommentieren). Dieser Skill findet die, die das in Ihrem Thema geschafft haben, zerlegt sie, um zu verstehen warum, und baut Ihres mit derselben Vorlage und Ihrem Material. Das Video eines anderen wird nie kopiert: der Aufbau schon.

## 1 · Die Bitte

| Man bittet um | Sie machen |
|---|---|
| «such virale Videos zu X», «welches Format läuft gerade» | Radar (§2), Blätter (§3) und Muster (§4) |
| einen Link und «warum hat das eingeschlagen», «zerleg es» | Zerlegung dieses Videos (§3) |
| «mach es viral», «bau dieses nach» | Nachbau Einstellung für Einstellung (§5) |
| «wie lief, was wir veröffentlicht haben» | Messung (§6) |
| jedes neue Video für soziale Netzwerke | Zuerst die Vorlage: ein virales Video mit seinem Blatt. Ohne Vorlage keine Produktion |

Vor dem Start, in `trabajos/virales/<fecha>-<tema>/00-pedido.md`: das Konto, auf dem veröffentlicht wird, Thema und Sprachen (Ihre plus Englisch; Formate ohne Stimme reisen), wofür (organisch, Anzeigen), Zeitraum (letzte 12 Monate; Älteres ist ein «Klassiker»: eine Vorlage, kein Trend).

## 2 · Radar: die viralen Videos finden

**Die goldene Regel: nach dem Vielfachen des Medians des Kontos sortieren, nicht nach Aufrufen.** Ein Video mit 400.000 Aufrufen auf einem Konto, das sonst 20.000 hat (das 20-Fache), sagt mehr als eins mit 2 Millionen auf einem Konto, das immer 2 Millionen hat. So finden Sie die viralen Videos von Menschen, die vor der Kamera etwas beibringen und in der allgemeinen Rangliste untergehen.

**Was als viral zählt:** das 10-Fache des Medians des Kontos oder mehr, in den letzten 12 Monaten (vom 5- bis 10-Fachen «im Kommen»). In riesigen Nischen steigt die Untergrenze auf 1 Million; in kleinen Nischen gilt die Regel des 10-Fachen.

**Wie man ohne Programmieren sucht:**
- **YouTube Shorts:** in der Suchleiste das Thema + «für Anfänger», «Fehler», «warum», «vorher nachher», «pov»; nach «meistgesehen» dieses Jahr filtern. Dann in jeden Kanal gehen, der zweimal auftaucht, und seinen Reiter Shorts ansehen: Dort sieht man den Median mit bloßem Auge und die, die ihn weit übertreffen.
- **Instagram Reels:** die Konten zum Thema, die schon bei YouTube oder TikTok aufgetaucht sind (fast alle posten auf allen dreien). Im Profil die Reels mit dem Symbol für die meisten Aufrufe.
- **TikTok:** das Thema suchen und nach «am meisten geliked» im letzten Monat filtern; die Profile ansehen.
- **Hashtags zur Technik** funktionieren besser als zum Land («#obstbaumschnitt» mehr als «#gartendeutschland»). Probieren Sie andere Sprachen: Formate ohne Stimme reisen.
- **Wenn Sie Werkzeuge haben:** `yt-dlp` lädt Metadaten und öffentliche Videos herunter (bitten Sie Ihren Assistenten, es zu installieren und zu nutzen); nie mit Ihrem persönlichen Konto oder einer Anmeldung.

Während des Radars wird nie von Ihrem eigenen Konto aus kommentiert, veröffentlicht oder heruntergeladen. Was heruntergeladen wird, kommt nach `ref/` und **ist nur zur Analyse: Es wird nie neu hochgeladen**.

## 3 · Zerlegung: das Blatt für jedes virale Video

1. Dreimal ansehen: einmal durchgehend, einmal ohne Ton, einmal Bild für Bild in den ersten 3 Sekunden.
2. Transkribieren (`transcribir-video`), wenn es eine Stimme hat; wenn nicht, wird der Text aus den Bildern gelesen.
3. Das Blatt, in `informe.md`, nach Format gruppiert:

```
### <n> · <Konto> · «<Titel>»
- Link · Plattform · Datum · Sprache · Follower
- Aufrufe · Vielfaches des Medians · Likes · Kommentare (Speicherungen und Weiterleitungen, wenn sichtbar)
- Dauer · Zahl der Einstellungen (eine alle X s)
- Format: <aus der Liste unten>
- Aufhänger 0-2 s: was man sieht · Text im Bild «…» · gesprochen «…»
- Aufbau: 1 … (0-2 s) · 2 … · 3 … (mit Sekunden)
- Text im Bild: feste Überschrift, Untertitel (Wörter auf einmal, Farbe, Position)
- Ton: Stimme (wer, Ton), Musik, echter Ton
- Schluss: die Auflösung und der Aufruf (Frage, «kommentiere X», folgen)
- Warum es eingeschlagen hat: eine Zeile
- Achsen: welche Denkverzerrung es berührt · welches Gefühl · was es sagt und wie · was es vermittelt · welches Verhalten es auslöst (dranbleiben, noch einmal sehen, speichern, teilen, kommentieren)
- Zum Nachbauen: Aufbau, Tempo, Art des Aufhängers, Ton
- Nicht nachbauen: ihr Material, ihre Musik, ihr Text, alles Unwahre
```

**Formate zum Einordnen:** Person, die vor der Kamera etwas beibringt · Lehrer mit Geschichte und Moral · Selfie mit Meinung · Antwort auf einen Kommentar · Erzähler von Kuriositäten · Detektiv oder Rettung · Vorher und Nachher · Ablauf mit Enthüllung · Schritt für Schritt mit Beschriftungen · Hände ohne Stimme (ASMR) · kurze Schleife · POV · Zeitraffer · Runden («Anfänger gegen Profi») · Liste oder Top N · Karussell mit Tricks · eine Folie mit einer Angabe · Mini-Drama · geteilter Bildschirm · Bildschirm-Anleitung · kuriose Nachricht.

**Verworfen (und sagen warum):** mit KI gemachte Inhalte, die Unmögliches als echt zeigen, Inhalte, die etwas beibringen, wovon Ihr Fach abrät, Inhalte außerhalb des Themas, Memes.

## 4 · Muster (lebende Liste)

Die, die sich in viralen Videos zu fast jedem Thema wiederholen. Jedes wird mit «anderswo gesehen» markiert, bis eins von Ihnen es bestätigt.

- **Das Ergebnis im Bild 0:** Das Fertige wird gezeigt, bevor etwas erklärt wird; das Video ist «wie es dahin kam».
- **Der wahre Grund hinter etwas, das alle sehen:** «warum machen japanische Gärtner das?».
- **90 % machen es falsch:** mit dem Fehler im Bild, ohne jemanden zu verspotten.
- **Runden:** Anfänger gegen Experte, 3 Stufen, Vorher und Nachher in 3 Schritten.
- **Der rote Pfeil in der ersten Sekunde:** zeigt auf das Detail, das man ansehen muss.
- **Gut gemachtes Handwerk, auch wenn niemand zusieht:** Hände, Werkzeug, Stille, Zufriedenheit.
- **Detektiv mit Lösung:** Etwas stimmt nicht, die Ursache wird gefunden, es wird vor der Kamera behoben.
- **Eine Frage, die das Video früh beantwortet** (nicht am Ende: Die Leute gehen).
- **Ein Satz zum Teilen:** Es endet mit etwas, das man jemandem schicken würde («schick das der Freundin, die zu viel gießt»).
- **Gefühl mit echter Geschichte oder Handwerk funktioniert; ein loses Konzept nicht.**
- **Mit KI gemachte Inhalte:** Wenn es eine Figur ist, sagen Sie es (das KI-Etikett der Plattform); Realismus mit unperfekten Details; natürliche Stimme, nie roboterhaft.

Was fast nie funktioniert: mit Logo oder Vorstellung anfangen, «hör auf zu scrollen», 10 Sekunden reden, bevor etwas gezeigt wird, laute Musik über langem Text.

## 5 · Nachbau Einstellung für Einstellung

1. **Wählen Sie die Vorlage**, die ein Blatt hat, im selben Format und am besten zum selben Thema. Sagen Sie welche und warum.
2. **Tabelle Einstellung für Einstellung:** Sekunde · was man in der Vorlage sieht · was man in Ihrem sieht (mit Ihrem Material) · Text im Bild · was gesagt wird · Ton. Gleiche Dauer pro Einstellung, gleiches Schnitttempo.
3. **Ihr Material:** eigene Fotos und Videos, von Ihrer Arbeit, von Ihrem Ort; echte Bildschirmfotos, wenn Sie etwas am Bildschirm zeigen; erzeugte Bilder nur, wenn sie klar illustrativ sind und Sie es sagen. Keine allgemeinen Stockbilder: Das merkt man.
4. **Skript mit `guiones-y-copys`** (eine einzige Anrede, kein Preis, nichts erfunden).
5. **Untertitel** immer (die meisten schauen ohne Ton), über dem unteren Drittel, 3 bis 5 Wörter auf einmal.
6. **Vor dem Veröffentlichen:** Der `auditor-de-contenido` bewertet es mit dem Maßstab aus `contenido-organico`. Es geht nur raus, wenn es ihn erreicht.
7. Veröffentlichen tut der Inhaber (oder das Planungswerkzeug, das er nutzt), nie dieser Skill.

## 6 · Messen

- Nach 24 h und 72 h: Aufrufe, Vielfaches des Medians **Ihres** Kontos, % die es bis zum Ende gesehen haben, Speicherungen, Weiterleitungen, Kommentare. Die nach 72 h entscheidet.
- **Der Maßstab ist Ihr eigener Median** aus dem Vormonat, nicht die Zahlen der Vorlage.
- Was das 3-Fache des Medians erreicht hat, wird Ihre eigene Vorlage; was unter dem 0,5-Fachen blieb, wird mit dem wahrscheinlichen Grund notiert und nicht genauso wiederholt.
- Jede Messung fließt zurück in §4: Ein bestätigtes Muster wird mit ✅ und den Daten markiert.

## Regeln

- Nie das Video eines anderen neu hochladen oder zerschneiden. Kopiert wird das Format, nie das Material, urheberrechtlich geschützte Musik oder Text.
- Nichts, was etwas beibringt, wovon Ihr Beruf abrät, und keine Versprechen zu Gesundheit oder Geld.
- Keine Namen oder Gesichter von Kunden ohne Erlaubnis.
- Alles mit KI Erzeugte wird offengelegt.
