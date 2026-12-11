"""Suma a tu seguimiento las personas que le escribieron a tu WhatsApp. Lo corre tu asistente.

Uso (en Mac, escribí python3 en lugar de python):
    python whatsapp/traer_clientes.py <archivo.csv>          las suma a clientes-privado/seguimiento.csv
    python whatsapp/traer_clientes.py <archivo.csv> --ver    muestra qué sumaría, sin cambiar nada

El archivo sale de n8n: Data tables > Clientes de WhatsApp > ⋯ > Download CSV.
A quien ya está en tu seguimiento le renueva la fecha y nada más. Guarda una copia antes de escribir.
Solo usa lo que trae Python: no hay que instalar nada.
"""
import csv
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # Windows imprime en cp1252: forzamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "clientes-privado" / "seguimiento.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"turno": "confirmar el turno", "presupuesto": "mandar el presupuesto", "precio": "preguntar si quiere el presupuesto"}


def leer(ruta):
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        filas = csv.DictReader(f)
        return [{(k or "").strip(): (v or "").strip() for k, v in x.items() if k} for x in filas], [c.strip() for c in filas.fieldnames or []]


def main(args):
    sueltos = [a for a in args if not a.startswith("--")]
    if not sueltos or "--ayuda" in args or "--help" in args:
        print(__doc__)
        return 0 if sueltos or args else 1
    origen = Path(sueltos[0])
    if not origen.exists():
        print(f"No encuentro el archivo {origen}. Suele quedar en Descargas.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("Ese archivo no es el de n8n. Bajalo desde Data tables > Clientes de WhatsApp > Download CSV.")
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
        paso = "contestarle" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "ver si necesita algo más")
        actuales.append({"cliente": p.get("nombre") or "Sin nombre", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "Sin nombre")
    print(f"Para sumar: {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · Con fecha renovada: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("seguimiento-copia.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ Listo: están en clientes-privado/seguimiento.csv y mañana salen en el aviso.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
