"""Ihre Erinnerungen: Zahlungen, Anrufe und Fristen. Sie erscheinen im Morgenhinweis. Eingetragen werden sie von Ihrem Assistenten.

Verwendung (auf dem Mac python3 statt python schreiben):
    python werkzeuge/erinnerungen.py                                   die von heute
    python werkzeuge/erinnerungen.py todos                             die vollständige Liste
    python werkzeuge/erinnerungen.py agregar "Miete zahlen" 2026-03-10 --repite mes --antes 2
    python werkzeuge/erinnerungen.py agregar "Marta anrufen" 2026-03-12 --hora 15:00
    python werkzeuge/erinnerungen.py hecho 3                           hakt Nummer 3 der Liste ab

--repite: semana (jede Woche), mes (jeden Monat) oder año (jedes Jahr). --antes: wie viele Tage vorher erinnert wird (ohne Angabe: 1).
Sie liegen in kunden-privat/erinnerungen.csv, das nicht zu GitHub hochgeladen wird.
Nutzt nur, was Python mitbringt: Es muss nichts installiert werden.
"""
import calendar
import csv
import io
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows gibt in cp1252 aus: Wir erzwingen UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO = RAIZ / "kunden-privat" / "erinnerungen.csv"
COLUMNAS = ["que", "fecha", "hora", "repite", "avisar_antes", "ultimo_hecho", "estado"]
CADA = {"semana": "jede Woche", "mes": "jeden Monat", "año": "jedes Jahr"}
REPITE = {"": "", "no": "", "semana": "semana", "semanal": "semana", "mes": "mes", "mensual": "mes", "año": "año", "ano": "año", "anual": "año"}


def fecha(texto):
    for formato in ("%Y-%m-%d", "%d.%m.%Y", "%d.%m.%y", "%d/%m/%Y",):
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
    except UnicodeDecodeError:  # Excel speichert manchmal in der Windows-Kodierung
        texto = ARCHIVO.read_text(encoding="cp1252", errors="replace")
    primera = texto.splitlines()[0] if texto.strip() else ""
    separador = ";" if ";" in primera and "," not in primera else ","
    return [{c: (fila.get(c) or "").strip() for c in COLUMNAS} for fila in csv.DictReader(io.StringIO(texto, newline=""), delimiter=separador)]


def guardar(filas):
    ARCHIVO.parent.mkdir(exist_ok=True)
    with ARCHIVO.open("w", encoding="utf-8-sig", newline="") as f:  # utf-8-sig: so zeigt Excel Umlaute richtig an
        w = csv.DictWriter(f, COLUMNAS)
        w.writeheader()
        w.writerows(filas)


def mover(base, repite, n):
    """Die n-te Wiederholung ab dem Startdatum. Der 31. wird in kurzen Monaten zum letzten Tag."""
    if repite == "semana":
        return base + timedelta(days=7 * n)
    meses = base.month - 1 + (n if repite == "mes" else 12 * n)
    anio, mes = base.year + meses // 12, meses % 12 + 1
    return date(anio, mes, min(base.day, calendar.monthrange(anio, mes)[1]))


def toca(fila, hoy):
    """Das Datum, an das heute erinnert werden soll, oder None."""
    base = fecha(fila["fecha"])
    if base is None or fila["estado"].lower() == "hecho" or not fila["que"]:
        return None
    antes = int(fila["avisar_antes"]) if fila["avisar_antes"].isdigit() else 1
    repite = REPITE.get(fila["repite"].lower(), "")
    if not repite:
        return base if base - timedelta(days=antes) <= hoy else None
    hecho = fecha(fila["ultimo_hecho"])
    n = 0
    while mover(base, repite, n) < hoy - timedelta(days=6):  # was aus der letzten Woche stammt, bleibt sichtbar, bis es abgehakt ist
        n += 1
    for cual in (mover(base, repite, n), mover(base, repite, n + 1)):
        if cual - timedelta(days=antes) <= hoy and not (hecho and hecho >= cual - timedelta(days=antes)):
            return cual
    return None


def para_hoy(hoy):
    """Die Zeilen des Morgenhinweises, das Überfälligste zuerst. None, wenn es noch keine Erinnerungen gibt."""
    if not ARCHIVO.exists():
        return None
    salida = []
    for fila in leer():
        cual = toca(fila, hoy)
        if cual is None:
            continue
        dias = (cual - hoy).days
        cuando = "heute" if dias == 0 else "morgen" if dias == 1 else f"am {cual:%d.%m.}" if dias > 0 else f"war am {cual:%d.%m.}"
        salida.append((cual, f"{fila['que']} · {cuando}{' um ' + fila['hora'] if fila['hora'] and dias >= 0 else ''}"))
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
        print('Schreiben Sie es so: agregar "Miete zahlen" 2026-03-10 --repite mes')
        return 1
    if extra.get("repite", "").lower() not in REPITE:
        print("--repite kann semana (Woche), mes (Monat) oder año (Jahr) sein.")
        return 1
    if extra.get("hora") and not re.fullmatch(r"([01]?\d|2[0-3]):[0-5]\d", extra["hora"]):
        print("Schreiben Sie die Uhrzeit so: 15:00")
        return 1
    repite = REPITE[extra.get("repite", "").lower()]
    guardar(leer() + [{"que": sueltos[0], "fecha": fecha(sueltos[1]).isoformat(), "hora": extra.get("hora", ""), "repite": repite,
                       "avisar_antes": extra.get("antes", "1"), "ultimo_hecho": "", "estado": "activo"}])
    print(f"✅ Notiert: {sueltos[0]} · {fecha(sueltos[1]):%d.%m.%Y}{' · ' + CADA[repite] if repite else ''}")
    return 0


def hecho(numero):
    filas = leer()
    if not numero.isdigit() or not 1 <= int(numero) <= len(filas):
        print("Nennen Sie mir die Nummer, die hier steht: python werkzeuge/erinnerungen.py todos")
        return 1
    fila = filas[int(numero) - 1]
    fila["ultimo_hecho"] = date.today().isoformat()
    if not fila["repite"]:
        fila["estado"] = "hecho"
    guardar(filas)
    print(f"✅ Erledigt: {fila['que']}{' (beim nächsten Mal erinnere ich Sie wieder)' if fila['repite'] else ''}")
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
    print("\n".join("⏰ " + x for x in hoy) if hoy else "Keine Erinnerungen für heute.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
