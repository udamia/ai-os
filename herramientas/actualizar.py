"""Apporte la dernière version de votre dossier, sans toucher à ce qui est à vous. C'est votre assistant qui le lance (Skill actualizar-mi-cerebro).

Utilisation (sur Mac, tapez python3 au lieu de python) :
    python herramientas/actualizar.py            montre ce qu'il apporterait, sans rien changer
    python herramientas/actualizar.py --hacer    l'apporte, et garde une copie de tout ce qu'il remplace
    python herramientas/actualizar.py --volver   remet le dossier comme il était avant la dernière fois

Vos informations (contexte, clients, décisions, mémoire, travaux, réponses WhatsApp, clés) ne sont jamais touchées.
Si vous avez modifié un fichier, le vôtre reste, et celui du nouveau dossier est rangé à part pour que vous puissiez le regarder.
N'utilise que ce que Python contient déjà : il n'y a rien à installer.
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

try:  # Windows affiche en cp1252 : on force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
RAMA = "fr"
ORIGEN = f"https://codeload.github.com/udamia/ai-os/zip/refs/heads/{RAMA}"
VERSIONES = "herramientas/versiones.json"
COPIAS = RAIZ / "archivo" / "copias-de-la-carpeta"
# Ce qui est à vous : on n'écrit jamais ici, même si c'est vide.
TUYO = ("contexto/", "clientes-privado/", "decisiones/", "memoria/", "trabajos/", "archivo/", "secretos/", ".env",
        "whatsapp/mis-respuestas.md", "whatsapp/para-el-agente-de-meta.md", "whatsapp/flujos/mi-", "whatsapp/flujos/ficha-del-flujo")


def huella(datos):
    """Pareil sur Windows et sur Mac : les sauts de ligne ne comptent pas."""
    x = hashlib.sha256(datos.replace(b"\r\n", b"\n")).hexdigest()[:16]
    return "h" + x if x.isdigit() else x


def es_tuyo(ruta):
    return ruta != ".env.ejemplo" and ruta.startswith(TUYO)


def bajar():
    try:
        with urllib.request.urlopen(ORIGEN, timeout=120) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
    except (urllib.error.URLError, TimeoutError, zipfile.BadZipFile) as e:
        print(f"Je n'ai pas pu apporter le dossier ({e}). Vérifiez la connexion et réessayez : rien n'a été modifié.")
        return None
    archivos = {}
    for n in z.namelist():
        ruta = n.split("/", 1)[1] if "/" in n else ""
        if ruta and not n.endswith("/") and ".." not in ruta.split("/"):
            archivos[ruta] = z.read(n)
    return archivos


def comparar(archivos):
    """Sépare en : à ajouter, à renouveler, ceux que vous avez modifiés, ceux que vous avez retirés."""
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
        print("✅ Votre dossier est déjà à jour.")
    else:
        print(f"À ajouter : {len(plan['sumar'])} fichiers. À renouveler : {len(plan['renovar'])}.")
        if skills:
            print("Commandes ajoutées : " + ", ".join("/" + s for s in skills))
    if plan["tuyos"]:
        print("\nCeux-ci, vous les avez adaptés et ils restent comme vous les avez :")
        for r in plan["tuyos"]:
            print("  ·", r)
    print("\nVos informations (contexte, clients, décisions, mémoire, travaux et clés) restent intactes.")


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
    print(f"\n✅ C'est fait. La copie de l'état précédent est dans {copia.relative_to(RAIZ).as_posix()}")
    print("Fermez Claude et rouvrez-le dans ce dossier pour voir toutes les commandes.")
    return 0


def volver():
    copias = sorted(c for c in COPIAS.glob("*") if (c / "lista.json").exists()) if COPIAS.exists() else []
    if not copias:
        print("Il n'y a aucune copie à laquelle revenir.")
        return 1
    copia = copias[-1]
    plan = json.loads((copia / "lista.json").read_text(encoding="utf-8"))
    for ruta in plan["renovar"]:
        shutil.copy2(copia / "antes" / ruta, RAIZ / ruta)
    for ruta in plan["sumar"]:  # on ne les supprime pas : on les garde dans la copie
        if (RAIZ / ruta).exists():
            (copia / "sumados" / ruta).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(RAIZ / ruta), str(copia / "sumados" / ruta))
            carpeta = (RAIZ / ruta).parent
            while carpeta != RAIZ and not any(carpeta.iterdir()):
                carpeta.rmdir()
                carpeta = carpeta.parent
    (copia / "lista.json").rename(copia / "lista-usada.json")
    print("✅ Votre dossier est de nouveau comme avant.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if not (RAIZ / "AGENTS.md").exists():
        print("Ceci se lance à l'intérieur de votre dossier mi-cerebro.")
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
