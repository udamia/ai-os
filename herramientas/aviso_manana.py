"""A reggeli összefoglaló: mi jár le, kinek kell írni, és milyen feladatok vannak a héten.

Használat (Macen python helyett python3-at írj):
    python herramientas/aviso_manana.py                 megmutatja az összefoglalót, és elmenti ide: trabajos/manana-<dátum>.md
    python herramientas/aviso_manana.py --telegram      ezen felül rövid összegzést küld (csak darabszámokat) a Telegramodra
    python herramientas/aviso_manana.py --telegram --con-nombres   az összegzés nevekkel (a te Telegramodban marad)
    python herramientas/aviso_manana.py --fecha 2026-03-15        úgy számol, mintha ma ez a nap lenne

Három fájlt olvas a clientes-privado/ mappából (ami nem kerül fel a GitHubra):
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      (estado: pendiente | pagado | cancelado)
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado: abierto | cerrado)
    tareas.md         sorok így: „- [ ] szöveg · vence ÉÉÉÉ-HH-NN” (a dátum nem kötelező)
Az oszlopnevek, az estado értékei (pendiente = nyitott, pagado = kifizetve, cancelado = törölve,
abierto = nyitott, cerrado = lezárva) és a „vence” (= határidő) szó maradjon így: a program ezeket keresi.
A dátum lehet így is: 2026. 03. 15. vagy 2026.03.15.
Az üres sablonok a plantillas/ mappában vannak. Ha egy fájl hiányzik, szól, és megy tovább a többivel.
Ha az Excel pontosvesszővel menti a CSV-t, azt is ugyanúgy elolvassa.
Csak olvas. Az ügyfeleknek semmit sem küld. Csak azt használja, ami a Pythonban benne van: semmit sem kell telepíteni.
"""
import csv
import io
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # A Windows cp1250/cp1252 kódolással ír ki, és elakad az emojikon: UTF-8-at kérünk.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
PIE = "Írd be: /ver-opciones, és meglátod, mi mindent adhatsz még hozzá."
DIAS = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap"]


def fecha(texto):
    """Elfogadja: ÉÉÉÉ-HH-NN, NN/HH/ÉÉÉÉ vagy ÉÉÉÉ. HH. NN. Ha nem érti a dátumot, None-t ad vissza."""
    texto = (texto or "").strip()
    for formato in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            pass
    szokoz_nelkul = texto.replace(" ", "")
    for formato in ("%Y.%m.%d.", "%Y.%m.%d", "%d.%m.%Y"):
        try:
            return datetime.strptime(szokoz_nelkul, formato).date()
        except ValueError:
            pass
    return None


def dny(n):
    """A szám után a magyarban mindig egyes szám áll."""
    return "napja"


def kratke(d):
    return f"{d.month}. {d.day}."


def leer_csv(nombre):
    ruta = PRIVADO / nombre
    if not ruta.exists():
        return None
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Az Excel Windowson cp1250 kódolással menti a sima CSV-t (ő, ű)
        texto = ruta.read_text(encoding="cp1250", errors="replace")
    fejlec = texto.splitlines()[0] if texto.strip() else ""
    # Az Excel nálunk pontosvesszővel választja el az oszlopokat: ha a fejlécben az van, azt használjuk.
    elvalaszto = ";" if ";" in fejlec and "," not in fejlec else ","
    filas = list(csv.DictReader(io.StringIO(texto, newline=""), delimiter=elvalaszto))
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
            pronto.append(linea + " · [nincs dátum]")
        elif v < hoy:
            n = (hoy - v).days
            vencidos.append(f"{linea} · lejárt: {kratke(v)} ({n} {dny(n)})")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · {'ma' if v == hoy else 'holnap'} jár le")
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
            cuando = "nincs dátum" if p is None else ("ma" if p == hoy else f"{kratke(p)} óta")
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
        mv = re.search(r"vence\s+(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{2,4}|\d{4}\.\s?\d{1,2}\.\s?\d{1,2}\.?|\d{1,2}\.\s?\d{1,2}\.\s?\d{2,4})", texto)
        v = fecha(mv.group(1)) if mv else None
        if v is None:
            salida.append(texto)
        elif v < hoy:
            salida.append(f"{texto} · LEJÁRT")
        elif v <= limite:
            salida.append(texto)
    return salida


def recordatorios(hoy):
    """Amiket a /configurar-recordatorios paranccsal vittél fel. Ha nem használsz emlékeztetőket, az összefoglaló ugyanúgy elkészül."""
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
    primero += [f"Beszedni: {x}" for x in vencidos[:2]]
    primero += [f"Írni: {x}" for x in s[:2]]
    primero += [f"Elintézni: {x}" for x in t if "LEJÁRT" in x][:1]
    primero = primero[:3] or ["A mappában nincs semmi sürgős. Jó nap arra, hogy haladj a fontos dolgaiddal."]

    lineas = [f"☀️ Ma, {hoy.year}. {hoy.month}. {hoy.day}., {DIAS[hoy.weekday()]}", "", "Először ezek:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Beérkező fizetések: {len(vencidos)} lejárt · {len(pronto)} jár le ma vagy holnap",
               f"📞 Utánkövetés: {len(s)} mára", f"☐ Feladatok: {len(t)} nyitott ezen a héten",
               "📧 E-mailek és 📅 naptár: az asszisztensed adja hozzá, ha össze van kapcsolva (Skill manana, 2. lépés)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Emlékeztetők: {len(r)} mára")
    if faltan:
        lineas += ["", "Hiányzik: " + ", ".join(faltan) + " a clientes-privado/ mappából (másold át a sablont a plantillas/ mappából)."]
    if vencidos or pronto:
        lineas += ["", "Beérkező fizetések:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Utánkövetés:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Feladatok:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Emlékeztetők:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {DIAS[hoy.weekday()].capitalize()}, {kratke(hoy)}: {len(vencidos)} lejárt fizetés, {len(pronto)} jár le ma vagy holnap, "
               f"{len(s)} utánkövetés, {len(t)} feladat. Részletek: trabajos/manana-{hoy.isoformat()}.md")
    return "\n".join(lineas), resumen, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda", "sugo", "súgó") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--fecha" in args:
        i = args.index("--fecha")
        hoy = fecha(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("A --fecha után így írd a dátumot: ÉÉÉÉ-HH-NN.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nElmentve ide: {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nElőször ezek:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
