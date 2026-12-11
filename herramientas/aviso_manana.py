"""El aviso de la mañana: qué vence, a quién hay que escribirle y qué tareas hay esta semana.

Uso (en Mac, escribí python3 en lugar de python):
    python herramientas/aviso_manana.py                 muestra el aviso y lo guarda en trabajos/manana-<fecha>.md
    python herramientas/aviso_manana.py --telegram      además manda un resumen corto (solo conteos) a tu Telegram
    python herramientas/aviso_manana.py --telegram --con-nombres   el resumen con los nombres (queda en tu Telegram)
    python herramientas/aviso_manana.py --fecha 2026-03-15        calcula como si hoy fuera esa fecha

Lee tres archivos de clientes-privado/ (que no se sube a GitHub):
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      (estado: pendiente | pagado | cancelado)
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado: abierto | cerrado)
    tareas.md         líneas «- [ ] texto · vence AAAA-MM-DD» (la fecha es opcional)
Las plantillas vacías están en plantillas/. Si falta un archivo, lo dice y sigue con los demás.
Solo lee. No manda nada a clientes. Solo usa lo que trae Python: no hay que instalar nada.
"""
import csv
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows imprime en cp1252 y se traba con los emojis: forzamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
PIE = "Escribí /ver-opciones para ver todo lo que podés sumar."
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def fecha(texto):
    """Acepta AAAA-MM-DD o DD/MM/AAAA. Devuelve None si no se entiende."""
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
            pronto.append(linea + " · [sin fecha]")
        elif v < hoy:
            vencidos.append(f"{linea} · venció el {v.strftime('%d/%m')} ({(hoy - v).days} días)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · vence {'hoy' if v == hoy else 'mañana'}")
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
            cuando = "sin fecha" if p is None else ("hoy" if p == hoy else f"desde el {p.strftime('%d/%m')}")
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
    """Los que cargaste con /configurar-recordatorios. Si no usás recordatorios, el aviso sale igual."""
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
    primero += [f"Escribir: {x}" for x in s[:2]]
    primero += [f"Hacer: {x}" for x in t if "ATRASADA" in x][:1]
    primero = primero[:3] or ["Nada urgente en la carpeta. Buen día para avanzar con las prioridades."]

    lineas = [f"☀️ Hoy, {DIAS[hoy.weekday()]} {hoy.strftime('%d/%m/%Y')}", "", "Lo primero:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Cobros: {len(vencidos)} vencidos · {len(pronto)} vencen hoy o mañana",
               f"📞 Seguimientos: {len(s)} para hoy", f"☐ Tareas: {len(t)} abiertas esta semana",
               "📧 Correos y 📅 agenda: los suma tu asistente si tenés el conector (Skill manana, Paso 2)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Recordatorios: {len(r)} para hoy")
    if faltan:
        lineas += ["", "Falta: " + ", ".join(faltan) + " en clientes-privado/ (copiá la plantilla de plantillas/)."]
    if vencidos or pronto:
        lineas += ["", "Cobros:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Seguimientos:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Tareas:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Recordatorios:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {DIAS[hoy.weekday()]} {hoy.strftime('%d/%m')}: {len(vencidos)} cobros vencidos, {len(pronto)} vencen hoy o mañana, "
               f"{len(s)} seguimientos, {len(t)} tareas{f', {len(r)} recordatorios' if r else ''}. Detalle en trabajos/manana-{hoy.isoformat()}.md")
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
            print("Escribí la fecha como AAAA-MM-DD después de --fecha.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nGuardado en {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nLo primero:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
