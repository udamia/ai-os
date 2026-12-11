"""Holt die neueste Version Ihres Ordners, ohne etwas von Ihnen anzutasten. Ausgeführt wird es von Ihrem Assistenten (Skill mein-gehirn-aktualisieren).

Verwendung (auf dem Mac python3 statt python schreiben):
    python werkzeuge/aktualisieren.py            zeigt, was geholt würde, ohne etwas zu ändern
    python werkzeuge/aktualisieren.py --hacer    holt es und bewahrt eine Kopie von allem auf, was ersetzt wird
    python werkzeuge/aktualisieren.py --volver   stellt den Ordner so her, wie er vor dem letzten Mal war

Ihre Informationen (Kontext, Kunden, Entscheidungen, Gedächtnis, Arbeiten, WhatsApp-Antworten, Schlüssel) werden nie angetastet.
Wenn Sie eine Datei geändert haben, bleibt Ihre, und die aus dem neuen Ordner wird zum Ansehen getrennt abgelegt.
Nutzt nur, was Python mitbringt: Es muss nichts installiert werden.
"""
import hashlib
import io
import json
import shutil
import sys
import urllib.error
import urllib.request
import zipfile
from datetime import datetime
from pathlib import Path

try:  # Windows gibt in cp1252 aus: Wir erzwingen UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
RAMA = "de"
ORIGEN = f"https://codeload.github.com/udamia/ai-os/zip/refs/heads/{RAMA}"
VERSIONES = "werkzeuge/versionen.json"
COPIAS = RAIZ / "archiv" / "ordnerkopien"
# Ihr Eigenes: Hier wird nie geschrieben, auch nicht, wenn es leer ist.
TUYO = ("kontext/", "kunden-privat/", "entscheidungen/", "gedaechtnis/", "arbeiten/", "archiv/", "geheim/", ".env",
        "whatsapp/meine-antworten.md", "whatsapp/fuer-den-meta-agenten.md", "whatsapp/ablaeufe/mein-", "whatsapp/ablaeufe/ablauf-datenblatt")


def huella(datos):
    """Gleich unter Windows und auf dem Mac: Zeilenumbrüche zählen nicht."""
    x = hashlib.sha256(datos.replace(b"\r\n", b"\n")).hexdigest()[:16]
    return "h" + x if x.isdigit() else x


def es_tuyo(ruta):
    return ruta != ".env.beispiel" and ruta.startswith(TUYO)


def bajar():
    try:
        with urllib.request.urlopen(ORIGEN, timeout=120) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
    except (urllib.error.URLError, TimeoutError, zipfile.BadZipFile) as e:
        print(f"Ich konnte den Ordner nicht holen ({e}). Prüfen Sie die Internetverbindung und versuchen Sie es noch einmal: Es wurde nichts geändert.")
        return None
    archivos = {}
    for n in z.namelist():
        ruta = n.split("/", 1)[1] if "/" in n else ""
        if ruta and not n.endswith("/") and ".." not in ruta.split("/"):
            archivos[ruta] = z.read(n)
    return archivos


def comparar(archivos):
    """Teilt auf in: zum Hinzufügen, zum Erneuern, von Ihnen geändert, von Ihnen entfernt."""
    datos = json.loads(archivos[VERSIONES].decode("utf-8")) if VERSIONES in archivos else {"archivos": {}}
    conocidos = datos["archivos"]
    local = RAIZ / VERSIONES
    mia = json.loads(local.read_text(encoding="utf-8")).get("numero", 1) if local.exists() else 1
    plan = {"sumar": [], "renovar": [], "tuyos": [], "sacados": []}
    for ruta, nuevo in sorted(archivos.items()):
        if es_tuyo(ruta):
            continue
        destino = RAIZ / ruta
        info = conocidos.get(ruta, {"desde": mia + 1, "huellas": []})
        if not destino.exists():
            plan["sumar" if info["desde"] > mia else "sacados"].append(ruta)
        elif huella(destino.read_bytes()) != huella(nuevo):
            oficial = ruta == VERSIONES or huella(destino.read_bytes()) in info["huellas"]
            plan["renovar" if oficial else "tuyos"].append(ruta)
    return plan


def mostrar(plan, archivos):
    skills = sorted({r.split("/")[2] for r in plan["sumar"] if r.startswith(".claude/skills/")})
    if not plan["sumar"] and not plan["renovar"]:
        print("✅ Ihr Ordner ist schon auf dem neuesten Stand.")
    else:
        print(f"Zum Hinzufügen: {len(plan['sumar'])} Dateien. Zum Erneuern: {len(plan['renovar'])}.")
        if skills:
            print("Befehle, die dazukommen: " + ", ".join("/" + s for s in skills))
    if plan["tuyos"]:
        print("\nDiese haben Sie angepasst, sie bleiben, wie sie sind:")
        for r in plan["tuyos"]:
            print("  ·", r)
    print("\nIhre Informationen (Kontext, Kunden, Entscheidungen, Gedächtnis, Arbeiten und Schlüssel) bleiben unberührt.")


def hacer(plan, archivos):
    copia = COPIAS / datetime.now().strftime("%Y-%m-%d-%H%M%S")
    for ruta in plan["renovar"]:
        (copia / "antes" / ruta).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(RAIZ / ruta, copia / "antes" / ruta)
    for ruta in plan["tuyos"]:
        (copia / "para-mirar" / ruta).parent.mkdir(parents=True, exist_ok=True)
        (copia / "para-mirar" / ruta).write_bytes(archivos[ruta])
    copia.mkdir(parents=True, exist_ok=True)
    (copia / "lista.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    for ruta in plan["sumar"] + plan["renovar"]:
        destino = RAIZ / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(archivos[ruta])
    print(f"\n✅ Fertig. Die Kopie des vorherigen Stands liegt in {copia.relative_to(RAIZ).as_posix()}")
    print("Schließen Sie Claude und öffnen Sie es in diesem Ordner neu, um alle Befehle zu sehen.")
    return 0


def volver():
    copias = sorted(c for c in COPIAS.glob("*") if (c / "lista.json").exists()) if COPIAS.exists() else []
    if not copias:
        print("Es gibt keine Kopie, zu der man zurückkehren könnte.")
        return 1
    copia = copias[-1]
    plan = json.loads((copia / "lista.json").read_text(encoding="utf-8"))
    for ruta in plan["renovar"]:
        shutil.copy2(copia / "antes" / ruta, RAIZ / ruta)
    for ruta in plan["sumar"]:  # sie werden nicht gelöscht: sie werden in der Kopie aufbewahrt
        if (RAIZ / ruta).exists():
            (copia / "sumados" / ruta).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(RAIZ / ruta), str(copia / "sumados" / ruta))
            carpeta = (RAIZ / ruta).parent
            while carpeta != RAIZ and not any(carpeta.iterdir()):
                carpeta.rmdir()
                carpeta = carpeta.parent
    (copia / "lista.json").rename(copia / "lista-usada.json")
    print("✅ Ihr Ordner ist wieder so wie vorher.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if not (RAIZ / "AGENTS.md").exists():
        print("Das wird innerhalb Ihres Ordners mein-gehirn ausgeführt.")
        return 1
    if "--volver" in args:
        return volver()
    archivos = bajar()
    if archivos is None:
        return 1
    plan = comparar(archivos)
    mostrar(plan, archivos)
    if "--hacer" in args and (plan["sumar"] or plan["renovar"]):
        return hacer(plan, archivos)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
