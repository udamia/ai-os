"""Сутрешното известие: какво изтича, на кого трябва да се пише и какви задачи има тази седмица.

Употреба (на Mac пишете python3 вместо python):
    python herramientas/aviso_manana.py                 показва известието и го записва в trabajos/manana-<дата>.md
    python herramientas/aviso_manana.py --telegram      освен това праща кратко обобщение (само бройки) във вашия Telegram
    python herramientas/aviso_manana.py --telegram --con-nombres   обобщението с имената (остава във вашия Telegram)
    python herramientas/aviso_manana.py --fecha 2026-03-15        смята така, сякаш днес е тази дата

Чете три файла от clientes-privado/ (която не се качва в GitHub):
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      (estado: pendiente | pagado | cancelado)
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado: abierto | cerrado)
    tareas.md         редове „- [ ] текст · vence ГГГГ-ММ-ДД“ (датата не е задължителна)
Празните шаблони са в plantillas/. Ако липсва файл, казва го и продължава с другите.
Само чете. Не праща нищо на клиенти. Ползва само това, което идва с Python: не е нужно да инсталирате нищо.
"""
import csv
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows пише в cp1252 и засича с емоджитата: налагаме UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
PIE = "Напишете /ver-opciones, за да видите всичко, което можете да добавите."
DIAS = ["понеделник", "вторник", "сряда", "четвъртък", "петък", "събота", "неделя"]


def fecha(texto):
    """Приема ГГГГ-ММ-ДД или ДД/ММ/ГГГГ. Връща None, ако не се разбира."""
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
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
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
            pronto.append(linea + " · [без дата]")
        elif v < hoy:
            vencidos.append(f"{linea} · изтече на {v.strftime('%d.%m')} (преди {(hoy - v).days} дни)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · изтича {'днес' if v == hoy else 'утре'}")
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
            cuando = "без дата" if p is None else ("днес" if p == hoy else f"от {p.strftime('%d.%m')}")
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
            salida.append(f"{texto} · ЗАКЪСНЯЛА")
        elif v <= limite:
            salida.append(texto)
    return salida


def recordatorios(hoy):
    """Тези, които сте въвели с /configurar-recordatorios. Ако не ползвате напомняния, известието излиза същото."""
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
    primero += [f"Да се събере: {x}" for x in vencidos[:2]]
    primero += [f"Да се пише на: {x}" for x in s[:2]]
    primero += [f"Да се направи: {x}" for x in t if "ЗАКЪСНЯЛА" in x][:1]
    primero = primero[:3] or ["Нищо спешно в папката. Хубав ден да напреднете с приоритетите."]

    lineas = [f"☀️ Днес, {DIAS[hoy.weekday()]} {hoy.strftime('%d.%m.%Y')}", "", "Първо това:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Плащания: {len(vencidos)} просрочени · {len(pronto)} с падеж днес или утре",
               f"📞 Проследяване: {len(s)} за днес", f"☐ Задачи: {len(t)} отворени тази седмица",
               "📧 Имейли и 📅 календар: добавя ги асистентът ви, ако имате конектора (Skill manana, Стъпка 2)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Напомняния: {len(r)} за днес")
    if faltan:
        lineas += ["", "Липсва: " + ", ".join(faltan) + " в clientes-privado/ (копирайте шаблона от plantillas/)."]
    if vencidos or pronto:
        lineas += ["", "Плащания:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Проследявания:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Задачи:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Напомняния:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {DIAS[hoy.weekday()]} {hoy.strftime('%d.%m')}: просрочени плащания {len(vencidos)}, с падеж днес или утре {len(pronto)}, "
               f"проследявания {len(s)}, задачи {len(t)}{f', напомняния {len(r)}' if r else ''}. Подробности в trabajos/manana-{hoy.isoformat()}.md")
    return "\n".join(lineas), resumen, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--fecha" in args:
        i = args.index("--fecha")
        hoy = fecha(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("Напишете датата като ГГГГ-ММ-ДД след --fecha.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nЗаписано в {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nПърво това:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
