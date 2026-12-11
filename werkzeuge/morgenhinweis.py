"""Der Morgenhinweis: was fällig ist, wem Sie schreiben müssen und welche Aufgaben diese Woche anstehen.

Aufruf (auf dem Mac python3 statt python tippen):
    python werkzeuge/morgenhinweis.py                 zeigt den Hinweis und speichert ihn in arbeiten/morgen-<datum>.md
    python werkzeuge/morgenhinweis.py --telegram      sendet zusätzlich eine kurze Zusammenfassung (nur Zahlen) an Ihr Telegram
    python werkzeuge/morgenhinweis.py --telegram --mit-namen   die Zusammenfassung mit den Namen (sie bleibt in Ihrem Telegram)
    python werkzeuge/morgenhinweis.py --datum 2026-03-15        rechnet, als wäre heute dieses Datum

Es liest drei Dateien aus kunden-privat/ (das nicht zu GitHub hochgeladen wird):
    zahlungen.csv        kunde,zweck,betrag,waehrung,faellig,status      (status: offen | bezahlt | storniert)
    nachfassen.csv   kunde,letzter_kontakt,naechster_schritt,naechstes_datum,status   (status: offen | erledigt)
    aufgaben.md         Zeilen «- [ ] Text · faellig JJJJ-MM-TT» (das Datum ist freiwillig)
Die Spaltennamen und die Werte von status (offen = offen, bezahlt = bezahlt, storniert = storniert,
offen = offen, erledigt = erledigt) und das Wort «faellig» (= fällig am) bleiben, wie sie sind: Das Programm liest sie.
Die leeren Vorlagen liegen in vorlagen/. Wenn eine Datei fehlt, sagt es das und macht mit den anderen weiter.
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
PRIVADO = RAIZ / "kunden-privat"
TRABAJOS = RAIZ / "arbeiten"
PIE = "Schreiben Sie /optionen-ansehen, um alles zu sehen, was Sie hinzufügen können."
DIAS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def datum(text):
    """Akzeptiert JJJJ-MM-TT, TT.MM.JJJJ oder TT/MM/JJJJ. Gibt None zurück, wenn es das Datum nicht versteht."""
    text = (text or "").strip()
    for formato in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(text, formato).date()
        except ValueError:
            pass
    return None


def leer_csv(name):
    pfad = PRIVADO / name
    if not pfad.exists():
        return None
    with pfad.open(encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    return [{(k or "").strip().lower(): (v or "").strip() for k, v in fila.items()} for fila in filas]


def zahlungen(hoy):
    filas = leer_csv("zahlungen.csv")
    if filas is None:
        return None
    vencidos, pronto = [], []
    for f in filas:
        if f.get("status", "offen").lower() != "offen":
            continue
        if not f.get("kunde") and not f.get("zweck"):
            continue
        v = datum(f.get("faellig"))
        linea = f"{f.get('kunde', '?')} · {f.get('zweck', '')} · {f.get('betrag', '?')} {f.get('waehrung', '')}".strip()
        if v is None:
            pronto.append(linea + " · [ohne Datum]")
        elif v < hoy:
            vencidos.append(f"{linea} · war fällig am {v.strftime('%d.%m.')} ({(hoy - v).days} Tage)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · fällig {'heute' if v == hoy else 'morgen'}")
    vencidos.sort()
    return vencidos, pronto


def seguimientos(hoy):
    filas = leer_csv("nachfassen.csv")
    if filas is None:
        return None
    ausgabedatei = []
    for f in filas:
        if f.get("status", "offen").lower() != "offen" or not f.get("kunde"):
            continue
        p = datum(f.get("naechstes_datum"))
        if p is None or p <= hoy:
            cuando = "ohne Datum" if p is None else ("heute" if p == hoy else f"seit {p.strftime('%d.%m.')}")
            ausgabedatei.append(f"{f['kunde']} · {f.get('naechster_schritt', '?')} · {cuando}")
    return ausgabedatei


def aufgaben(hoy):
    pfad = PRIVADO / "aufgaben.md"
    if not pfad.exists():
        return None
    ausgabedatei = []
    limite = hoy + timedelta(days=7)
    for linea in pfad.read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"\s*-\s*\[ \]\s*(.+)", linea)
        if not m:
            continue
        text = m.group(1).strip()
        mv = re.search(r"faellig\s+(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{2,4})", text)
        v = datum(mv.group(1)) if mv else None
        if v is None:
            ausgabedatei.append(text)
        elif v < hoy:
            ausgabedatei.append(f"{text} · ÜBERFÄLLIG")
        elif v <= limite:
            ausgabedatei.append(text)
    return ausgabedatei


def recordatorios(hoy):
    """Die, die Sie mit /einrichten-erinnerungen eingetragen haben. Ohne Erinnerungen erscheint der Hinweis genauso."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import erinnerungen as r
        return r.para_hoy(hoy)
    except ImportError:
        return None


def armar(hoy):
    c = zahlungen(hoy)
    s = seguimientos(hoy)
    t = aufgaben(hoy)
    faltan = [n for n, x in (("zahlungen.csv", c), ("nachfassen.csv", s), ("aufgaben.md", t)) if x is None]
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
               "📧 E-Mails und 📅 Kalender: Ihr Assistent ergänzt sie, wenn Sie den Konnektor haben (Skill morgen, Schritt 2)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Erinnerungen: {len(r)} für heute")
    if faltan:
        lineas += ["", "Fehlt: " + ", ".join(faltan) + " in kunden-privat/ (kopieren Sie die Vorlage aus vorlagen/)."]
    if vencidos or pronto:
        lineas += ["", "Zahlungen:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Nachfassen:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Aufgaben:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Erinnerungen:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    zusammenfassung = (f"☀️ {DIAS[hoy.weekday()]} {hoy.strftime('%d.%m.')}: {len(vencidos)} überfällige Zahlungen, {len(pronto)} heute oder morgen fällig, "
               f"{len(s)}-mal nachfassen, {len(t)} Aufgaben. Details in arbeiten/morgen-{hoy.isoformat()}.md")
    return "\n".join(lineas), zusammenfassung, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--datum" in args:
        i = args.index("--datum")
        hoy = datum(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("Schreiben Sie das Datum nach --datum als JJJJ-MM-TT.")
            return 1
    bericht, zusammenfassung, primero = armar(hoy)
    print(bericht)
    TRABAJOS.mkdir(exist_ok=True)
    ausgabedatei = TRABAJOS / f"morgen-{hoy.isoformat()}.md"
    ausgabedatei.write_text(bericht + "\n", encoding="utf-8")
    print(f"\nGespeichert in {ausgabedatei.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        text = zusammenfassung
        if "--mit-namen" in args:
            text += "\n\nZuerst das hier:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "benachrichtigen.py"), text[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
