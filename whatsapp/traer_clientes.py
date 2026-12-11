"""Προσθέτει στη λίστα παρακολούθησής σας τα άτομα που έγραψαν στο WhatsApp σας. Το τρέχει ο βοηθός σας.

Χρήση (σε Mac, γράψτε python3 αντί για python):
    python whatsapp/traer_clientes.py <αρχείο.csv>          τα προσθέτει στο clientes-privado/seguimiento.csv
    python whatsapp/traer_clientes.py <αρχείο.csv> --ver    δείχνει τι θα πρόσθετε, χωρίς να αλλάξει τίποτα

Το αρχείο βγαίνει από το n8n: Data tables > WhatsApp πελάτες > ⋯ > Download CSV.
Σε όποιον είναι ήδη στη λίστα σας ανανεώνει την ημερομηνία και τίποτα άλλο. Κρατά αντίγραφο πριν γράψει.
Χρησιμοποιεί μόνο ό,τι έχει η Python: δεν χρειάζεται να εγκαταστήσετε τίποτα.
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # Τα Windows τυπώνουν σε cp1252: επιβάλλουμε UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "clientes-privado" / "seguimiento.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"ραντεβού": "επιβεβαίωση του ραντεβού", "προσφορ": "αποστολή της προσφοράς", "τιμ": "ερώτηση αν θέλει προσφορά"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # το Excel αποθηκεύει καμιά φορά στην κωδικοποίηση των Windows
        texto = ruta.read_text(encoding="cp1253", errors="replace")
    primera = texto.splitlines()[0] if texto.strip() else ""
    filas = csv.DictReader(io.StringIO(texto, newline=""), delimiter=";" if ";" in primera and "," not in primera else ",")
    return [{(k or "").strip(): (v or "").strip() for k, v in x.items() if k} for x in filas], [c.strip() for c in filas.fieldnames or []]


def main(args):
    sueltos = [a for a in args if not a.startswith("--")]
    if not sueltos or "--ayuda" in args or "--help" in args:
        print(__doc__)
        return 0 if sueltos or args else 1
    origen = Path(sueltos[0])
    if not origen.exists():
        print(f"Δεν βρίσκω το αρχείο {origen}. Συνήθως είναι στις Λήψεις.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("Αυτό το αρχείο δεν είναι του n8n. Κατεβάστε το από το Data tables > WhatsApp πελάτες > Download CSV.")
        return 1
    actuales, cols = leer(SEGUIMIENTO) if SEGUIMIENTO.exists() else ([], COLUMNAS)
    cols = cols + [c for c in COLUMNAS if c not in cols]
    sumadas, renovadas = [], 0
    for p in personas:
        marca = f"WhatsApp {p.get('telefono') or p['cliente_id']}"
        dia = (p.get("ultimo_contacto") or date.today().isoformat())[:10]
        fila = next((x for x in actuales if marca in x.get("notas", "")), None)
        if fila:
            if dia > fila.get("ultimo_contacto", ""):
                fila["ultimo_contacto"] = dia
                renovadas += 1
            continue
        paso = "απάντηση στο μήνυμά του" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "ερώτηση αν χρειάζεται κάτι άλλο")
        actuales.append({"cliente": p.get("nombre") or "Χωρίς όνομα", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "Χωρίς όνομα")
    print(f"Για προσθήκη: {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · Με ανανεωμένη ημερομηνία: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("seguimiento-copia.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ Έτοιμο: είναι στο clientes-privado/seguimiento.csv και αύριο βγαίνουν στην ειδοποίηση.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
