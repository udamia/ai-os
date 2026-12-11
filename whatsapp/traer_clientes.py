"""Ajoute à votre suivi les personnes qui ont écrit à votre WhatsApp. C'est votre assistant qui le lance.

Utilisation (sur Mac, tapez python3 au lieu de python) :
    python whatsapp/traer_clientes.py <fichier.csv>          les ajoute à clientes-privado/seguimiento.csv
    python whatsapp/traer_clientes.py <fichier.csv> --ver    montre ce qu'il ajouterait, sans rien changer

Le fichier vient de n8n : Data tables > Clients WhatsApp > ⋯ > Download CSV.
Pour qui est déjà dans votre suivi, il met la date à jour et rien d'autre. Il garde une copie avant d'écrire.
N'utilise que ce que Python contient déjà : il n'y a rien à installer.
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # Windows affiche en cp1252 : on force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "clientes-privado" / "seguimiento.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"rendez-vous": "confirmer le rendez-vous", "devis": "envoyer le devis", "prix": "demander si un devis l'intéresse"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Excel enregistre parfois dans l'encodage de Windows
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
        print(f"Je ne trouve pas le fichier {origen}. Il est en général dans Téléchargements.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("Ce fichier n'est pas celui de n8n. Téléchargez-le depuis Data tables > Clients WhatsApp > Download CSV.")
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
        paso = "lui répondre" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "voir s'il faut autre chose")
        actuales.append({"cliente": p.get("nombre") or "Sans nom", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "Sans nom")
    print(f"À ajouter : {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · Avec la date mise à jour : {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("seguimiento-copia.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ C'est fait : ils sont dans clientes-privado/seguimiento.csv et sortent demain dans le point du matin.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
