"""Tus recordatorios: pagos, llamadas y vencimientos. Salen en el aviso de la mañana. Los carga tu asistente.

Uso (en Mac, escribí python3 en lugar de python):
    python herramientas/recordatorios.py                                   los que tocan hoy
    python herramientas/recordatorios.py todos                             la lista completa
    python herramientas/recordatorios.py agregar "Pagar el alquiler" 2026-03-10 --repite mes --antes 2
    python herramientas/recordatorios.py agregar "Llamar a Marta" 2026-03-12 --hora 15:00
    python herramientas/recordatorios.py hecho 3                           marca el número 3 de la lista

--repite: semana, mes o año. --antes: con cuántos días de anticipación avisa (si no decís, 1).
Viven en clientes-privado/recordatorios.csv, que no se sube a GitHub.
Solo usa lo que trae Python: no hay que instalar nada.
"""
import calendar
import csv
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows imprime en cp1252: forzamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO = RAIZ / "clientes-privado" / "recordatorios.csv"
COLUMNAS = ["que", "fecha", "hora", "repite", "avisar_antes", "ultimo_hecho", "estado"]
REPITE = {"": "", "no": "", "semana": "semana", "semanal": "semana", "mes": "mes", "mensual": "mes", "año": "año", "ano": "año", "anual": "año"}


def fecha(texto):
    for formato in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime((texto or "").strip(), formato).date()
        except ValueError:
            pass
    return None


def leer():
    if not ARCHIVO.exists():
        return []
    with ARCHIVO.open(encoding="utf-8-sig", newline="") as f:
        return [{c: (fila.get(c) or "").strip() for c in COLUMNAS} for fila in csv.DictReader(f)]


def guardar(filas):
    ARCHIVO.parent.mkdir(exist_ok=True)
    with ARCHIVO.open("w", encoding="utf-8-sig", newline="") as f:  # utf-8-sig: así Excel muestra bien las tildes
        w = csv.DictWriter(f, COLUMNAS)
        w.writeheader()
        w.writerows(filas)


def mover(base, repite, n):
    """La repetición número n a partir de la fecha base. El 31 pasa al último día de los meses cortos."""
    if repite == "semana":
        return base + timedelta(days=7 * n)
    meses = base.month - 1 + (n if repite == "mes" else 12 * n)
    anio, mes = base.year + meses // 12, meses % 12 + 1
    return date(anio, mes, min(base.day, calendar.monthrange(anio, mes)[1]))


def toca(fila, hoy):
    """La fecha que hay que avisar hoy, o None."""
    base = fecha(fila["fecha"])
    if base is None or fila["estado"].lower() == "hecho" or not fila["que"]:
        return None
    antes = int(fila["avisar_antes"]) if fila["avisar_antes"].isdigit() else 1
    repite = REPITE.get(fila["repite"].lower(), "")
    if not repite:
        return base if base - timedelta(days=antes) <= hoy else None
    hecho = fecha(fila["ultimo_hecho"])
    n = 0
    while mover(base, repite, n) < hoy - timedelta(days=6):  # lo de la última semana sigue a la vista si no se marcó
        n += 1
    for cual in (mover(base, repite, n), mover(base, repite, n + 1)):
        if cual - timedelta(days=antes) <= hoy and not (hecho and hecho >= cual - timedelta(days=antes)):
            return cual
    return None


def para_hoy(hoy):
    """Los renglones del aviso de la mañana, lo más atrasado primero. None si todavía no hay recordatorios."""
    if not ARCHIVO.exists():
        return None
    salida = []
    for fila in leer():
        cual = toca(fila, hoy)
        if cual is None:
            continue
        dias = (cual - hoy).days
        cuando = "hoy" if dias == 0 else "mañana" if dias == 1 else f"el {cual:%d/%m}" if dias > 0 else f"era el {cual:%d/%m}"
        salida.append((cual, f"{fila['que']} · {cuando}{' a las ' + fila['hora'] if fila['hora'] and dias >= 0 else ''}"))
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
        print('Escribilo así: agregar "Pagar el alquiler" 2026-03-10 --repite mes')
        return 1
    if extra.get("repite", "").lower() not in REPITE:
        print("--repite puede ser semana, mes o año.")
        return 1
    if extra.get("hora") and not re.fullmatch(r"([01]?\d|2[0-3]):[0-5]\d", extra["hora"]):
        print("Escribí la hora así: 15:00")
        return 1
    repite = REPITE[extra.get("repite", "").lower()]
    guardar(leer() + [{"que": sueltos[0], "fecha": fecha(sueltos[1]).isoformat(), "hora": extra.get("hora", ""), "repite": repite,
                       "avisar_antes": extra.get("antes", "1"), "ultimo_hecho": "", "estado": "activo"}])
    print(f"✅ Anotado: {sueltos[0]} · {fecha(sueltos[1]):%d/%m/%Y}{' · cada ' + repite if repite else ''}")
    return 0


def hecho(numero):
    filas = leer()
    if not numero.isdigit() or not 1 <= int(numero) <= len(filas):
        print("Decime el número que muestra: python herramientas/recordatorios.py todos")
        return 1
    fila = filas[int(numero) - 1]
    fila["ultimo_hecho"] = date.today().isoformat()
    if not fila["repite"]:
        fila["estado"] = "hecho"
    guardar(filas)
    print(f"✅ Hecho: {fila['que']}{' (te aviso la próxima vez)' if fila['repite'] else ''}")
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
            print(f"{n}. {f['que']} · {f['fecha']}{' · cada ' + f['repite'] if f['repite'] else ''}{' · ✅' if f['estado'] == 'hecho' else ''}")
        return 0
    hoy = para_hoy(date.today())
    print("\n".join("⏰ " + x for x in hoy) if hoy else "No hay recordatorios para hoy.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
