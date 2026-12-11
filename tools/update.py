"""Brings the latest version of your folder, without touching anything of yours. Your assistant runs it (Skill update-my-brain).

How to use it (on a Mac, type python3 instead of python):
    python tools/update.py            shows what it would bring, without changing anything
    python tools/update.py --hacer    brings it, and keeps a copy of everything it replaces
    python tools/update.py --volver   puts the folder back as it was before the last time

Your information (context, clients, decisions, memory, work, WhatsApp replies, keys) is never touched.
If you changed a file, yours stays, and the one from the new folder is kept aside so you can look at it.
It only uses what comes with Python: there is nothing to install.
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

try:  # Windows prints in cp1252: we force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
RAMA = "en"
ORIGEN = f"https://codeload.github.com/udamia/ai-os/zip/refs/heads/{RAMA}"
VERSIONES = "tools/versions.json"
COPIAS = RAIZ / "archive" / "folder-copies"
# What is yours: nothing is ever written here, not even if it is empty.
TUYO = ("context/", "private-clients/", "decisions/", "memory/", "work/", "archive/", "secrets/", ".env",
        "whatsapp/my-replies.md", "whatsapp/for-the-meta-agent.md", "whatsapp/flows/my-", "whatsapp/flows/flow-sheet")


def huella(datos):
    """The same on Windows and Mac: line breaks don't count."""
    x = hashlib.sha256(datos.replace(b"\r\n", b"\n")).hexdigest()[:16]
    return "h" + x if x.isdigit() else x


def es_tuyo(ruta):
    return ruta != ".env.example" and ruta.startswith(TUYO)


def bajar():
    try:
        with urllib.request.urlopen(ORIGEN, timeout=120) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
    except (urllib.error.URLError, TimeoutError, zipfile.BadZipFile) as e:
        print(f"I couldn't bring the folder ({e}). Check the internet and try again: nothing was changed.")
        return None
    archivos = {}
    for n in z.namelist():
        ruta = n.split("/", 1)[1] if "/" in n else ""
        if ruta and not n.endswith("/") and ".." not in ruta.split("/"):
            archivos[ruta] = z.read(n)
    return archivos


def comparar(archivos):
    """Splits into: to add, to refresh, the ones you changed, the ones you removed."""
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
        print("✅ Your folder is already up to date.")
    else:
        print(f"To add: {len(plan['sumar'])} files. To refresh: {len(plan['renovar'])}.")
        if skills:
            print("Commands being added: " + ", ".join("/" + s for s in skills))
    if plan["tuyos"]:
        print("\nYou adapted these and they stay as you have them:")
        for r in plan["tuyos"]:
            print("  ·", r)
    print("\nYour information (context, clients, decisions, memory, work and keys) stays intact.")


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
    print(f"\n✅ Done. The copy of what was there before is in {copia.relative_to(RAIZ).as_posix()}")
    print("Close Claude and open it again in this folder to see all the commands.")
    return 0


def volver():
    copias = sorted(c for c in COPIAS.glob("*") if (c / "lista.json").exists()) if COPIAS.exists() else []
    if not copias:
        print("There is no copy to go back to.")
        return 1
    copia = copias[-1]
    plan = json.loads((copia / "lista.json").read_text(encoding="utf-8"))
    for ruta in plan["renovar"]:
        shutil.copy2(copia / "antes" / ruta, RAIZ / ruta)
    for ruta in plan["sumar"]:  # they are not deleted: they are kept in the copy
        if (RAIZ / ruta).exists():
            (copia / "sumados" / ruta).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(RAIZ / ruta), str(copia / "sumados" / ruta))
            carpeta = (RAIZ / ruta).parent
            while carpeta != RAIZ and not any(carpeta.iterdir()):
                carpeta.rmdir()
                carpeta = carpeta.parent
    (copia / "lista.json").rename(copia / "lista-usada.json")
    print("✅ Your folder is back as it was before.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if not (RAIZ / "AGENTS.md").exists():
        print("This runs inside your my-brain folder.")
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
