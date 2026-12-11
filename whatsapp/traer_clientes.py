"""Добавя към проследяването ви хората, които са писали на вашия WhatsApp. Изпълнява го асистентът ви.

Употреба (на Mac пишете python3 вместо python):
    python whatsapp/traer_clientes.py <файл.csv>          добавя ги в clientes-privado/seguimiento.csv
    python whatsapp/traer_clientes.py <файл.csv> --ver    показва какво би добавил, без да променя нищо

Файлът идва от n8n: Data tables > WhatsApp клиенти > ⋯ > Download CSV.
На тези, които вече са в проследяването ви, обновява само датата. Пази копие, преди да пише.
Ползва само това, което идва с Python: не е нужно да инсталирате нищо.
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # Windows пише в cp1252: налагаме UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "clientes-privado" / "seguimiento.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"час": "потвърждаване на часа", "оферт": "изпращане на офертата", "цен": "да се попита дали иска оферта"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Excel понякога записва в кодировката на Windows
        texto = ruta.read_text(encoding="cp1251", errors="replace")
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
        print(f"Не намирам файла {origen}. Обикновено е в „Изтегляния“.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("Този файл не е от n8n. Изтеглете го от Data tables > WhatsApp клиенти > Download CSV.")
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
        paso = "отговорете му" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "да се провери дали има нужда от още нещо")
        actuales.append({"cliente": p.get("nombre") or "Без име", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "Без име")
    print(f"За добавяне: {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · С обновена дата: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("seguimiento-copia.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ Готово: те са в clientes-privado/seguimiento.csv и утре излизат в известието.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
