"""Δείχνει όλα όσα μπορείτε να προσθέσετε στον Δεύτερο Εγκέφαλό σας, με ένα ✅ σε ό,τι χρησιμοποιείτε ήδη.

Χρήση (σε Mac, γράψτε python3 αντί για python):
    python herramientas/opciones.py            οι κάρτες, στην οθόνη
    python herramientas/opciones.py --html     ξαναφτιάχνει το opciones.html (αυτό που ανοίγει με διπλό κλικ)

Κοιτάζει μόνο αν το καθένα είναι ρυθμισμένο. Δεν δείχνει ποτέ κλειδιά ούτε στοιχεία πελατών.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Τα Windows τυπώνουν σε cp1252: επιβάλλουμε UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# emoji, όνομα, σε τι χρησιμεύει, παράδειγμα, πόσο κρατά, επίπεδο, τι γράφετε
FICHAS = [
    ("🏠", "Σελίδα πωλήσεων", "Μια δική σας σελίδα με ό,τι κάνετε, τις τιμές σας και ένα κουμπί που ανοίγει το WhatsApp σας.",
     "Κάποιος ζητά πληροφορίες: του στέλνετε έναν μόνο σύνδεσμο.", "Ένα απόγευμα", "Εύκολο", "/configurar-pagina"),
    ("💬", "WhatsApp", "Το WhatsApp σας απαντά για τιμές, ωράριο και ό,τι σας ρωτούν πάντα, με τα δικά σας λόγια.",
     "Σας ρωτούν το βράδυ πόσο κοστίζει, και η απάντηση έχει ήδη φύγει.", "Μισή ώρα ή λίγο παραπάνω", "Εύκολο", "/configurar-whatsapp"),
    ("📱", "Telegram", "Γράφετε στον βοηθό σας από το κινητό, όπου κι αν είστε.",
     "Από τον δρόμο: «ποιος μου χρωστάει χρήματα;».", "Μισή ώρα ή λίγο παραπάνω", "Μέτριο", "/configurar-telegram"),
    ("📸", "Instagram", "Ετοιμάζει τη δημοσίευση, σας τη δείχνει και, όταν πείτε ναι, την ανεβάζει.",
     "Η φωτογραφία της σημερινής δουλειάς, με το κείμενό της, ήδη δημοσιευμένη.", "Μισή ώρα ή λίγο παραπάνω", "Μέτριο", "/configurar-instagram"),
    ("⏰", "Υπενθυμίσεις", "Σας ειδοποιεί έγκαιρα για πληρωμές, τηλεφωνήματα και προθεσμίες.",
     "«Θύμισέ μου στις 10 να πληρώσω το ενοίκιο».", "Λίγα λεπτά", "Εύκολο", "/configurar-recordatorios"),
    ("📧", "Email και ημερολόγιο", "Κοιτάζει το email και το ημερολόγιό σας, και κάθε πρωί σας λέει τι να απαντήσετε και ποιον βλέπετε.",
     "«Σήμερα έχετε τη Μάρθα στις 10 και ένα email χωρίς απάντηση».", "Λίγα λεπτά", "Εύκολο", "/configurar-correo"),
    ("🤖", "Πράκτορες", "Κάνουν μια εργασία μόνοι τους, τη μέρα που θα διαλέξετε, και σας αφήνουν τη δουλειά έτοιμη για έγκριση.",
     "Κάθε Δευτέρα, η λίστα με τις προσφορές που δεν απάντησε κανείς.", "Μισή ώρα ή λίγο παραπάνω", "Μέτριο", "/configurar-agentes"),
    ("🧑‍💼", "Βοηθοί", "Ένας βοηθός για κάθε θέμα: email, πωλήσεις, γραφειοκρατία, μενού της εβδομάδας, ταξίδια.",
     "Του δίνετε ένα παράξενο μήνυμα της τράπεζας και σας βοηθά να δείτε αν είναι απάτη.", "Λίγα λεπτά", "Εύκολο", "/configurar-asistentes"),
    ("🤳", "Το κινητό σας", "Παρακολουθείτε από την εφαρμογή Claude τι κάνει ο βοηθός σας στον υπολογιστή.",
     "Του στέλνετε τη φωτογραφία ενός τιμολογίου και το καταχωρίζει.", "Λίγα λεπτά", "Εύκολο", "/configurar-celular"),
    ("💾", "Αντίγραφο ασφαλείας", "Φυλάει τον φάκελό σας σε έναν ιδιωτικό χώρο, μόνο δικό σας.",
     "Αλλάζετε υπολογιστή και ο βοηθός σας συνεχίζει να σας γνωρίζει.", "Μισή ώρα ή λίγο παραπάνω", "Μέτριο", "/configurar-copia"),
    ("📘", "Πουλήστε ένα ψηφιακό προϊόν", "Από την ιδέα σας σε ένα βιβλίο ή έναν οδηγό προς πώληση: περιεχόμενο, εξώφυλλο, σελίδα και λανσάρισμα.",
     "Αυτό που εξηγείτε κάθε μέρα, οργανωμένο σε έναν οδηγό προς πώληση.", "Μερικά απογεύματα", "Προχωρημένο", "/configurar-producto"),
    ("🔑", "Εφαρμογή της Meta", "Ενώνει το WhatsApp και το Instagram σας με τον βοηθό σας. Τη φτιάχνετε μία φορά και κάνει και για τα δύο.",
     "Με αυτήν, το WhatsApp σας απαντά μόνο του, μέρα και νύχτα.", "Ένα απόγευμα", "Προχωρημένο", "/configurar-meta"),
    ("🖥️", "Λειτουργία για προχωρημένους", "Ο ίδιος σας φάκελος στο VS Code, μια οθόνη για να τρέχετε πολλές δουλειές μαζί.",
     "Ενώ ετοιμάζει μια προσφορά, σε άλλη καρτέλα γράφει τη σελίδα σας.", "Μισή ώρα ή λίγο παραπάνω", "Προχωρημένο", "/configurar-experto"),
]

# Τι λειτουργεί μόλις τελειώσετε τα 4 βήματα: τι είναι και τι γράφετε
LISTAS = [
    ("Τι πρέπει να κάνω σήμερα", "/manana"), ("Μια προσφορά", "/presupuesto-rapido"), ("Ταμείο και εισπράξεις", "/profit-y-caja"),
    ("Το πλάνο της εβδομάδας", "/resumen-semanal"), ("Το κλείσιμο του μήνα", "/cierre-del-mes"), ("Κριτικές και σχόλια", "/comentarios-y-dms"),
    ("Παράπονα", "/reclamos-y-devoluciones"), ("Δημοσιεύσεις", "/contenido-organico"), ("Αποθήκευση της σημερινής δουλειάς", "/ordenar"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Λέει αν αυτά τα κλειδιά έχουν κάτι στο .env. Η τιμή δεν βγαίνει από εδώ."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """Οι εντολές των καρτών που λειτουργούν ήδη."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("contexto/mis-opciones.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/mis-respuestas.md")
    if (RAIZ / "trabajos" / "landing" / "index.html").exists():
        marcadas.add("/configurar-pagina")
    if respuestas and "[όνομα επιχείρησης]" not in respuestas:
        marcadas.add("/configurar-whatsapp")
    if telegram_listo():
        marcadas.add("/configurar-telegram")
    if tiene_en_env("INSTAGRAM_TOKEN"):
        marcadas.add("/configurar-instagram")
    if (RAIZ / "clientes-privado" / "recordatorios.csv").exists():
        marcadas.add("/configurar-recordatorios")
    return marcadas


