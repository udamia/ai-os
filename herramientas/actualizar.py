"""Φέρνει την τελευταία έκδοση του φακέλου σας, χωρίς να πειράξει τίποτα δικό σας. Το τρέχει ο βοηθός σας (Skill actualizar-mi-cerebro).

Χρήση (σε Mac, γράψτε python3 αντί για python):
    python herramientas/actualizar.py            δείχνει τι θα έφερνε, χωρίς να αλλάξει τίποτα
    python herramientas/actualizar.py --hacer    το φέρνει, και κρατά αντίγραφο από ό,τι αντικαθιστά
    python herramientas/actualizar.py --volver   επαναφέρει τον φάκελο όπως ήταν πριν από την τελευταία φορά

Οι πληροφορίες σας (πλαίσιο, πελάτες, αποφάσεις, μνήμη, εργασίες, απαντήσεις WhatsApp, κλειδιά) δεν πειράζονται ποτέ.
Αν αλλάξατε εσείς ένα αρχείο, μένει το δικό σας, και αυτό του νέου φακέλου φυλάγεται χωριστά για να το δείτε.
Χρησιμοποιεί μόνο ό,τι έχει η Python: δεν χρειάζεται να εγκαταστήσετε τίποτα.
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

try:  # Τα Windows τυπώνουν σε cp1252: επιβάλλουμε UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
RAMA = "el"
ORIGEN = f"https://codeload.github.com/udamia/ai-os/zip/refs/heads/{RAMA}"
VERSIONES = "herramientas/versiones.json"
COPIAS = RAIZ / "archivo" / "copias-de-la-carpeta"
# Τα δικά σας: εδώ δεν γράφεται ποτέ τίποτα, ούτε κι αν είναι άδειο.
TUYO = ("contexto/", "clientes-privado/", "decisiones/", "memoria/", "trabajos/", "archivo/", "secretos/", ".env",
        "whatsapp/mis-respuestas.md", "whatsapp/para-el-agente-de-meta.md", "whatsapp/flujos/mi-", "whatsapp/flujos/ficha-del-flujo")


def huella(datos):
    """Το ίδιο σε Windows και σε Mac: οι αλλαγές γραμμής δεν μετράνε."""
    x = hashlib.sha256(datos.replace(b"\r\n", b"\n")).hexdigest()[:16]
    return "h" + x if x.isdigit() else x


def es_tuyo(ruta):
    return ruta != ".env.ejemplo" and ruta.startswith(TUYO)


def bajar():
    try:
        with urllib.request.urlopen(ORIGEN, timeout=120) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
    except (urllib.error.URLError, TimeoutError, zipfile.BadZipFile) as e:
        print(f"Δεν μπόρεσα να φέρω τον φάκελο ({e}). Ελέγξτε τη σύνδεση και δοκιμάστε ξανά: δεν άλλαξε τίποτα.")
        return None
    archivos = {}
    for n in z.namelist():
        ruta = n.split("/", 1)[1] if "/" in n else ""
        if ruta and not n.endswith("/") and ".." not in ruta.split("/"):
            archivos[ruta] = z.read(n)
    return archivos


def comparar(archivos):
    """Χωρίζει σε: για προσθήκη, για ανανέωση, όσα αλλάξατε εσείς, όσα αφαιρέσατε εσείς."""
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
        print("✅ Ο φάκελός σας είναι ήδη ενημερωμένος.")
    else:
        print(f"Για προσθήκη: {len(plan['sumar'])} αρχεία. Για ανανέωση: {len(plan['renovar'])}.")
        if skills:
            print("Εντολές που προστίθενται: " + ", ".join("/" + s for s in skills))
    if plan["tuyos"]:
        print("\nΑυτά τα προσαρμόσατε εσείς και μένουν όπως τα έχετε:")
        for r in plan["tuyos"]:
            print("  ·", r)
    print("\nΟι πληροφορίες σας (πλαίσιο, πελάτες, αποφάσεις, μνήμη, εργασίες και κλειδιά) μένουν ανέπαφες.")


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
    print(f"\n✅ Έτοιμο. Το αντίγραφο της προηγούμενης κατάστασης είναι στο {copia.relative_to(RAIZ).as_posix()}")
    print("Κλείστε το Claude και ανοίξτε το ξανά σε αυτόν τον φάκελο για να δείτε όλες τις εντολές.")
    return 0


def volver():
    copias = sorted(c for c in COPIAS.glob("*") if (c / "lista.json").exists()) if COPIAS.exists() else []
    if not copias:
        print("Δεν υπάρχει αντίγραφο για επιστροφή.")
        return 1
    copia = copias[-1]
    plan = json.loads((copia / "lista.json").read_text(encoding="utf-8"))
    for ruta in plan["renovar"]:
        shutil.copy2(copia / "antes" / ruta, RAIZ / ruta)
    for ruta in plan["sumar"]:  # δεν διαγράφονται: φυλάγονται στο αντίγραφο
        if (RAIZ / ruta).exists():
            (copia / "sumados" / ruta).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(RAIZ / ruta), str(copia / "sumados" / ruta))
            carpeta = (RAIZ / ruta).parent
            while carpeta != RAIZ and not any(carpeta.iterdir()):
                carpeta.rmdir()
                carpeta = carpeta.parent
    (copia / "lista.json").rename(copia / "lista-usada.json")
    print("✅ Ο φάκελός σας είναι ξανά όπως πριν.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if not (RAIZ / "AGENTS.md").exists():
        print("Αυτό τρέχει μέσα στον φάκελό σας mi-cerebro.")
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
