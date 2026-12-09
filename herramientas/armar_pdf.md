# Φτιάξτε ένα PDF από Markdown, χωρίς γραφίστα

Για οδηγούς, ebooks, μεγάλες προσφορές ή αναφορές. Ο βοηθός γράφει το κείμενο σε `.md`, το μετατρέπει σε HTML με σταθερό CSS και ο περιηγητής το τυπώνει σε PDF. Όλα με ό,τι ήδη έχετε: Python και Chrome ή Edge.

## Τι γράφει ο βοηθός στον φάκελό σας (μία φορά)

Ζητήστε του: «φτιάξε το script του PDF ακολουθώντας το herramientas/armar_pdf.md». Είναι περίπου 60 γραμμές στο `herramientas/armar_pdf.py` που:

1. Διαβάζουν τα αρχεία `.md` με τη σειρά που του δίνετε (`00-portada.md`, `01-capitulo.md`…).
2. Τα μετατρέπουν σε HTML (με το module `markdown` της Python: `pip install markdown`· ή με έναν μικρό δικό του μετατροπέα αν δεν θέλετε να εγκαταστήσετε τίποτα).
3. Προσθέτουν το CSS παρακάτω και, αν υπάρχει εξώφυλλο (`tapa.png`), μια πρώτη σελίδα ολόκληρη με την εικόνα.
4. Καλούν τον περιηγητή χωρίς παράθυρο για να τυπώσει:
   - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="salida.pdf" "archivo.html"` (ή το `msedge.exe` με τον ίδιο τρόπο).
   - Mac: `/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=salida.pdf archivo.html`.
5. Ελέγχουν ότι το PDF υπάρχει και πόσες σελίδες έχει (με το `pypdf`, `pip install pypdf`, προαιρετικό).

## Το βασικό CSS (ευανάγνωστο, καθαρό, εκτυπώσιμο)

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

Για μια προσφορά ή μια σύντομη αναφορά, το ίδιο χωρίς εξώφυλλο και χωρίς αλλαγή σελίδας στους τίτλους `h1`.

## Κανόνες

- Οι γραμματοσειρές Georgia, Arial και Consolas έχουν ελληνικά γράμματα. Αν αλλάξετε γραμματοσειρά, ελέγξτε ότι δείχνει σωστά τα ελληνικά και τους τόνους.
- Τον αριθμό σελίδας τον βάζει ο περιηγητής κατά την εκτύπωση, ποτέ «καμένο» μέσα σε εικόνα.
- Ένα `.md` για κάθε κεφάλαιο· τα περιεχόμενα φτιάχνονται διαβάζοντας τους τίτλους `#`.
- Ελέγχετε πάντα: ότι το PDF ανοίγει, ότι είναι όλα τα κεφάλαια, ότι ταιριάζουν οι αριθμοί που υπόσχεται το εξώφυλλο (σελίδες, prompts).
- Ό,τι ξεπερνά τα 50 MB δεν στέλνεται με email: μοιράζεται με σύνδεσμο.
