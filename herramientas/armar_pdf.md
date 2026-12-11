# PDF от Markdown, без дизайнер

За ръководства, електронни книги, дълги оферти или доклади. Асистентът пише текста в `.md`, превръща го в HTML с постоянен CSS и браузърът го отпечатва в PDF. Всичко с това, което вече имате: Python и Chrome или Edge.

## Какво асистентът пише в папката ви (веднъж)

Помолете го: „направи скрипта за PDF по herramientas/armar_pdf.md“. Около 60 реда в `herramientas/armar_pdf.py`, които:

1. Четат файловете `.md` в реда, който им подадете (`00-portada.md`, `01-capitulo.md`…).
2. Превръщат ги в HTML (с модула `markdown` на Python: `pip install markdown`; или с малък собствен конвертор, ако не искате да инсталирате нищо).
3. Слагат им CSS-а отдолу и, ако има корица (`tapa.png`), първата страница без полета.
4. Викат браузъра без прозорец, за да отпечата:
   - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="salida.pdf" "archivo.html"` (или `msedge.exe` по същия начин).
   - Mac: `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=salida.pdf archivo.html`.
5. Проверяват дали PDF файлът съществува и колко страници има (с `pypdf`, `pip install pypdf`, по желание).

## Основният CSS (четлив, семпъл, за печат)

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

За оферта или кратък доклад – същото, без корица и без нова страница при `h1`.

## Правила

- Номера на страницата го слага браузърът при печат, никога „запечен“ в изображение.
- По един `.md` за глава; съдържанието се прави, като се четат `#`.
- Проверявайте винаги: че PDF файлът се отваря, че са всички глави, че обещаните на корицата числа (страници, указания) съвпадат.
- Каквото тежи над 50 MB, не се праща по имейл: споделя се с връзка.
