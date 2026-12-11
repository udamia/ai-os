"""Η πρωινή ειδοποίηση: τι λήγει, σε ποιον πρέπει να γράψετε και ποιες εργασίες υπάρχουν αυτή την εβδομάδα.

Χρήση (σε Mac, γράψτε python3 αντί για python):
    python herramientas/aviso_manana.py                 δείχνει την ειδοποίηση και την αποθηκεύει στο trabajos/manana-<fecha>.md
    python herramientas/aviso_manana.py --telegram      στέλνει και μια σύντομη σύνοψη (μόνο αριθμούς) στο Telegram σας
    python herramientas/aviso_manana.py --telegram --con-nombres   η σύνοψη με τα ονόματα (μένει στο Telegram σας)
    python herramientas/aviso_manana.py --fecha 2026-03-15        υπολογίζει σαν σήμερα να ήταν εκείνη η ημερομηνία

Διαβάζει τρία αρχεία από το clientes-privado/ (που δεν ανεβαίνει στο GitHub):
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      (estado: pendiente | pagado | cancelado)
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado: abierto | cerrado)
    tareas.md         γραμμές «- [ ] κείμενο · vence ΕΕΕΕ-ΜΜ-ΗΗ» (η ημερομηνία είναι προαιρετική)
Τα ονόματα των στηλών και οι τιμές του estado (pendiente = εκκρεμεί, pagado = πληρώθηκε, cancelado = ακυρώθηκε,
abierto = ανοιχτό, cerrado = κλειστό) και η λέξη «vence» (= λήγει) μένουν όπως είναι: τα διαβάζει το πρόγραμμα.
Τα κενά πρότυπα είναι στο plantillas/. Αν λείπει ένα αρχείο, το λέει και συνεχίζει με τα άλλα.
Αν το Excel αποθηκεύσει το CSV με ερωτηματικό (;) ή με ελληνική κωδικοποίηση (όπως γίνεται στην Ελλάδα), το διαβάζει κανονικά.
Μόνο διαβάζει. Δεν στέλνει τίποτα σε πελάτες. Χρησιμοποιεί μόνο ό,τι έρχεται με την Python: δεν χρειάζεται να εγκαταστήσετε τίποτα.
"""
import csv
import io
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Τα Windows τυπώνουν σε cp1252 και κολλάνε στα ελληνικά και στα emoji: επιβάλλουμε UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
PIE = "Γράψτε /ver-opciones για να δείτε όλα όσα μπορείτε να προσθέσετε."
DIAS = ["Δευτέρα", "Τρίτη", "Τετάρτη", "Πέμπτη", "Παρασκευή", "Σάββατο", "Κυριακή"]


def fecha(texto):
    """Δέχεται ΕΕΕΕ-ΜΜ-ΗΗ ή ΗΗ/ΜΜ/ΕΕΕΕ. Επιστρέφει None αν δεν την καταλαβαίνει."""
    texto = (texto or "").strip()
    for formato in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            pass
    return None


def leer_csv(nombre):
    ruta = PRIVADO / nombre
    if not ruta.exists():
        return None
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Το Excel στα ελληνικά Windows αποθηκεύει το απλό «CSV» σε cp1253 (ελληνικά γράμματα)
        texto = ruta.read_text(encoding="cp1253", errors="replace")
    encabezado = texto.splitlines()[0] if texto.strip() else ""
    # Το ελληνικό Excel χωρίζει τις στήλες με ερωτηματικό (;): αν η κεφαλίδα το έχει και δεν έχει κόμματα, χρησιμοποιείται αυτό.
    separador = ";" if ";" in encabezado and "," not in encabezado else ","
    filas = list(csv.DictReader(io.StringIO(texto, newline=""), delimiter=separador))
    return [{(k or "").strip().lower(): (v or "").strip() for k, v in fila.items()} for fila in filas]


def cobros(hoy):
    filas = leer_csv("cobros.csv")
    if filas is None:
        return None
    vencidos, pronto = [], []
    for f in filas:
        if f.get("estado", "pendiente").lower() != "pendiente":
            continue
        if not f.get("cliente") and not f.get("concepto"):
            continue
        v = fecha(f.get("vence"))
        linea = f"{f.get('cliente', '?')} · {f.get('concepto', '')} · {f.get('monto', '?')} {f.get('moneda', '')}".strip()
        if v is None:
            pronto.append(linea + " · [χωρίς ημερομηνία]")
        elif v < hoy:
            vencidos.append(f"{linea} · έληξε στις {v.strftime('%d/%m')} ({(hoy - v).days} ημέρες)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · λήγει {'σήμερα' if v == hoy else 'αύριο'}")
    vencidos.sort()
    return vencidos, pronto


