"""Aggiunge ai tuoi follow-up le persone che hanno scritto al tuo WhatsApp. Lo esegue il tuo assistente.

Uso (su Mac, scrivi python3 invece di python):
    python whatsapp/traer_clientes.py <file.csv>          le aggiunge a clientes-privado/seguimiento.csv
    python whatsapp/traer_clientes.py <file.csv> --ver    mostra cosa aggiungerebbe, senza cambiare niente

Il file arriva da n8n: Data tables > Clienti di WhatsApp > ⋯ > Download CSV.
A chi è già nei tuoi follow-up aggiorna la data e nient'altro. Conserva una copia prima di scrivere.
Usa solo quello che viene con Python: non devi installare niente.
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # Windows stampa in cp1252: forziamo UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "clientes-privado" / "seguimiento.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"appuntament": "confermare l'appuntamento", "preventiv": "mandare il preventivo", "prezz": "chiedere se vuole il preventivo"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # a volte Excel salva con la codifica di Windows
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
        print(f"Non trovo il file {origen}. Di solito è in Download.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("Quel file non è quello di n8n. Scaricalo da Data tables > Clienti di WhatsApp > Download CSV.")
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
        paso = "rispondergli" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "vedere se ha bisogno di altro")
        actuales.append({"cliente": p.get("nombre") or "Senza nome", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "Senza nome")
    print(f"Da aggiungere: {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · Con la data aggiornata: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("seguimiento-copia.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ Fatto: sono in clientes-privado/seguimiento.csv e domani escono nell'avviso.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
