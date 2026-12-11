"""Letölti a mappád legújabb változatát úgy, hogy a te dolgaidhoz nem nyúl. Az asszisztensed futtatja (Skill actualizar-mi-cerebro).

Használat (Macen python helyett python3-at írj):
    python herramientas/actualizar.py            megmutatja, mit hozna, de nem változtat semmit
    python herramientas/actualizar.py --hacer    letölti, és mindenről, amit lecserél, másolatot ment
    python herramientas/actualizar.py --volver   visszaállítja a mappát olyanra, amilyen a legutóbbi frissítés előtt volt

A te adataidhoz (háttér, ügyfelek, döntések, emlékek, munkák, WhatsApp-válaszok, kulcsok) soha nem nyúl.
Ha egy fájlt te módosítottál, a tiéd marad, az új mappából érkező változatot pedig külön elmenti, hogy megnézhesd.
Csak azt használja, ami a Pythonban eleve benne van: semmit nem kell telepíteni.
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

try:  # A Windows cp1252-vel ír ki: UTF-8-at kényszerítünk.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
RAMA = "hu"
ORIGEN = f"https://codeload.github.com/udamia/ai-os/zip/refs/heads/{RAMA}"
VERSIONES = "herramientas/versiones.json"
COPIAS = RAIZ / "archivo" / "copias-de-la-carpeta"
# A te dolgaid: ide soha nem írunk, még akkor sem, ha üres.
TUYO = ("contexto/", "clientes-privado/", "decisiones/", "memoria/", "trabajos/", "archivo/", "secretos/", ".env",
        "whatsapp/mis-respuestas.md", "whatsapp/para-el-agente-de-meta.md", "whatsapp/flujos/mi-", "whatsapp/flujos/ficha-del-flujo")


def huella(datos):
    """Windowson és Macen ugyanaz: a sortörések nem számítanak."""
    return hashlib.sha256(datos.replace(b"\r\n", b"\n")).hexdigest()[:16]


def es_tuyo(ruta):
    return ruta != ".env.ejemplo" and ruta.startswith(TUYO)


def bajar():
    try:
        with urllib.request.urlopen(ORIGEN, timeout=120) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
    except (urllib.error.URLError, TimeoutError, zipfile.BadZipFile) as e:
        print(f"Nem sikerült letölteni a mappát ({e}). Nézd meg, van-e internet, és próbáld újra: semmi nem változott.")
        return None
    archivos = {}
    for n in z.namelist():
        ruta = n.split("/", 1)[1] if "/" in n else ""
        if ruta and not n.endswith("/") and ".." not in ruta.split("/"):
            archivos[ruta] = z.read(n)
    return archivos


def comparar(archivos):
    """Szétválogatja: újak, frissítendők, amiket te módosítottál, amiket te töröltél."""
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
        print("✅ A mappád már naprakész.")
    else:
        print(f"Új fájlok: {len(plan['sumar'])}. Frissítendő: {len(plan['renovar'])}.")
        if skills:
            print("Új parancsok: " + ", ".join("/" + s for s in skills))
    if plan["tuyos"]:
        print("\nEzeket te alakítottad át, ezért úgy maradnak, ahogy nálad vannak:")
        for r in plan["tuyos"]:
            print("  ·", r)
    print("\nA te adataid (háttér, ügyfelek, döntések, emlékek, munkák és kulcsok) érintetlenek maradnak.")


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
    print(f"\n✅ Kész. A korábbi állapot másolata itt van: {copia.relative_to(RAIZ).as_posix()}")
    print("Zárd be a Claude-ot, és nyisd meg újra ebben a mappában, hogy minden parancsot láss.")
    return 0


def volver():
    copias = sorted(c for c in COPIAS.glob("*") if (c / "lista.json").exists()) if COPIAS.exists() else []
    if not copias:
        print("Nincs olyan másolat, amivel vissza lehetne állni.")
        return 1
    copia = copias[-1]
    plan = json.loads((copia / "lista.json").read_text(encoding="utf-8"))
    for ruta in plan["renovar"]:
        shutil.copy2(copia / "antes" / ruta, RAIZ / ruta)
    for ruta in plan["sumar"]:  # nem töröljük őket: a másolatba kerülnek
        if (RAIZ / ruta).exists():
            (copia / "sumados" / ruta).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(RAIZ / ruta), str(copia / "sumados" / ruta))
            carpeta = (RAIZ / ruta).parent
            while carpeta != RAIZ and not any(carpeta.iterdir()):
                carpeta.rmdir()
                carpeta = carpeta.parent
    (copia / "lista.json").rename(copia / "lista-usada.json")
    print("✅ A mappád újra olyan, mint korábban.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if not (RAIZ / "AGENTS.md").exists():
        print("Ezt a mi-cerebro mappádon belül kell futtatni.")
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
