# Montar um PDF a partir de Markdown, sem designer

Para guias, e-books, orçamentos longos ou relatórios. O assistente escreve o texto em `.md`, converte para HTML com um CSS fixo e o navegador imprime em PDF. Tudo com o que você já tem: Python e Chrome ou Edge.

## O que o assistente escreve na sua pasta (uma vez)

Peça: «monte o script do PDF seguindo herramientas/armar_pdf.md». São umas 60 linhas em `herramientas/armar_pdf.py` que:

1. Leem os `.md` na ordem que você indicar (`00-portada.md`, `01-capitulo.md`…).
2. Convertem para HTML (com o módulo `markdown` do Python: `pip install markdown`; ou um conversor próprio pequeno, se você não quiser instalar nada).
3. Acrescentam o CSS de baixo e, se houver capa (`tapa.png`), uma primeira página sangrada.
4. Chamam o navegador sem janela para imprimir:
   - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="salida.pdf" "archivo.html"` (ou `msedge.exe` do mesmo jeito).
   - Mac: `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=salida.pdf archivo.html`.
5. Conferem se o PDF existe e quantas páginas tem (com `pypdf`, `pip install pypdf`, opcional).

## O CSS base (legível, limpo, imprimível)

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

Para um orçamento ou um relatório curto, o mesmo sem capa e sem quebra de página nos títulos `h1`.

## Regras

- O número de página é o navegador que coloca ao imprimir, nunca «gravado» numa imagem.
- Um `.md` por capítulo; o sumário é gerado lendo os títulos `#`.
- Sempre conferir: que o PDF abre, que estão todos os capítulos, que os números prometidos na capa (páginas, prompts) batem.
- O que passar de 50 MB não vai por e-mail: é compartilhado com um link.
