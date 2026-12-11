"""Ranní upozornění: co vám propadá, komu máte napsat a jaké úkoly jsou tento týden.

Použití (na Macu pište python3 místo python):
    python herramientas/aviso_manana.py                 ukáže upozornění a uloží ho do trabajos/manana-<fecha>.md
    python herramientas/aviso_manana.py --telegram      pošle navíc krátké shrnutí (jen počty) na váš Telegram
    python herramientas/aviso_manana.py --telegram --con-nombres   shrnutí i se jmény (zůstane ve vašem Telegramu)
    python herramientas/aviso_manana.py --fecha 2026-03-15        počítá, jako by dnes bylo toto datum

Čte tři soubory z clientes-privado/ (která se nenahrává na GitHub):
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      (estado: pendiente | pagado | cancelado)
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado: abierto | cerrado)
    tareas.md         řádky „- [ ] text · vence RRRR-MM-DD“ (datum je nepovinné)
Názvy sloupců a hodnoty estado (pendiente = nezaplaceno, pagado = zaplaceno, cancelado = zrušeno,
abierto = otevřeno, cerrado = uzavřeno) a slovo „vence“ (= splatné) zůstávají tak, jak jsou: program je čte.
Datum může být i česky: 15. 3. 2026 nebo 15.3.2026.
Prázdné šablony jsou v plantillas/. Když nějaký soubor chybí, řekne to a pokračuje s ostatními.
Když Excel uloží CSV se středníky (jak se to v Česku stává), přečte ho stejně.
Jen čte. Zákazníkům nic neposílá. Používá jen to, co je součástí Pythonu: nemusíte nic instalovat.
"""
import csv
import io
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows tiskne v cp1250/cp1252 a zasekne se na emoji: vynutíme UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
PIE = "Napište /ver-opciones a uvidíte všechno, co můžete přidat."
DIAS = ["pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota", "neděle"]


def fecha(texto):
    """Přijme RRRR-MM-DD, DD/MM/RRRR nebo DD. MM. RRRR. Když datu nerozumí, vrátí None."""
    texto = (texto or "").strip()
    for formato in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            pass
    bez_mezer = texto.replace(" ", "")
    for formato in ("%d.%m.%Y", "%d.%m.%y"):
        try:
            return datetime.strptime(bez_mezer, formato).date()
        except ValueError:
            pass
    return None


def dny(n):
    """1 den, 2 až 4 dny, 5 a víc dní."""
    return "den" if n == 1 else ("dny" if 2 <= n <= 4 else "dní")


def kratke(d):
    return f"{d.day}. {d.month}."


def leer_csv(nombre):
    ruta = PRIVADO / nombre
    if not ruta.exists():
        return None
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Excel ve Windows ukládá běžné „CSV“ v cp1250 (česká písmena)
        texto = ruta.read_text(encoding="cp1250", errors="replace")
    hlavicka = texto.splitlines()[0] if texto.strip() else ""
    # Český Excel odděluje sloupce středníkem: když ho hlavička má a nemá čárky, použije se středník.
    oddelovac = ";" if ";" in hlavicka and "," not in hlavicka else ","
    filas = list(csv.DictReader(io.StringIO(texto, newline=""), delimiter=oddelovac))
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
            pronto.append(linea + " · [bez data]")
        elif v < hoy:
            n = (hoy - v).days
            vencidos.append(f"{linea} · splatné {kratke(v)} ({n} {dny(n)} po splatnosti)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · splatné {'dnes' if v == hoy else 'zítra'}")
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
            cuando = "bez data" if p is None else ("dnes" if p == hoy else f"od {kratke(p)}")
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
        mv = re.search(r"vence\s+(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{2,4}|\d{1,2}\.\s?\d{1,2}\.\s?\d{2,4})", texto)
        v = fecha(mv.group(1)) if mv else None
        if v is None:
            salida.append(texto)
        elif v < hoy:
            salida.append(f"{texto} · PO TERMÍNU")
        elif v <= limite:
            salida.append(texto)
    return salida


def recordatorios(hoy):
    """Ty, které jste zapsali přes /configurar-recordatorios. Když připomínky nepoužíváte, upozornění vyjde stejně."""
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
    primero += [f"Vybrat: {x}" for x in vencidos[:2]]
    primero += [f"Napsat: {x}" for x in s[:2]]
    primero += [f"Udělat: {x}" for x in t if "PO TERMÍNU" in x][:1]
    primero = primero[:3] or ["Ve složce není nic naléhavého. Dobrý den na to, abyste se posunuli se svými prioritami."]

    lineas = [f"☀️ Dnes, {DIAS[hoy.weekday()]} {hoy.day}. {hoy.month}. {hoy.year}", "", "Nejdřív tohle:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Platby: {len(vencidos)} po splatnosti · {len(pronto)} splatné dnes nebo zítra",
               f"📞 Sledování zákazníků: {len(s)} na dnešek", f"☐ Úkoly: {len(t)} otevřené tento týden",
               "📧 E-maily a 📅 kalendář: doplní je váš asistent, pokud máte konektor (Skill manana, krok 2)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Připomínky: {len(r)} na dnešek")
    if faltan:
        lineas += ["", "Chybí: " + ", ".join(faltan) + " v clientes-privado/ (zkopírujte šablonu z plantillas/)."]
    if vencidos or pronto:
        lineas += ["", "Platby:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Sledování zákazníků:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Úkoly:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Připomínky:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {DIAS[hoy.weekday()].capitalize()} {kratke(hoy)}: {len(vencidos)} plateb po splatnosti, {len(pronto)} splatných dnes nebo zítra, "
               f"{len(s)} zákazníků ke sledování, {len(t)} úkolů. Podrobnosti v trabajos/manana-{hoy.isoformat()}.md")
    return "\n".join(lineas), resumen, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda", "napoveda", "nápověda") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--fecha" in args:
        i = args.index("--fecha")
        hoy = fecha(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("Za --fecha napište datum ve tvaru RRRR-MM-DD.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nUloženo do {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nNejdřív tohle:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
