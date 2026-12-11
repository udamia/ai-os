"""Hozzáadja az utánkövetésedhez azokat, akik írtak neked WhatsAppon. Az asszisztensed futtatja.

Használat (Macen a python helyett python3-at írj):
    python whatsapp/traer_clientes.py <archivo.csv>          hozzáadja őket a clientes-privado/seguimiento.csv fájlhoz
    python whatsapp/traer_clientes.py <archivo.csv> --ver    megmutatja, kiket adna hozzá, de nem változtat semmit

A fájlt az n8n-ből töltöd le: **Data tables** > **Clientes de WhatsApp** > ⋯ > **Download CSV**.
Aki már szerepel az utánkövetésedben, annál csak a dátumot frissíti. Mentés előtt biztonsági másolatot készít.
Csak azt használja, ami a Pythonban alapból benne van: semmit nem kell telepíteni.
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # A Windows cp1252-ben ír ki: UTF-8-ra állítjuk.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "clientes-privado" / "seguimiento.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"időpont": "visszaigazolni az időpontot", "ajánlat": "elküldeni az árajánlatot", "ár": "megkérdezni, kér-e árajánlatot"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Az Excel néha a Windows saját kódolásával ment
        texto = ruta.read_text(encoding="cp1250", errors="replace")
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
        print(f"Nem találom ezt a fájlt: {origen}. Általában a Letöltések mappában van.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("Ez nem az n8n-es fájl. Töltsd le innen: Data tables > Clientes de WhatsApp > Download CSV.")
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
        paso = "válaszolni neki" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "megnézni, kell-e még valami")
        actuales.append({"cliente": p.get("nombre") or "Név nélkül", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "Név nélkül")
    print(f"Új: {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · Frissített dátummal: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("seguimiento-copia.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ Kész: bekerültek a clientes-privado/seguimiento.csv fájlba, és holnap ott lesznek a reggeli összefoglalóban.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
