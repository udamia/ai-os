"""Your reminders: payments, calls and due dates. They come out in the morning alert. Your assistant records them.

How to use it (on a Mac, type python3 instead of python):
    python tools/reminders.py                                   today's reminders
    python tools/reminders.py todos                             the full list
    python tools/reminders.py agregar "Pay the rent" 2026-03-10 --repite mes --antes 2
    python tools/reminders.py agregar "Call Marta" 2026-03-12 --hora 15:00
    python tools/reminders.py hecho 3                           marks number 3 on the list as done

--repite: semana (every week), mes (every month) or año (every year). --antes: how many days ahead it lets you know (1 if you don't say).
They live in private-clients/reminders.csv, which is not uploaded to GitHub.
It only uses what comes with Python: there is nothing to install.
"""
import calendar
import csv
import io
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows prints in cp1252: we force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO = RAIZ / "private-clients" / "reminders.csv"
COLUMNAS = ["que", "fecha", "hora", "repite", "avisar_antes", "ultimo_hecho", "estado"]
CADA = {"semana": "every week", "mes": "every month", "año": "every year"}
REPITE = {"": "", "no": "", "semana": "semana", "semanal": "semana", "mes": "mes", "mensual": "mes", "año": "año", "ano": "año", "anual": "año"}


def fecha(texto):
    for formato in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y", "%d.%m.%Y",):
        try:
            return datetime.strptime((texto or "").replace(" ", ""), formato).date()
        except ValueError:
            pass
    return None


def leer():
    if not ARCHIVO.exists():
        return []
    try:
        texto = ARCHIVO.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Excel sometimes saves in the Windows encoding
        texto = ARCHIVO.read_text(encoding="cp1252", errors="replace")
    primera = texto.splitlines()[0] if texto.strip() else ""
    separador = ";" if ";" in primera and "," not in primera else ","
    return [{c: (fila.get(c) or "").strip() for c in COLUMNAS} for fila in csv.DictReader(io.StringIO(texto, newline=""), delimiter=separador)]


def guardar(filas):
    ARCHIVO.parent.mkdir(exist_ok=True)
    with ARCHIVO.open("w", encoding="utf-8-sig", newline="") as f:  # utf-8-sig: this way Excel shows accents correctly
        w = csv.DictWriter(f, COLUMNAS)
        w.writeheader()
        w.writerows(filas)


def mover(base, repite, n):
    """Repetition number n from the starting date. The 31st moves to the last day in short months."""
    if repite == "semana":
        return base + timedelta(days=7 * n)
    meses = base.month - 1 + (n if repite == "mes" else 12 * n)
    anio, mes = base.year + meses // 12, meses % 12 + 1
    return date(anio, mes, min(base.day, calendar.monthrange(anio, mes)[1]))


def toca(fila, hoy):
    """The date to announce today, or None."""
    base = fecha(fila["fecha"])
    if base is None or fila["estado"].lower() == "hecho" or not fila["que"]:
        return None
    antes = int(fila["avisar_antes"]) if fila["avisar_antes"].isdigit() else 1
    repite = REPITE.get(fila["repite"].lower(), "")
    if not repite:
        return base if base - timedelta(days=antes) <= hoy else None
    hecho = fecha(fila["ultimo_hecho"])
    n = 0
    while mover(base, repite, n) < hoy - timedelta(days=6):  # anything from the last week stays in view until it is marked
        n += 1
    for cual in (mover(base, repite, n), mover(base, repite, n + 1)):
        if cual - timedelta(days=antes) <= hoy and not (hecho and hecho >= cual - timedelta(days=antes)):
            return cual
    return None


def para_hoy(hoy):
    """The lines for the morning alert, the most overdue first. None if there are no reminders yet."""
    if not ARCHIVO.exists():
        return None
    salida = []
    for fila in leer():
        cual = toca(fila, hoy)
        if cual is None:
            continue
        dias = (cual - hoy).days
        cuando = "today" if dias == 0 else "tomorrow" if dias == 1 else f"on {cual:%d %b}" if dias > 0 else f"was due {cual:%d %b}"
        salida.append((cual, f"{fila['que']} · {cuando}{' at ' + fila['hora'] if fila['hora'] and dias >= 0 else ''}"))
    return [texto for _, texto in sorted(salida)]


def agregar(args):
    sueltos, extra, i = [], {}, 0
    while i < len(args):
        if args[i].startswith("--") and i + 1 < len(args):
            extra[args[i][2:]] = args[i + 1]
            i += 2
        else:
            sueltos.append(args[i])
            i += 1
    if len(sueltos) != 2 or fecha(sueltos[1]) is None:
        print('Type it like this: agregar "Pay the rent" 2026-03-10 --repite mes')
        return 1
    if extra.get("repite", "").lower() not in REPITE:
        print("--repite can be semana (week), mes (month) or año (year).")
        return 1
    if extra.get("hora") and not re.fullmatch(r"([01]?\d|2[0-3]):[0-5]\d", extra["hora"]):
        print("Type the time like this: 15:00")
        return 1
    repite = REPITE[extra.get("repite", "").lower()]
    guardar(leer() + [{"que": sueltos[0], "fecha": fecha(sueltos[1]).isoformat(), "hora": extra.get("hora", ""), "repite": repite,
                       "avisar_antes": extra.get("antes", "1"), "ultimo_hecho": "", "estado": "activo"}])
    print(f"✅ Noted: {sueltos[0]} · {fecha(sueltos[1]):%d %b %Y}{' · ' + CADA[repite] if repite else ''}")
    return 0


def hecho(numero):
    filas = leer()
    if not numero.isdigit() or not 1 <= int(numero) <= len(filas):
        print("Tell me the number shown by: python tools/reminders.py todos")
        return 1
    fila = filas[int(numero) - 1]
    fila["ultimo_hecho"] = date.today().isoformat()
    if not fila["repite"]:
        fila["estado"] = "hecho"
    guardar(filas)
    print(f"✅ Done: {fila['que']}{' (I will let you know next time)' if fila['repite'] else ''}")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if args and args[0] == "agregar":
        return agregar(args[1:])
    if args and args[0] == "hecho" and len(args) > 1:
        return hecho(args[1])
    if args and args[0] == "todos":
        for n, f in enumerate(leer(), 1):
            print(f"{n}. {f['que']} · {f['fecha']}{' · ' + CADA.get(f['repite'], f['repite']) if f['repite'] else ''}{' · ✅' if f['estado'] == 'hecho' else ''}")
        return 0
    hoy = para_hoy(date.today())
    print("\n".join("⏰ " + x for x in hoy) if hoy else "No reminders for today.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
