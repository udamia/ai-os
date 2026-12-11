"""Přidá do vašeho sledování lidi, kteří napsali na váš WhatsApp. Spouští to váš asistent.

Použití (na Macu pište python3 místo python):
    python whatsapp/traer_clientes.py <soubor.csv>          přidá je do clientes-privado/seguimiento.csv
    python whatsapp/traer_clientes.py <soubor.csv> --ver    ukáže, co by přidal, a nic nezmění

Soubor je z n8n: Data tables > Zákazníci z WhatsAppu > ⋯ > Download CSV.
Kdo už ve sledování je, tomu obnoví jen datum. Před zápisem uloží kopii.
Používá jen to, co je součástí Pythonu: není potřeba nic instalovat.
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # Windows vypisuje v cp1252: vynutíme UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "clientes-privado" / "seguimiento.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"termín": "potvrdit termín", "nabídk": "poslat nabídku", "cen": "zeptat se, jestli chce nabídku"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Excel někdy ukládá v kódování Windows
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
        print(f"Soubor {origen} nenacházím. Obvykle bývá ve Stažených souborech.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("Tohle není soubor z n8n. Stáhněte ho z Data tables > Zákazníci z WhatsAppu > Download CSV.")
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
        paso = "odpovědět mu" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "zjistit, jestli nepotřebuje ještě něco")
        actuales.append({"cliente": p.get("nombre") or "Beze jména", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "Beze jména")
    print(f"K přidání: {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · S obnoveným datem: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("seguimiento-copia.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ Hotovo: jsou v clientes-privado/seguimiento.csv a zítra se objeví v upozornění.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
