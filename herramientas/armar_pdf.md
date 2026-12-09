# Sestavte PDF z Markdownu, bez grafika

Na návody, e-knihy, delší cenové nabídky nebo zprávy. Asistent napíše text v `.md`, převede ho do HTML s pevným CSS a prohlížeč ho vytiskne do PDF. Všechno s tím, co už máte: Python a Chrome nebo Edge.

## Co asistent napíše do vaší složky (jednou)

Požádejte ho: „sestav skript na PDF podle herramientas/armar_pdf.md“. Je to asi 60 řádků v `herramientas/armar_pdf.py`, které:

1. Přečtou soubory `.md` v pořadí, které mu dáte (`00-portada.md`, `01-capitulo.md`…).
2. Převedou je do HTML (pythonovským modulem `markdown`: `pip install markdown`; nebo vlastním malým převodníkem, pokud nechcete nic instalovat).
3. Přidají CSS níže a pokud je obálka (`tapa.png`), první stránku přes celou plochu.
4. Zavolají prohlížeč bez okna, aby vytiskl:
   - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="salida.pdf" "archivo.html"` (nebo stejně `msedge.exe`).
   - Mac: `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=salida.pdf archivo.html`.
5. Ověří, že PDF existuje a kolik má stránek (přes `pypdf`, `pip install pypdf`, nepovinné).

## Základní CSS (čitelné, čisté, tisknutelné)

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

Na cenovou nabídku nebo krátkou zprávu totéž bez obálky a bez zalomení stránky u nadpisů `h1`.

## Pravidla

- Číslo stránky přidá prohlížeč při tisku, nikdy se „nevpaluje“ do obrázku.
- Jeden `.md` na kapitolu; obsah se vytvoří přečtením nadpisů `#`.
- Vždycky zkontrolujte: že se PDF otevře, že jsou tam všechny kapitoly, že sedí čísla slíbená na obálce (stránky, prompty).
- Co má přes 50 MB, se neposílá e-mailem: sdílí se odkazem.
- České znaky (ř, ě, ů…) písma Georgia i Arial umí; když se v PDF objeví čtverečky, změňte písmo na takové, které češtinu podporuje.
