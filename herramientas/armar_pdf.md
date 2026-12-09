# Creare un PDF da Markdown, senza grafico

Per guide, ebook, preventivi lunghi o relazioni. L'assistente scrive il testo in `.md`, lo converte in HTML con un CSS fisso e il browser lo stampa in PDF. Tutto con quello che hai già: Python e Chrome o Edge.

## Cosa scrive l'assistente nella tua cartella (una volta)

Chiediglielo: «crea lo script del PDF seguendo herramientas/armar_pdf.md». Sono circa 60 righe in `herramientas/armar_pdf.py` che:

1. Leggono i file `.md` nell'ordine che gli dai (`00-portada.md`, `01-capitulo.md`…).
2. Li convertono in HTML (con il modulo `markdown` di Python: `pip install markdown`; oppure un piccolo convertitore suo se non vuoi installare niente).
3. Aggiungono il CSS qui sotto e, se c'è una copertina (`tapa.png`), una prima pagina a tutta pagina.
4. Chiamano il browser senza finestra per stampare:
   - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="salida.pdf" "archivo.html"` (oppure `msedge.exe` allo stesso modo).
   - Mac: `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=salida.pdf archivo.html`.
5. Controllano che il PDF esista e quante pagine ha (con `pypdf`, `pip install pypdf`, facoltativo).

## Il CSS di base (leggibile, pulito, stampabile)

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

Per un preventivo o una relazione breve, lo stesso senza copertina e senza salti di pagina sui titoli `h1`.

## Regole

- Il numero di pagina lo mette il browser quando stampa, mai «stampato» dentro un'immagine.
- Un `.md` per capitolo; l'indice si genera leggendo i titoli `#`.
- Controlla sempre: che il PDF si apra, che ci siano tutti i capitoli, che i numeri promessi in copertina (pagine, prompt) tornino.
- Quello che supera i 50 MB non si manda per e-mail: si condivide con un link.
