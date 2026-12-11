"""Fügt Ihrer Nachfassliste die Personen hinzu, die Ihrem WhatsApp geschrieben haben. Ausgeführt wird es von Ihrem Assistenten.

Verwendung (auf dem Mac python3 statt python schreiben):
    python whatsapp/kunden_holen.py <Datei.csv>          fügt sie zu kunden-privat/nachfassen.csv hinzu
    python whatsapp/kunden_holen.py <Datei.csv> --ver    zeigt, was hinzukäme, ohne etwas zu ändern

Die Datei kommt aus n8n: Data tables > WhatsApp-Kunden > ⋯ > Download CSV.
Bei Personen, die schon in Ihrer Liste stehen, wird nur das Datum erneuert. Vor dem Schreiben wird eine Kopie abgelegt.
Nutzt nur, was Python mitbringt: Es muss nichts installiert werden.
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # Windows gibt in cp1252 aus: Wir erzwingen UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "kunden-privat" / "nachfassen.csv"
COLUMNAS = ["kunde", "letzter_kontakt", "naechster_schritt", "naechstes_datum", "status", "notizen"]
PASOS = {"termin": "den Termin bestätigen", "angebot": "das Angebot schicken", "preis": "fragen, ob ein Angebot gewünscht ist"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Excel speichert manchmal in der Windows-Kodierung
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
        print(f"Ich finde die Datei {origen} nicht. Meist liegt sie unter Downloads.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("Diese Datei ist nicht die aus n8n. Laden Sie sie unter Data tables > WhatsApp-Kunden > Download CSV herunter.")
        return 1
    actuales, cols = leer(SEGUIMIENTO) if SEGUIMIENTO.exists() else ([], COLUMNAS)
    cols = cols + [c for c in COLUMNAS if c not in cols]
    sumadas, renovadas = [], 0
    for p in personas:
        marca = f"WhatsApp {p.get('telefono') or p['cliente_id']}"
        dia = (p.get("ultimo_contacto") or date.today().isoformat())[:10]
        fila = next((x for x in actuales if marca in x.get("notizen", "")), None)
        if fila:
            if dia > fila.get("letzter_kontakt", ""):
                fila["letzter_kontakt"] = dia
                renovadas += 1
            continue
        paso = "antworten" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "nachfragen, ob noch etwas gebraucht wird")
        actuales.append({"kunde": p.get("nombre") or "Ohne Namen", "letzter_kontakt": dia, "naechster_schritt": paso,
                         "naechstes_datum": date.today().isoformat(), "status": "offen",
                         "notizen": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "Ohne Namen")
    print(f"Zum Hinzufügen: {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · Mit erneuertem Datum: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("nachfassen-kopie.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ Fertig: Sie stehen in kunden-privat/nachfassen.csv und erscheinen morgen im Hinweis.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
