# Ein PDF aus Markdown bauen, ohne Grafiker

Für Leitfäden, E-Books, lange Angebote oder Berichte. Der Assistent schreibt den Text in `.md`, wandelt ihn mit einem festen CSS in HTML um, und der Browser druckt ihn als PDF. Alles mit dem, was Sie schon haben: Python und Chrome oder Edge.

## Was der Assistent (einmal) in Ihren Ordner schreibt

Bitten Sie ihn: «bau das PDF-Skript nach werkzeuge/pdf_erstellen.md». Das sind etwa 60 Zeilen in `werkzeuge/pdf_erstellen.py`, die:

1. Die `.md`-Dateien in der Reihenfolge lesen, die Sie angeben (`00-portada.md`, `01-capitulo.md` …).
2. Sie in HTML umwandeln (mit dem Python-Modul `markdown`: `pip install markdown`; oder mit einem eigenen kleinen Umwandler, wenn Sie nichts installieren möchten).
3. Das CSS unten ergänzen und, wenn es ein Titelbild gibt (`cover.png`), eine randlose erste Seite.
4. Den Browser ohne Fenster zum Drucken aufrufen:
   - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="ausgabedatei.pdf" "datei.html"` (oder genauso `msedge.exe`).
   - Mac: `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=ausgabedatei.pdf datei.html`.
5. Prüfen, ob das PDF existiert und wie viele Seiten es hat (mit `pypdf`, `pip install pypdf`, freiwillig).

## Das Grund-CSS (lesbar, sauber, druckbar)

```css
@page { size: A4; margin: 22mm 20mm; }
body { font-family: Georgia, "Times New Roman", serif; font-size: 11.5pt; line-height: 1.5; color: #222; }
h1 { font-family: Arial, Helvetica, sans-serif; font-size: 24pt; margin: 0 0 12pt; page-break-before: always; color: var(--marke, #1f5fbf); }
h1:first-of-type { page-break-before: avoid; }
h2 { font-family: Arial, Helvetica, sans-serif; font-size: 15pt; margin: 18pt 0 6pt; }
h3 { font-family: Arial, Helvetica, sans-serif; font-size: 12pt; margin: 14pt 0 4pt; }
p { margin: 0 0 8pt; text-align: left; orphans: 3; widows: 3; hyphens: auto; }
ul, ol { margin: 0 0 8pt 18pt; }
blockquote { border-left: 3px solid #ccc; margin: 8pt 0; padding: 4pt 10pt; color: #444; background: #f7f7f7; }
.prompt { border: 1px solid #ddd; background: #fafafa; padding: 8pt 10pt; font-family: Consolas, Menlo, monospace; font-size: 10pt; white-space: pre-wrap; page-break-inside: avoid; }
.tipp { border-left: 4px solid var(--marke, #1f5fbf); padding: 6pt 10pt; margin: 8pt 0; background: #f2f6fc; page-break-inside: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 10.5pt; }
th, td { border: 1px solid #ddd; padding: 5pt 7pt; text-align: left; vertical-align: top; }
th { background: #f0f0f0; }
.cover { page-break-after: always; margin: -22mm -20mm; } .cover img { width: 210mm; height: 297mm; object-fit: cover; display: block; }
.verzeichnis a { text-decoration: none; color: inherit; }
```

Für ein Angebot oder einen kurzen Bericht dasselbe ohne Titelbild und ohne Seitenumbruch bei den `h1`-Überschriften. Für deutsche Texte im HTML `<html lang="de">` setzen, damit die automatische Silbentrennung (`hyphens: auto`) richtig trennt.

## Regeln

- Die Seitenzahl setzt der Browser beim Drucken, nie «eingebrannt» in ein Bild.
- Eine `.md` pro Kapitel; das Inhaltsverzeichnis entsteht aus den `#`-Überschriften.
- Immer prüfen: dass das PDF sich öffnet, dass alle Kapitel da sind, dass die auf dem Titelbild versprochenen Zahlen (Seiten, Prompts) stimmen.
- Was über 50 MB hat, wird nicht per E-Mail geschickt: Es wird mit einem Link geteilt.