def en_pantalla():
    ya = usadas()
    print("Ο Δεύτερος Εγκέφαλός σας: όλα όσα έχετε στη διάθεσή σας\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ το χρησιμοποιείτε ήδη' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   Για παράδειγμα: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   Για να το ρυθμίσετε, γράψτε: {comando}\n")
    print("Και αυτά είναι ήδη έτοιμα για χρήση:")
    for que, comando in LISTAS:
        print(f"   {que}: {comando}")


ESTILO = """
:root{--fondo:#f6f4ef;--ficha:#fff;--tinta:#1f2328;--suave:#5b6470;--linea:#e3dfd6;--verde:#0f7a5a;--verdef:#e4f3ed}
*{box-sizing:border-box}body{margin:0;background:var(--fondo);color:var(--tinta);font:20px/1.5 "Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif}
main{max-width:1180px;margin:0 auto;padding:40px 20px 60px}h1{font-size:38px;line-height:1.15;margin:0 0 10px}
.guia{font-size:22px;color:var(--suave);margin:0 0 30px;max-width:44em}
.fichas{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr))}
.ficha{background:var(--ficha);border:1px solid var(--linea);border-radius:18px;padding:24px;display:flex;flex-direction:column}
.ficha h2{font-size:26px;line-height:1.2;margin:0 0 10px}.ficha h2 span{margin-right:8px}.ficha p{margin:0 0 12px}
.ej{color:var(--suave);font-size:18px}.datos{margin-top:auto!important;color:var(--suave);font-size:17px}
.escribi{background:var(--verdef);border-radius:12px;padding:12px 16px;margin:0!important;font-size:17px}
.escribi b{display:block;color:var(--verde);font-size:21px;overflow-wrap:anywhere}
h2.sub{font-size:28px;margin:44px 0 16px}.listas{display:grid;gap:12px 20px;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));margin:0;padding:0;list-style:none}
.listas li{background:var(--ficha);border:1px solid var(--linea);border-radius:12px;padding:12px 18px}.listas b{display:block;color:var(--verde)}.pie{margin-top:32px;color:var(--suave)}
"""


def armar_html():
    partes = []
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        e = html.escape
        partes.append(f'<section class="ficha"><h2><span>{emoji}</span>{e(nombre)}</h2><p>{e(para_que)}</p>'
                      f'<p class="ej">Για παράδειγμα: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">Για να το ρυθμίσετε, γράψτε:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="el"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Ο Δεύτερος Εγκέφαλός σας · Επιλογές</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>Ο Δεύτερος Εγκέφαλός σας</h1>\n"
              '<p class="guia">Όλα αυτά είναι στη διάθεσή σας. Ανοίξτε το Claude στον φάκελό σας <b>mi-cerebro</b>, '
              "αντιγράψτε ό,τι λέει η κάρτα, με την κάθετο μπροστά, και ο βοηθός σας το κάνει μαζί σας, βήμα βήμα.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">Ήδη έτοιμα για χρήση</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">Για να δείτε αυτή τη λίστα από τη συνομιλία, γράψτε: <b>/ver-opciones</b></p>\n</main></body></html>\n')
    (RAIZ / "opciones.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("Έτοιμο: opciones.html (ανοίγει με διπλό κλικ).")


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
    elif "--html" in args:
        armar_html()
    else:
        en_pantalla()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