def seguimientos(hoy):
    filas = leer_csv("seguimiento.csv")
    if filas is None:
        return None
    salida = []
    for f in filas:
        if f.get("estado", "abierto").lower() != "abierto" or not f.get("cliente"):
            continue
        p = fecha(f.get("fecha_proximo"))
        if p is None or p <= hoy:
            cuando = "χωρίς ημερομηνία" if p is None else ("σήμερα" if p == hoy else f"από τις {p.strftime('%d/%m')}")
            salida.append(f"{f['cliente']} · {f.get('proximo_paso', '?')} · {cuando}")
    return salida


def tareas(hoy):
    ruta = PRIVADO / "tareas.md"
    if not ruta.exists():
        return None
    salida = []
    limite = hoy + timedelta(days=7)
    for linea in ruta.read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"\s*-\s*\[ \]\s*(.+)", linea)
        if not m:
            continue
        texto = m.group(1).strip()
        mv = re.search(r"vence\s+(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{2,4})", texto)
        v = fecha(mv.group(1)) if mv else None
        if v is None:
            salida.append(texto)
        elif v < hoy:
            salida.append(f"{texto} · ΕΚΠΡΟΘΕΣΜΗ")
        elif v <= limite:
            salida.append(texto)
    return salida


def recordatorios(hoy):
    """Αυτές που καταχωρίσατε με το /configurar-recordatorios. Αν δεν χρησιμοποιείτε υπενθυμίσεις, η ειδοποίηση βγαίνει το ίδιο."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import recordatorios as r
        return r.para_hoy(hoy)
    except ImportError:
        return None


def armar(hoy):
    c = cobros(hoy)
    s = seguimientos(hoy)
    t = tareas(hoy)
    faltan = [n for n, x in (("cobros.csv", c), ("seguimiento.csv", s), ("tareas.md", t)) if x is None]
    vencidos, pronto = c if c else ([], [])
    s = s or []
    t = t or []

    primero = []
    primero += [f"Είσπραξη: {x}" for x in vencidos[:2]]
    primero += [f"Γράψτε σε: {x}" for x in s[:2]]
    primero += [f"Κάντε: {x}" for x in t if "ΕΚΠΡΟΘΕΣΜΗ" in x][:1]
    primero = primero[:3] or ["Τίποτα επείγον στον φάκελο. Καλή μέρα για να προχωρήσετε τις προτεραιότητές σας."]

    lineas = [f"☀️ Σήμερα, {DIAS[hoy.weekday()]} {hoy.strftime('%d/%m/%Y')}", "", "Πρώτα απ' όλα:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Πληρωμές: {len(vencidos)} ληξιπρόθεσμες · {len(pronto)} λήγουν σήμερα ή αύριο",
               f"📞 Παρακολουθήσεις: {len(s)} για σήμερα", f"☐ Εργασίες: {len(t)} ανοιχτές αυτή την εβδομάδα",
               "📧 Email και 📅 ημερολόγιο: τα προσθέτει ο βοηθός σας αν έχετε τον σύνδεσμο (Skill manana, Βήμα 2)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Υπενθυμίσεις: {len(r)} για σήμερα")
    if faltan:
        lineas += ["", "Λείπει: " + ", ".join(faltan) + " στο clientes-privado/ (αντιγράψτε το πρότυπο από το plantillas/)."]
    if vencidos or pronto:
        lineas += ["", "Πληρωμές:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Παρακολουθήσεις:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Εργασίες:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Υπενθυμίσεις:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {DIAS[hoy.weekday()]} {hoy.strftime('%d/%m')}: {len(vencidos)} ληξιπρόθεσμες πληρωμές, {len(pronto)} λήγουν σήμερα ή αύριο, "
               f"{len(s)} παρακολουθήσεις, {len(t)} εργασίες. Λεπτομέρειες στο trabajos/manana-{hoy.isoformat()}.md")
    return "\n".join(lineas), resumen, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda", "βοήθεια") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--fecha" in args:
        i = args.index("--fecha")
        hoy = fecha(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("Γράψτε την ημερομηνία ως ΕΕΕΕ-ΜΜ-ΗΗ μετά το --fecha.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nΑποθηκεύτηκε στο {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nΠρώτα απ' όλα:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
