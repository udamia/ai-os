"""L'avviso del mattino: cosa scade, a chi devi scrivere e quali attività ci sono questa settimana.

Uso (su Mac, scrivi python3 invece di python):
    python herramientas/aviso_manana.py                 mostra l'avviso e lo salva in trabajos/manana-<fecha>.md
    python herramientas/aviso_manana.py --telegram      manda anche un riassunto breve (solo i numeri) al tuo Telegram
    python herramientas/aviso_manana.py --telegram --con-nombres   il riassunto con i nomi (resta nel tuo Telegram)
    python herramientas/aviso_manana.py --fecha 2026-03-15        calcola come se oggi fosse quella data

Legge tre file da clientes-privado/ (che non si carica su GitHub):
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      (estado: pendiente | pagado | cancelado)
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado: abierto | cerrado)
    tareas.md         righe «- [ ] testo · vence AAAA-MM-GG» (la data è facoltativa)
I nomi delle colonne e i valori di estado (pendiente = da pagare, pagado = pagato, cancelado = annullato,
abierto = aperto, cerrado = chiuso) e la parola «vence» (= scade) restano come sono: il programma li legge.
I modelli vuoti sono in plantillas/. Se manca un file, lo dice e continua con gli altri.
Se Excel salva il CSV con il punto e virgola (come succede in Italia), lo legge lo stesso.
Legge e basta. Non manda niente ai clienti. Usa solo quello che viene con Python: non devi installare niente.
"""
import csv
import io
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows stampa in cp1252 e si blocca sulle emoji: forziamo UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
PIE = "Scrivi /ver-opciones per vedere tutto quello che puoi aggiungere."
DIAS = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]


def fecha(texto):
    """Accetta AAAA-MM-GG o GG/MM/AAAA. Restituisce None se non la capisce."""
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
    except UnicodeDecodeError:  # Excel su Windows salva il «CSV» normale in cp1252 (lettere accentate)
        texto = ruta.read_text(encoding="cp1252")
    intestazione = texto.splitlines()[0] if texto.strip() else ""
    # L'Excel italiano separa le colonne con il punto e virgola: se l'intestazione ce l'ha e non ha virgole, si usa quello.
    separatore = ";" if ";" in intestazione and "," not in intestazione else ","
    filas = list(csv.DictReader(io.StringIO(texto, newline=""), delimiter=separatore))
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
            pronto.append(linea + " · [senza data]")
        elif v < hoy:
            vencidos.append(f"{linea} · scaduto il {v.strftime('%d/%m')} ({(hoy - v).days} giorni)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · scade {'oggi' if v == hoy else 'domani'}")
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
            cuando = "senza data" if p is None else ("oggi" if p == hoy else f"dal {p.strftime('%d/%m')}")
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
            salida.append(f"{texto} · IN RITARDO")
        elif v <= limite:
            salida.append(texto)
    return salida


def recordatorios(hoy):
    """Quelli che hai inserito con /configurar-recordatorios. Se non usi i promemoria, l'avviso esce lo stesso."""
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
    primero += [f"Incassa: {x}" for x in vencidos[:2]]
    primero += [f"Scrivi a: {x}" for x in s[:2]]
    primero += [f"Fai: {x}" for x in t if "IN RITARDO" in x][:1]
    primero = primero[:3] or ["Niente di urgente nella cartella. Una buona giornata per andare avanti con le tue priorità."]

    lineas = [f"☀️ Oggi, {DIAS[hoy.weekday()]} {hoy.strftime('%d/%m/%Y')}", "", "Prima di tutto:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Pagamenti: {len(vencidos)} scaduti · {len(pronto)} in scadenza oggi o domani",
               f"📞 Follow-up: {len(s)} per oggi", f"☐ Attività: {len(t)} aperte questa settimana",
               "📧 E-mail e 📅 calendario: li aggiunge il tuo assistente se hai il connettore (Skill manana, Passo 2)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Promemoria: {len(r)} per oggi")
    if faltan:
        lineas += ["", "Manca: " + ", ".join(faltan) + " in clientes-privado/ (copia il modello da plantillas/)."]
    if vencidos or pronto:
        lineas += ["", "Pagamenti:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Follow-up:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Attività:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Promemoria:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {DIAS[hoy.weekday()].capitalize()} {hoy.strftime('%d/%m')}: {len(vencidos)} pagamenti scaduti, {len(pronto)} in scadenza oggi o domani, "
               f"{len(s)} follow-up, {len(t)} attività. Dettagli in trabajos/manana-{hoy.isoformat()}.md")
    return "\n".join(lineas), resumen, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda", "aiuto") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--fecha" in args:
        i = args.index("--fecha")
        hoy = fecha(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("Scrivi la data come AAAA-MM-GG dopo --fecha.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nSalvato in {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nPrima di tutto:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
