---
name: video-transkribieren
description: Macht aus einem Video oder einer Audiodatei (eine aufgenommene Besprechung, eine Sprachnachricht, ein Referenzvideo, eine Kundenstimme) Text, um ihn zusammenzufassen, das Skript herauszuziehen oder ihn zu übersetzen. Nutzen Sie ihn, wenn jemand eine Audio- oder Videodatei teilt und bittet «transkribiere das», «was steht drin?», «zieh das Skript raus», «fass die Besprechung zusammen», «übersetze dieses Video». Er nutzt Whisper auf Ihrem Computer, wenn es installiert ist; wenn nicht, führt er Sie durch die Installation oder durch die Transkription der App selbst.
---

# Ein Video oder eine Audiodatei transkribieren

Der Assistent hört Audio nicht von selbst: Ein Spracherkennungsprogramm macht daraus Text, und dann arbeitet er mit dem Text.

## Schritt 1 · Die Datei

- Eine Datei auf Ihrem Computer (`.mp4`, `.mov`, `.m4a`, `.mp3`, `.ogg`, `.wav`): Geben Sie ihm den Pfad.
- Eine WhatsApp-Sprachnachricht: aufs Handy oder den Computer exportieren (teilen → speichern).
- Ein Video aus dem Internet: Wenn es Ihres oder öffentlich ist, mit `yt-dlp` herunterladen (bitten Sie den Assistenten, es zu installieren: `pip install yt-dlp`); nie mit Ihrer Anmeldung in sozialen Netzwerken.
- Eine Besprechung per Videoanruf: Fast alle Apps (Meet, Zoom, Teams) transkribieren schon selbst; fügen Sie diese Mitschrift hier ein und überspringen Sie Schritt 2.

## Schritt 2 · Transkribieren

**Möglichkeit A · Whisper auf Ihrem Computer (kostenlos, privat, nur einmal installiert):**

```
pip install faster-whisper
```

und der Assistent schreibt `werkzeuge/transkribieren.py` in Ihren Ordner (20 Zeilen: öffnet die Datei, wählt das Modell `small` oder `medium`, die Sprache, und schreibt den Text mit Zeitmarken). Es liest Audio und Video direkt. Beim ersten Mal lädt es das Modell herunter (ein paar Minuten).

- **Immer die echte Sprache des Audios.** Mit einer anderen Sprache übersetzt das Programm oder kommt durcheinander.
- `small` reicht, um zu wissen, was gesagt wird; `medium` für ein Skript, das wiederverwendet wird, oder bei lauter Musik oder mehreren Stimmen (es ist 3-mal langsamer).
- Ungefähre Zeiten: etwa 20 Sekunden pro Minute Audio mit `small` auf einem normalen Computer.

**Möglichkeit B · Ohne etwas zu installieren:** Die Notizen-App Ihres Handys oder der Rekorder Ihres Computers transkribieren oft; das Diktat des Systems auch. Fügen Sie den Text ein.

**Möglichkeit C · Ein Onlinedienst:** Er lädt die Datei zu einem Dritten hoch; nicht für Besprechungen mit Kundendaten nutzen.

## Schritt 3 · Vor der Nutzung säubern

Spracherkennung macht Fehler bei Namen, Marken und Dialekt. Vor dem Zeigen korrigieren:

- Eigennamen und Marken (mit dem abgleichen, was Sie über das Thema wissen).
- Falsch gehörte oder zusammengezogene Wörter.
- Dialekt und regionale Formen: Bei starkem Dialekt (Bairisch, Schwäbisch, Schweizerdeutsch) kommt oft Unsinn heraus; dann lieber `medium` und die Stelle nachhören. Derselbe Text mischt nicht Sie und du, wenn die Person nur eins benutzt.
- Was nicht offensichtlich ist, wird nicht geraten: Es bleibt, wie es herauskam, mit `[?]`.
- Mit Zeitmarken: Abschnitte zusammenfügen, die mitten im Satz geschnitten sind.
- Sätze, die das Programm über Musik oder Stille erfindet («Untertitel im Auftrag des ZDF», «danke fürs Zuschauen»): raus.

## Schritt 4 · Mit dem Text arbeiten

- **Besprechung:** `besprechung-zusammenfassen` → Protokoll mit Entscheidungen und Aufgaben (`vorlagen/besprechungsprotokoll.md`).
- **Referenzvideo:** `viralitaet` (Zerlegung) oder `skripte-und-texte` (Vorlage).
- **Übersetzen:** zuerst in der Originalsprache transkribieren und säubern; dann den Text übersetzen. Nie das Programm um die Zielsprache bitten. Ins Deutsche je nach Markt: Deutschland, Österreich oder Schweiz, mit Sie oder du.
- **Sprachnachricht mit einer Bitte:** die Bitte beantworten, nicht die ganze Mitschrift zeigen.

## Schritt 5 · Liefern

- Kurz (ein Video von einer Minute): der saubere Text, direkt.
- Lang (mehr als eine Seite): nach `arbeiten/transkripte/JJJJ-MM-TT-<thema>.txt`, und im Chat die Schlussfolgerung und die ersten Zeilen.
- Wenn das Audio Kundendaten enthält (eine Besprechung mit Namen und Beträgen): Die Datei kommt nach `kunden-privat/` und geht nicht per Telegram oder E-Mail raus.
