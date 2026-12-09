# Faire un PDF à partir de Markdown, sans graphiste

Pour des guides, des ebooks, des devis longs ou des rapports. L'assistant écrit le texte en `.md`, le convertit en HTML avec une feuille de style fixe et le navigateur l'imprime en PDF. Le tout avec ce que vous avez déjà : Python et Chrome ou Edge.

## Ce que l'assistant écrit dans votre dossier (une seule fois)

Demandez-lui : « fais le script du PDF en suivant herramientas/armar_pdf.md ». C'est une soixantaine de lignes dans `herramientas/armar_pdf.py` qui :

1. Lisent les fichiers `.md` dans l'ordre que vous indiquez (`00-portada.md`, `01-capitulo.md`…).
2. Les convertissent en HTML (avec le module `markdown` de Python : `pip install markdown` ; ou un petit convertisseur maison si vous ne voulez rien installer).
3. Ajoutent la feuille de style ci-dessous et, s'il y a une couverture (`tapa.png`), une première page pleine page.
4. Appellent le navigateur sans fenêtre pour imprimer :
   - Windows : `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="salida.pdf" "archivo.html"` (ou `msedge.exe` de la même façon).
   - Mac : `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=salida.pdf archivo.html`.
5. Vérifient que le PDF existe et combien de pages il a (avec `pypdf`, `pip install pypdf`, facultatif).

## La feuille de style de base (lisible, propre, imprimable)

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

Pour un devis ou un rapport court, la même chose sans couverture et sans saut de page sur les titres `h1`.

## Règles

- Le numéro de page est ajouté par le navigateur à l'impression, jamais « incrusté » dans une image.
- Un `.md` par chapitre ; la table des matières se génère en lisant les titres `#`.
- Vérifiez toujours : que le PDF s'ouvre, que tous les chapitres y sont, que les chiffres promis sur la couverture (pages, prompts) correspondent.
- Au-delà de 50 Mo, on n'envoie pas par e-mail : on partage avec un lien.
