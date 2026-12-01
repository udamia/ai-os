# Armar un PDF desde Markdown, sin diseñador

Para guías, ebooks, presupuestos largos o informes. El asistente escribe el texto en `.md`, lo convierte a HTML con un CSS fijo y el navegador lo imprime a PDF. Todo con lo que ya tenés: Python y Chrome o Edge.

## Lo que el asistente escribe en tu carpeta (una vez)

Pedile: «armá el script de PDF siguiendo herramientas/armar_pdf.md». Son unas 60 líneas en `herramientas/armar_pdf.py` que:

1. Leen los `.md` en el orden que le pasás (`00-portada.md`, `01-capitulo.md`…).
2. Los convierten a HTML (con el módulo `markdown` de Python: `pip install markdown`; o un conversor mínimo propio si no querés instalar nada).
3. Les ponen el CSS de abajo y, si hay tapa (`tapa.png`), la primera página a sangre.
4. Llaman al navegador sin ventana para imprimir:
   - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="salida.pdf" "archivo.html"` (o `msedge.exe` en la misma forma).
   - Mac: `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=salida.pdf archivo.html`.
5. Verifican que el PDF exista y cuántas páginas tiene (con `pypdf`, `pip install pypdf`, opcional).

## El CSS base (legible, sobrio, imprimible)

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

Para un presupuesto o un informe corto, lo mismo sin tapa y sin saltos de página en los `h1`.

## Reglas

- El número de página lo pone el navegador al imprimir, nunca «quemado» en una imagen.
- Un `.md` por capítulo; el índice se genera leyendo los `#`.
- Verificá siempre: que el PDF abra, que estén todos los capítulos, que los números prometidos en la tapa (páginas, prompts) coincidan.
- Lo que pesa más de 50 MB no se manda por correo: se comparte con un link.
