"""O aviso da manhã: o que vence, para quem você precisa escrever e que tarefas tem esta semana.

Uso (no Mac, escreva python3 em vez de python):
    python herramientas/aviso_manana.py                 mostra o aviso e salva em trabajos/manana-<fecha>.md
    python herramientas/aviso_manana.py --telegram      também envia um resumo curto (só os números) para o seu Telegram
    python herramientas/aviso_manana.py --telegram --con-nombres   o resumo com os nomes (fica no seu Telegram)
    python herramientas/aviso_manana.py --fecha 2026-03-15        calcula como se hoje fosse essa data

Lê três arquivos de clientes-privado/ (que não sobe para o GitHub):
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      (estado: pendiente | pagado | cancelado)
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado: abierto | cerrado)
    tareas.md         linhas «- [ ] texto · vence AAAA-MM-DD» (a data é opcional)
Os nomes das colunas e os valores de estado (pendiente = a receber, pagado = pago, cancelado = cancelado,
abierto = aberto, cerrado = fechado) e a palavra «vence» ficam como estão: o programa lê assim.
Os modelos vazios estão em plantillas/. Se faltar um arquivo, ele avisa e continua com os outros.
Se o Excel salvar o CSV com ponto e vírgula (como acontece no Brasil), ele lê do mesmo jeito.
Só lê. Não envia nada para clientes. Só usa o que vem com o Python: você não precisa instalar nada.
"""
import csv
import io
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # O Windows imprime em cp1252 e trava nos emojis: forçamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
PIE = "Escreva /ver-opciones para ver tudo o que você pode somar."
DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]


def fecha(texto):
    """Aceita AAAA-MM-DD ou DD/MM/AAAA. Devolve None se não entender."""
    texto = (texto or "").strip()
    for formato in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            pass
    return None


def leer_csv(nombre):
    ruta = PRIVADO / nombre
    if not ruta.exists():
        return None
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # O Excel no Windows salva o «CSV» comum em cp1252 (letras com acento)
        texto = ruta.read_text(encoding="cp1252")
    cabecalho = texto.splitlines()[0] if texto.strip() else ""
    # O Excel em português separa as colunas com ponto e vírgula: se o cabeçalho tiver e não tiver vírgulas, usa esse.
    separador = ";" if ";" in cabecalho and "," not in cabecalho else ","
    filas = list(csv.DictReader(io.StringIO(texto, newline=""), delimiter=separador))
    return [{(k or "").strip().lower(): (v or "").strip() for k, v in fila.items()} for fila in filas]


def cobros(hoy):
    filas = leer_csv("cobros.csv")
    if filas is None:
        return None
    vencidos, pronto = [], []
    for f in filas:
        if f.get("estado", "pendiente").lower() != "pendiente":
            continue
        if not f.get("cliente") and not f.get("concepto"):
            continue
        v = fecha(f.get("vence"))
        linea = f"{f.get('cliente', '?')} · {f.get('concepto', '')} · {f.get('monto', '?')} {f.get('moneda', '')}".strip()
        if v is None:
            pronto.append(linea + " · [sem data]")
        elif v < hoy:
            vencidos.append(f"{linea} · venceu em {v.strftime('%d/%m')} ({(hoy - v).days} dias)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · vence {'hoje' if v == hoy else 'amanhã'}")
    vencidos.sort()
    return vencidos, pronto


def seguimientos(hoy):
    filas = leer_csv("seguimiento.csv")
    if filas is None:
        return None
    salida = []
    for f in filas:
        if f.get("estado", "abierto").lower() != "abierto" or not f.get("cliente"):
            continue
        p = fecha(f.get("fecha_proximo"))
        if p is None or p <= hoy:
            cuando = "sem data" if p is None else ("hoje" if p == hoy else f"desde {p.strftime('%d/%m')}")
            salida.append(f"{f['cliente']} · {f.get('proximo_paso', '?')} · {cuando}")
    return salida


def tareas(hoy):
    ruta = PRIVADO / "tareas.md"
    if not ruta.exists():
        return None
    salida = []
    limite = hoy + timedelta(days=7)
    for linea in ruta.read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"\s*-\s*\[ \]\s*(.+)", linea)
        if not m:
            continue
        texto = m.group(1).strip()
        mv = re.search(r"vence\s+(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{2,4})", texto)
        v = fecha(mv.group(1)) if mv else None
        if v is None:
            salida.append(texto)
        elif v < hoy:
            salida.append(f"{texto} · ATRASADA")
        elif v <= limite:
            salida.append(texto)
    return salida


def recordatorios(hoy):
    """Os que você registrou com /configurar-recordatorios. Se você não usa lembretes, o aviso sai igual."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import recordatorios as r
        return r.para_hoy(hoy)
    except ImportError:
        return None


def armar(hoy):
    c = cobros(hoy)
    s = seguimientos(hoy)
    t = tareas(hoy)
    faltan = [n for n, x in (("cobros.csv", c), ("seguimiento.csv", s), ("tareas.md", t)) if x is None]
    vencidos, pronto = c if c else ([], [])
    s = s or []
    t = t or []

    primero = []
    primero += [f"Cobrar: {x}" for x in vencidos[:2]]
    primero += [f"Escrever para: {x}" for x in s[:2]]
    primero += [f"Fazer: {x}" for x in t if "ATRASADA" in x][:1]
    primero = primero[:3] or ["Nada urgente na pasta. Um bom dia para avançar nas suas prioridades."]

    lineas = [f"☀️ Hoje, {DIAS[hoy.weekday()]}, {hoy.strftime('%d/%m/%Y')}", "", "Primeiro o mais importante:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Cobranças vencidas: {len(vencidos)} · vencem hoje ou amanhã: {len(pronto)}",
               f"📞 Acompanhamentos para hoje: {len(s)}", f"☐ Tarefas abertas esta semana: {len(t)}",
               "📧 E-mails e 📅 agenda: o seu assistente acrescenta se você tiver o conector (Skill manana, Passo 2)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Lembretes: {len(r)} para hoje")
    if faltan:
        lineas += ["", "Falta: " + ", ".join(faltan) + " em clientes-privado/ (copie o modelo de plantillas/)."]
    if vencidos or pronto:
        lineas += ["", "Cobranças:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Acompanhamentos:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Tarefas:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Lembretes:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {DIAS[hoy.weekday()].capitalize()}, {hoy.strftime('%d/%m')}: cobranças vencidas {len(vencidos)}, vencem hoje ou amanhã {len(pronto)}, "
               f"acompanhamentos {len(s)}, tarefas {len(t)}. Detalhes em trabajos/manana-{hoy.isoformat()}.md")
    return "\n".join(lineas), resumen, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda", "ajuda") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--fecha" in args:
        i = args.index("--fecha")
        hoy = fecha(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("Escreva a data como AAAA-MM-DD depois de --fecha.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nSalvo em {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nPrimeiro o mais importante:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
