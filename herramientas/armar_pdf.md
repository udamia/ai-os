# PDF készítése Markdownból, tervező nélkül

Útmutatókhoz, e-könyvekhez, hosszabb árajánlatokhoz vagy beszámolókhoz. Az asszisztens `.md` fájlba írja a szöveget, egy rögzített CSS-sel HTML-lé alakítja, a böngésző pedig PDF-be nyomtatja. Mindez azzal megy, ami már megvan a gépeden: Python és Chrome vagy Edge.

## Amit az asszisztens a mappádba ír (egyszer)

Kérd meg így: „készítsd el a PDF-szkriptet a herramientas/armar_pdf.md alapján”. Kb. 60 sor lesz a `herramientas/armar_pdf.py` fájlban, ami:

1. Beolvassa a `.md` fájlokat abban a sorrendben, ahogy megadod (`00-portada.md`, `01-capitulo.md`…).
2. HTML-lé alakítja őket (a Python `markdown` moduljával: `pip install markdown`; vagy egy saját, egyszerű átalakítóval, ha semmit nem akarsz telepíteni).
3. Rájuk teszi a lenti CSS-t, és ha van borító (`tapa.png`), az első oldalt széltől szélig kitölti vele.
4. Ablak nélkül elindítja a böngészőt a nyomtatáshoz:
   - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="salida.pdf" "archivo.html"` (vagy ugyanígy a `msedge.exe`).
   - Mac: `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=salida.pdf archivo.html`.
5. Ellenőrzi, hogy elkészült-e a PDF, és hány oldalas (a `pypdf` segítségével, `pip install pypdf`, nem kötelező).

## Az alap CSS (olvasható, letisztult, nyomtatható)

```css
@page { size: A4; margin: 22mm 20mm; }
body { font-family: Georgia, "Times New Roman", serif; font-size: 11.5pt; line-height: 1.5; color: #222; }
h1 { font-family: Arial, Helvetica, sans-serif; font-size: 24pt; margin: 0 0 12pt; page-break-before: always; color: var(--marca, #1f5fbf); }
h1:first-of-type { page-break-before: avoid; }
h2 { font-family: Arial, Helvetica, sans-serif; font-size: 15pt; margin: 18pt 0 6pt; }
h3 { font-family: Arial, Helvetica, sans-serif; font-size: 12pt; margin: 14pt 0 4pt; }
p { margin: 0 0 8pt; text-align: left; orphans: 3; widows: 3; }
ul, ol { margin: 0 0 8pt 18pt; }
blockquote { border-left: 3px solid #ccc; margin: 8pt 0; padding: 4pt 10pt; color: #444; background: #f7f7f7; }
.prompt { border: 1px solid #ddd; background: #fafafa; padding: 8pt 10pt; font-family: Consolas, Menlo, monospace; font-size: 10pt; white-space: pre-wrap; page-break-inside: avoid; }
.consejo { border-left: 4px solid var(--marca, #1f5fbf); padding: 6pt 10pt; margin: 8pt 0; background: #f2f6fc; page-break-inside: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 10.5pt; }
th, td { border: 1px solid #ddd; padding: 5pt 7pt; text-align: left; vertical-align: top; }
th { background: #f0f0f0; }
.tapa { page-break-after: always; margin: -22mm -20mm; } .tapa img { width: 210mm; height: 297mm; object-fit: cover; display: block; }
.indice a { text-decoration: none; color: inherit; }
```

Árajánlathoz vagy rövid beszámolóhoz ugyanez kell, csak borító nélkül, és a `h1` címek előtt nincs oldaltörés.

## Szabályok

- Az oldalszámot a böngésző teszi rá nyomtatáskor, soha ne legyen képbe „beégetve”.
- Fejezetenként egy `.md` fájl; a tartalomjegyzék a `#` címekből készül.
- Mindig ellenőrizd: megnyílik-e a PDF, megvan-e minden fejezet, és egyeznek-e a borítón ígért számok (oldalak, promptok).
- Ami 50 MB-nál nagyobb, azt ne e-mailben küldd: oszd meg egy linkkel.
