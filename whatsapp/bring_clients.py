"""Adds the people who wrote to your WhatsApp to your follow-up list. Your assistant runs it.

How to use it (on a Mac, type python3 instead of python):
    python whatsapp/bring_clients.py <file.csv>          adds them to private-clients/follow-up.csv
    python whatsapp/bring_clients.py <file.csv> --ver    shows what it would add, without changing anything

The file comes from n8n: Data tables > WhatsApp clients > ⋯ > Download CSV.
For anyone already on your list it refreshes the date and nothing else. It keeps a copy before writing.
It only uses what comes with Python: there is nothing to install.
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # Windows prints in cp1252: we force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "private-clients" / "follow-up.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"appointment": "confirm the appointment", "quote": "send the quote", "price": "ask whether they want a quote"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Excel sometimes saves in the Windows encoding
        texto = ruta.read_text(encoding="cp1252", errors="replace")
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
        print(f"I can't find the file {origen}. It is usually in Downloads.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("That file isn't the one from n8n. Download it from Data tables > WhatsApp clients > Download CSV.")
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
        paso = "answer them" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "see whether they need anything else")
        actuales.append({"cliente": p.get("nombre") or "No name", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "No name")
    print(f"To add: {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · With a refreshed date: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("follow-up-copy.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ Done: they are in private-clients/follow-up.csv and tomorrow they come out in the alert.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
