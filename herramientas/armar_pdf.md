# MarkdownからPDFを作る（デザイナーなしで）

ガイド、電子書籍、長い見積書、報告書に。アシスタントが文章を`.md`で書き、決まったCSSでHTMLに変え、ブラウザでPDFに印刷します。使うのは、もう手元にあるPythonと、ChromeかEdgeだけです。

## アシスタントがフォルダに書くもの（最初の1回だけ）

「herramientas/armar_pdf.mdのとおりにPDFのスクリプトを作って」と頼みます。`herramientas/armar_pdf.py`に60行ほどのスクリプトができ、次のことをします。

1. 指定した順番で`.md`ファイルを読みます（`00-portada.md`、`01-capitulo.md`…）。
2. HTMLに変えます（Pythonの`markdown`モジュールを使います: `pip install markdown`。何もインストールしたくなければ、小さな変換処理を自前で書きます）。
3. 下のCSSを加え、表紙（`tapa.png`）があれば、1ページ目に全面で入れます。
4. ブラウザを画面なしで呼び出して印刷します。
   - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="salida.pdf" "archivo.html"`（`msedge.exe`でも同じです）。
   - Mac: `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=salida.pdf archivo.html`。
5. PDFができているか、何ページあるかを確認します（`pypdf`で。`pip install pypdf`、なくてもかまいません）。

## 基本のCSS（読みやすく、すっきり、印刷向き）

```css
@page { size: A4; margin: 22mm 20mm; }
body { font-family: "Hiragino Mincho ProN", "Yu Mincho", "Noto Serif JP", Georgia, serif; font-size: 11pt; line-height: 1.8; color: #222; }
h1 { font-family: "Hiragino Sans", "Yu Gothic", "Noto Sans JP", Arial, sans-serif; font-size: 22pt; margin: 0 0 12pt; page-break-before: always; color: var(--marca, #1f5fbf); }
h1:first-of-type { page-break-before: avoid; }
h2 { font-family: "Hiragino Sans", "Yu Gothic", "Noto Sans JP", Arial, sans-serif; font-size: 15pt; margin: 18pt 0 6pt; }
h3 { font-family: "Hiragino Sans", "Yu Gothic", "Noto Sans JP", Arial, sans-serif; font-size: 12pt; margin: 14pt 0 4pt; }
p { margin: 0 0 8pt; text-align: left; orphans: 3; widows: 3; line-break: strict; }
ul, ol { margin: 0 0 8pt 18pt; }
blockquote { border-left: 3px solid #ccc; margin: 8pt 0; padding: 4pt 10pt; color: #444; background: #f7f7f7; }
.prompt { border: 1px solid #ddd; background: #fafafa; padding: 8pt 10pt; font-family: Consolas, Menlo, "MS Gothic", monospace; font-size: 10pt; white-space: pre-wrap; page-break-inside: avoid; }
.consejo { border-left: 4px solid var(--marca, #1f5fbf); padding: 6pt 10pt; margin: 8pt 0; background: #f2f6fc; page-break-inside: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 10pt; }
th, td { border: 1px solid #ddd; padding: 5pt 7pt; text-align: left; vertical-align: top; }
th { background: #f0f0f0; }
.tapa { page-break-after: always; margin: -22mm -20mm; } .tapa img { width: 210mm; height: 297mm; object-fit: cover; display: block; }
.indice a { text-decoration: none; color: inherit; }
```

見積書や短い報告書なら、表紙なしで、`h1`の見出しでの改ページもなしにします。

## ルール

- ページ番号は印刷のときにブラウザがつけます。画像に「焼き込む」ことはしません。
- 章ごとに`.md`をひとつ。目次は`#`の見出しを読んで作ります。
- 毎回確認すること: PDFが開くか、全部の章がそろっているか、表紙でうたった数字（ページ数、プロンプトの数）と合っているか。
- 50MBを超えるものはメールで送りません。リンクで共有します。
