"""Soma ao seu acompanhamento as pessoas que escreveram para o seu WhatsApp. Quem roda é o seu assistente.

Uso (no Mac, escreva python3 no lugar de python):
    python whatsapp/traer_clientes.py <arquivo.csv>          soma em clientes-privado/seguimiento.csv
    python whatsapp/traer_clientes.py <arquivo.csv> --ver    mostra o que somaria, sem mudar nada

O arquivo sai do n8n: Data tables > Clientes do WhatsApp > ⋯ > Download CSV.
De quem já está no seu acompanhamento, renova a data e mais nada. Guarda uma cópia antes de escrever.
Só usa o que já vem com o Python: não precisa instalar nada.
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # O Windows imprime em cp1252: forçamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "clientes-privado" / "seguimiento.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"agendament": "confirmar o horário marcado", "orçament": "mandar o orçamento", "preç": "perguntar se quer o orçamento"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # às vezes o Excel salva na codificação do Windows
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
        print(f"Não encontro o arquivo {origen}. Costuma ficar em Downloads.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("Esse arquivo não é o do n8n. Baixe em Data tables > Clientes do WhatsApp > Download CSV.")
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
        paso = "responder a mensagem" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "ver se precisa de mais alguma coisa")
        actuales.append({"cliente": p.get("nombre") or "Sem nome", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "Sem nome")
    print(f"Para somar: {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · Com data renovada: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("seguimiento-copia.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ Pronto: estão em clientes-privado/seguimiento.csv e amanhã saem no aviso.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
