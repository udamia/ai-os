"""The morning alert: what is due, who you need to write to and what tasks there are this week.

Usage (on Mac, type python3 instead of python):
    python tools/morning_alert.py                 shows the alert and saves it in work/morning-<fecha>.md
    python tools/morning_alert.py --telegram      also sends a short summary (counts only) to your Telegram
    python tools/morning_alert.py --telegram --con-nombres   the summary with the names (it stays in your Telegram)
    python tools/morning_alert.py --fecha 2026-03-15        calculates as if today were that date

It reads three files from private-clients/ (which is not uploaded to GitHub):
    payments.csv        cliente,concepto,monto,moneda,vence,estado      (estado: pendiente | pagado | cancelado)
    follow-up.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado: abierto | cerrado)
    tasks.md         lines «- [ ] text · vence YYYY-MM-DD» (the date is optional)
The column names and the estado values (pendiente = pending, pagado = paid, cancelado = cancelled,
abierto = open, cerrado = closed) and the word «vence» (= due) stay as they are: the program reads them.
The empty templates are in templates/. If a file is missing, it says so and continues with the others.
It only reads. It sends nothing to clients. It only uses what comes with Python: you don't need to install anything.
"""
import csv
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows prints in cp1252 and gets stuck on emojis: we force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "private-clients"
TRABAJOS = RAIZ / "work"
PIE = "Type /see-options to see everything you can add."
DIAS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def fecha(texto):
    """Accepts YYYY-MM-DD or DD/MM/YYYY. Returns None if it can't understand it."""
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
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    return [{(k or "").strip().lower(): (v or "").strip() for k, v in fila.items()} for fila in filas]


def cobros(hoy):
    filas = leer_csv("payments.csv")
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
            pronto.append(linea + " · [no date]")
        elif v < hoy:
            vencidos.append(f"{linea} · was due on {v.strftime('%d/%m')} ({(hoy - v).days} days)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · due {'today' if v == hoy else 'tomorrow'}")
    vencidos.sort()
    return vencidos, pronto


def seguimientos(hoy):
    filas = leer_csv("follow-up.csv")
    if filas is None:
        return None
    salida = []
    for f in filas:
        if f.get("estado", "abierto").lower() != "abierto" or not f.get("cliente"):
            continue
        p = fecha(f.get("fecha_proximo"))
        if p is None or p <= hoy:
            cuando = "no date" if p is None else ("today" if p == hoy else f"since {p.strftime('%d/%m')}")
            salida.append(f"{f['cliente']} · {f.get('proximo_paso', '?')} · {cuando}")
    return salida


def tareas(hoy):
    ruta = PRIVADO / "tasks.md"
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
            salida.append(f"{texto} · OVERDUE")
        elif v <= limite:
            salida.append(texto)
    return salida


def recordatorios(hoy):
    """The ones you recorded with /set-up-reminders. If you don't use reminders, the alert comes out all the same."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import reminders as r
        return r.para_hoy(hoy)
    except ImportError:
        return None


def armar(hoy):
    c = cobros(hoy)
    s = seguimientos(hoy)
    t = tareas(hoy)
    faltan = [n for n, x in (("payments.csv", c), ("follow-up.csv", s), ("tasks.md", t)) if x is None]
    vencidos, pronto = c if c else ([], [])
    s = s or []
    t = t or []

    primero = []
    primero += [f"Collect: {x}" for x in vencidos[:2]]
    primero += [f"Write to: {x}" for x in s[:2]]
    primero += [f"Do: {x}" for x in t if "OVERDUE" in x][:1]
    primero = primero[:3] or ["Nothing urgent in the folder. A good day to move ahead with your priorities."]

    lineas = [f"☀️ Today, {DIAS[hoy.weekday()]} {hoy.strftime('%d/%m/%Y')}", "", "First things first:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Payments: {len(vencidos)} overdue · {len(pronto)} due today or tomorrow",
               f"📞 Follow-ups: {len(s)} for today", f"☐ Tasks: {len(t)} open this week",
               "📧 Emails and 📅 calendar: your assistant adds them if you have the connector (morning Skill, Step 2)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Reminders: {len(r)} for today")
    if faltan:
        lineas += ["", "Missing: " + ", ".join(faltan) + " in private-clients/ (copy the template from templates/)."]
    if vencidos or pronto:
        lineas += ["", "Payments:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Follow-ups:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Tasks:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Reminders:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {DIAS[hoy.weekday()]} {hoy.strftime('%d/%m')}: {len(vencidos)} overdue payments, {len(pronto)} due today or tomorrow, "
               f"{len(s)} follow-ups, {len(t)} tasks. Details in work/morning-{hoy.isoformat()}.md")
    return "\n".join(lineas), resumen, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--fecha" in args:
        i = args.index("--fecha")
        hoy = fecha(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("Write the date as YYYY-MM-DD after --fecha.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nSaved in {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nFirst things first:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "alert.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
