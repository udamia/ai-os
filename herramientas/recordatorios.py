"""Os seus lembretes: pagamentos, ligações e vencimentos. Saem no aviso da manhã. Quem registra é o seu assistente.

Uso (no Mac, escreva python3 no lugar de python):
    python herramientas/recordatorios.py                                   os de hoje
    python herramientas/recordatorios.py todos                             a lista completa
    python herramientas/recordatorios.py agregar "Pagar o aluguel" 2026-03-10 --repite mes --antes 2
    python herramientas/recordatorios.py agregar "Ligar para a Marta" 2026-03-12 --hora 15:00
    python herramientas/recordatorios.py hecho 3                           marca como feito o número 3 da lista

--repite: semana (toda semana), mes (todo mês) ou año (todo ano). --antes: quantos dias antes avisa (se você não disser, 1).
Ficam em clientes-privado/recordatorios.csv, que não vai para o GitHub.
Só usa o que já vem com o Python: não precisa instalar nada.
"""
import calendar
import csv
import io
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # O Windows imprime em cp1252: forçamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO = RAIZ / "clientes-privado" / "recordatorios.csv"
COLUMNAS = ["que", "fecha", "hora", "repite", "avisar_antes", "ultimo_hecho", "estado"]
CADA = {"semana": "toda semana", "mes": "todo mês", "año": "todo ano"}
REPITE = {"": "", "no": "", "semana": "semana", "semanal": "semana", "mes": "mes", "mensual": "mes", "año": "año", "ano": "año", "anual": "año"}


def fecha(texto):
    for formato in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y", "%d.%m.%Y",):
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
    except UnicodeDecodeError:  # às vezes o Excel salva na codificação do Windows
        texto = ARCHIVO.read_text(encoding="cp1252", errors="replace")
    primera = texto.splitlines()[0] if texto.strip() else ""
    separador = ";" if ";" in primera and "," not in primera else ","
    return [{c: (fila.get(c) or "").strip() for c in COLUMNAS} for fila in csv.DictReader(io.StringIO(texto, newline=""), delimiter=separador)]


def guardar(filas):
    ARCHIVO.parent.mkdir(exist_ok=True)
    with ARCHIVO.open("w", encoding="utf-8-sig", newline="") as f:  # utf-8-sig: assim o Excel mostra bem os acentos
        w = csv.DictWriter(f, COLUMNAS)
        w.writeheader()
        w.writerows(filas)


def mover(base, repite, n):
    """A repetição número n a partir da data de início. O dia 31 passa para o último dia nos meses curtos."""
    if repite == "semana":
        return base + timedelta(days=7 * n)
    meses = base.month - 1 + (n if repite == "mes" else 12 * n)
    anio, mes = base.year + meses // 12, meses % 12 + 1
    return date(anio, mes, min(base.day, calendar.monthrange(anio, mes)[1]))


def toca(fila, hoy):
    """A data que precisa ser avisada hoje, ou None."""
    base = fecha(fila["fecha"])
    if base is None or fila["estado"].lower() == "hecho" or not fila["que"]:
        return None
    antes = int(fila["avisar_antes"]) if fila["avisar_antes"].isdigit() else 1
    repite = REPITE.get(fila["repite"].lower(), "")
    if not repite:
        return base if base - timedelta(days=antes) <= hoy else None
    hecho = fecha(fila["ultimo_hecho"])
    n = 0
    while mover(base, repite, n) < hoy - timedelta(days=6):  # o da última semana continua à vista até ser marcado
        n += 1
    for cual in (mover(base, repite, n), mover(base, repite, n + 1)):
        if cual - timedelta(days=antes) <= hoy and not (hecho and hecho >= cual - timedelta(days=antes)):
            return cual
    return None


def para_hoy(hoy):
    """As linhas do aviso da manhã, primeiro as mais atrasadas. None se ainda não há lembretes."""
    if not ARCHIVO.exists():
        return None
    salida = []
    for fila in leer():
        cual = toca(fila, hoy)
        if cual is None:
            continue
        dias = (cual - hoy).days
        cuando = "hoje" if dias == 0 else "amanhã" if dias == 1 else f"dia {cual:%d/%m}" if dias > 0 else f"era dia {cual:%d/%m}"
        salida.append((cual, f"{fila['que']} · {cuando}{' às ' + fila['hora'] if fila['hora'] and dias >= 0 else ''}"))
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
        print('Escreva assim: agregar "Pagar o aluguel" 2026-03-10 --repite mes')
        return 1
    if extra.get("repite", "").lower() not in REPITE:
        print("--repite pode ser semana (semana), mes (mês) ou año (ano).")
        return 1
    if extra.get("hora") and not re.fullmatch(r"([01]?\d|2[0-3]):[0-5]\d", extra["hora"]):
        print("Escreva a hora assim: 15:00")
        return 1
    repite = REPITE[extra.get("repite", "").lower()]
    guardar(leer() + [{"que": sueltos[0], "fecha": fecha(sueltos[1]).isoformat(), "hora": extra.get("hora", ""), "repite": repite,
                       "avisar_antes": extra.get("antes", "1"), "ultimo_hecho": "", "estado": "activo"}])
    print(f"✅ Anotado: {sueltos[0]} · {fecha(sueltos[1]):%d/%m/%Y}{' · ' + CADA[repite] if repite else ''}")
    return 0


def hecho(numero):
    filas = leer()
    if not numero.isdigit() or not 1 <= int(numero) <= len(filas):
        print("Me diga o número que aparece em: python herramientas/recordatorios.py todos")
        return 1
    fila = filas[int(numero) - 1]
    fila["ultimo_hecho"] = date.today().isoformat()
    if not fila["repite"]:
        fila["estado"] = "hecho"
    guardar(filas)
    print(f"✅ Feito: {fila['que']}{' (aviso você na próxima vez)' if fila['repite'] else ''}")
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
    print("\n".join("⏰ " + x for x in hoy) if hoy else "Nenhum lembrete para hoje.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
