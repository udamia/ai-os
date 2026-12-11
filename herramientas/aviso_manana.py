"""L'alerte du matin : ce qui arrive à échéance, à qui vous devez écrire et quelles tâches il y a cette semaine.

Utilisation (sur Mac, tapez python3 au lieu de python) :
    python herramientas/aviso_manana.py                 affiche l'alerte et l'enregistre dans trabajos/manana-<fecha>.md
    python herramientas/aviso_manana.py --telegram      envoie aussi un court résumé (seulement les chiffres) sur votre Telegram
    python herramientas/aviso_manana.py --telegram --con-nombres   le résumé avec les noms (il reste dans votre Telegram)
    python herramientas/aviso_manana.py --fecha 2026-03-15        calcule comme si aujourd'hui était cette date

Il lit trois fichiers de clientes-privado/ (qui n'est pas envoyé sur GitHub) :
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      (estado : pendiente | pagado | cancelado)
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado : abierto | cerrado)
    tareas.md         lignes « - [ ] texte · vence AAAA-MM-JJ » (la date est facultative)
Les noms des colonnes, les valeurs de estado (pendiente = en attente, pagado = payé, cancelado = annulé,
abierto = ouvert, cerrado = clos) et le mot « vence » (= échéance) restent tels quels : le programme les lit.
Il accepte aussi les CSV enregistrés par Excel en français (séparés par des points-virgules, en ANSI).
Les modèles vides sont dans plantillas/. S'il manque un fichier, il le dit et continue avec les autres.
Il ne fait que lire. Il n'envoie rien aux clients. Il n'utilise que ce qui est fourni avec Python : rien à installer.
"""
import csv
import io
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows affiche en cp1252 et bloque sur les émojis : on force l'UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
PIE = "Tapez /ver-opciones pour voir tout ce que vous pouvez ajouter."
DIAS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def fecha(texto):
    """Accepte AAAA-MM-JJ ou JJ/MM/AAAA. Renvoie None s'il ne comprend pas."""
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
    except UnicodeDecodeError:  # Excel en français enregistre souvent en ANSI (cp1252).
        texto = ruta.read_text(encoding="cp1252")
    premiere = texto.splitlines()[0] if texto else ""
    separateur = ";" if premiere.count(";") > premiere.count(",") else ","  # Excel en français sépare par « ; ».
    filas = list(csv.DictReader(io.StringIO(texto, newline=""), delimiter=separateur))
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
            pronto.append(linea + " · [sans date]")
        elif v < hoy:
            vencidos.append(f"{linea} · échu le {v.strftime('%d/%m')} (depuis {(hoy - v).days} jours)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · échéance {'aujourd’hui' if v == hoy else 'demain'}")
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
            cuando = "sans date" if p is None else ("aujourd’hui" if p == hoy else f"depuis le {p.strftime('%d/%m')}")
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
            salida.append(f"{texto} · EN RETARD")
        elif v <= limite:
            salida.append(texto)
    return salida


def recordatorios(hoy):
    """Ceux que vous avez enregistrés avec /configurar-recordatorios. Si vous n'utilisez pas les rappels, le point du matin sort pareil."""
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
    primero += [f"Encaisser : {x}" for x in vencidos[:2]]
    primero += [f"Écrire à : {x}" for x in s[:2]]
    primero += [f"Faire : {x}" for x in t if "EN RETARD" in x][:1]
    primero = primero[:3] or ["Rien d’urgent dans le dossier. Une bonne journée pour avancer sur vos priorités."]

    jour = DIAS[hoy.weekday()]
    lineas = [f"☀️ Aujourd’hui, {jour} {hoy.strftime('%d/%m/%Y')}", "", "En premier :"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Encaissements : {len(vencidos)} en retard · {len(pronto)} à échéance aujourd’hui ou demain",
               f"📞 Suivis : {len(s)} pour aujourd’hui", f"☐ Tâches : {len(t)} ouvertes cette semaine",
               "📧 E-mails et 📅 agenda : votre assistant les ajoute si vous avez le connecteur (Skill manana, étape 2)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Rappels : {len(r)} pour aujourd'hui")
    if faltan:
        lineas += ["", "Il manque : " + ", ".join(faltan) + " dans clientes-privado/ (copiez le modèle depuis plantillas/)."]
    if vencidos or pronto:
        lineas += ["", "Encaissements :"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Suivis :"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Tâches :"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Rappels :"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {jour.capitalize()} {hoy.strftime('%d/%m')} : {len(vencidos)} encaissements en retard, "
               f"{len(pronto)} à échéance aujourd’hui ou demain, {len(s)} suivis, {len(t)} tâches. "
               f"Détail dans trabajos/manana-{hoy.isoformat()}.md")
    return "\n".join(lineas), resumen, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda", "aide") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--fecha" in args:
        i = args.index("--fecha")
        hoy = fecha(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("Écrivez la date au format AAAA-MM-JJ après --fecha.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nEnregistré dans {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nEn premier :\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
