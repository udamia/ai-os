# Tasarımcı olmadan Markdown'dan PDF hazırlamak

Rehberler, e-kitaplar, uzun fiyat teklifleri ya da raporlar için. Asistan metni `.md` olarak yazar, sabit bir CSS ile HTML'ye çevirir ve tarayıcı onu PDF olarak yazdırır. Hepsi zaten elinizde olanlarla: Python ve Chrome ya da Edge.

## Asistanın klasörünüze yazdığı (bir kez)

Ondan şunu isteyin: “herramientas/armar_pdf.md dosyasına göre PDF betiğini hazırla”. `herramientas/armar_pdf.py` içinde yaklaşık 60 satırlık bir betiktir ve şunları yapar:

1. `.md` dosyalarını sizin verdiğiniz sırayla okur (`00-portada.md`, `01-capitulo.md`…).
2. Onları HTML'ye çevirir (Python'un `markdown` modülüyle: `pip install markdown`; hiçbir şey kurmak istemiyorsanız kendi küçük çeviricisiyle).
3. Aşağıdaki CSS'i ve kapak varsa (`tapa.png`) kenardan kenara bir ilk sayfa ekler.
4. Yazdırmak için tarayıcıyı penceresiz çağırır:
   - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="salida.pdf" "archivo.html"` (ya da aynı şekilde `msedge.exe`).
   - Mac: `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=salida.pdf archivo.html`.
5. PDF'in var olduğunu ve kaç sayfa olduğunu kontrol eder (`pypdf` ile, `pip install pypdf`, isteğe bağlı).

## Temel CSS (okunaklı, temiz, yazdırılabilir)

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

Bir fiyat teklifi ya da kısa bir rapor için: aynısı, kapaksız ve `h1` başlıklarında sayfa sonu olmadan.

## Kurallar

- Sayfa numarasını yazdırırken tarayıcı ekler; asla bir görselin içine “gömülmez”.
- Her bölüm için bir `.md`; içindekiler tablosu `#` başlıkları okunarak oluşturulur.
- Her zaman kontrol edin: PDF açılıyor mu, bütün bölümler orada mı, kapakta söz verilen sayılar (sayfa, prompt) tutuyor mu.
- 50 MB'ı geçen hiçbir şey e-postayla gönderilmez: link ile paylaşılır.
