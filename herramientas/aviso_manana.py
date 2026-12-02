"""Der Morgenhinweis: was fällig ist, wem Sie schreiben müssen und welche Aufgaben diese Woche anstehen.

Aufruf (auf dem Mac python3 statt python tippen):
    python herramientas/aviso_manana.py                 zeigt den Hinweis und speichert ihn in trabajos/manana-<fecha>.md
    python herramientas/aviso_manana.py --telegram      sendet zusätzlich eine kurze Zusammenfassung (nur Zahlen) an Ihr Telegram
    python herramientas/aviso_manana.py --telegram --con-nombres   die Zusammenfassung mit den Namen (sie bleibt in Ihrem Telegram)
    python herramientas/aviso_manana.py --fecha 2026-03-15        rechnet, als wäre heute dieses Datum

Es liest drei Dateien aus clientes-privado/ (das nicht zu GitHub hochgeladen wird):
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      (estado: pendiente | pagado | cancelado)
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado: abierto | cerrado)
    tareas.md         Zeilen «- [ ] Text · vence JJJJ-MM-TT» (das Datum ist freiwillig)
Die Spaltennamen und die Werte von estado (pendiente = offen, pagado = bezahlt, cancelado = storniert,
abierto = offen, cerrado = erledigt) und das Wort «vence» (= fällig am) bleiben, wie sie sind: Das Programm liest sie.
Die leeren Vorlagen liegen in plantillas/. Wenn eine Datei fehlt, sagt es das und macht mit den anderen weiter.
Es liest nur. Es sendet nichts an Kunden. Es nutzt nur, was bei Python dabei ist: Sie müssen nichts installieren.
"""
import csv
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows gibt in cp1252 aus und hängt bei Emojis: Wir erzwingen UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
DIAS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def fecha(texto):
    """Akzeptiert JJJJ-MM-TT, TT.MM.JJJJ oder TT/MM/JJJJ. Gibt None zurück, wenn es das Datum nicht versteht."""
    texto = (texto or "").strip()
    for formato in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%d/%m/%y"):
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
            pronto.append(linea + " · [ohne Datum]")
        elif v < hoy:
            vencidos.append(f"{linea} · war fällig am {v.strftime('%d.%m.')} ({(hoy - v).days} Tage)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · fällig {'heute' if v == hoy else 'morgen'}")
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
            cuando = "ohne Datum" if p is None else ("heute" if p == hoy else f"seit {p.strftime('%d.%m.')}")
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
            salida.append(f"{texto} · ÜBERFÄLLIG")
        elif v <= limite:
            salida.append(texto)
    return salida


def armar(hoy):
    c = cobros(hoy)
    s = seguimientos(hoy)
    t = tareas(hoy)
    faltan = [n for n, x in (("cobros.csv", c), ("seguimiento.csv", s), ("tareas.md", t)) if x is None]
    vencidos, pronto = c if c else ([], [])
    s = s or []
    t = t or []

    primero = []
    primero += [f"Kassieren: {x}" for x in vencidos[:2]]
    primero += [f"Schreiben an: {x}" for x in s[:2]]
    primero += [f"Erledigen: {x}" for x in t if "ÜBERFÄLLIG" in x][:1]
    primero = primero[:3] or ["Nichts Dringendes im Ordner. Ein guter Tag, um bei Ihren Prioritäten voranzukommen."]

    lineas = [f"☀️ Heute, {DIAS[hoy.weekday()]} {hoy.strftime('%d.%m.%Y')}", "", "Zuerst das hier:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Zahlungen: {len(vencidos)} überfällig · {len(pronto)} heute oder morgen fällig",
               f"📞 Nachfassen: {len(s)} für heute", f"☐ Aufgaben: {len(t)} offen diese Woche",
               "📧 E-Mails und 📅 Kalender: Ihr Assistent ergänzt sie, wenn Sie den Konnektor haben (Skill manana, Schritt 2)"]
    if faltan:
        lineas += ["", "Fehlt: " + ", ".join(faltan) + " in clientes-privado/ (kopieren Sie die Vorlage aus plantillas/)."]
    if vencidos or pronto:
        lineas += ["", "Zahlungen:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Nachfassen:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Aufgaben:"] + [f"- ☐ {x}" for x in t]
    resumen = (f"☀️ {DIAS[hoy.weekday()]} {hoy.strftime('%d.%m.')}: {len(vencidos)} überfällige Zahlungen, {len(pronto)} heute oder morgen fällig, "
               f"{len(s)}-mal nachfassen, {len(t)} Aufgaben. Details in trabajos/manana-{hoy.isoformat()}.md")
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
            print("Schreiben Sie das Datum nach --fecha als JJJJ-MM-TT.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nGespeichert in {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nZuerst das hier:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
