"""Trae la última versión de tu carpeta, sin tocar nada tuyo. Lo corre tu asistente (Skill actualizar-mi-cerebro).

Uso (en Mac, escribí python3 en lugar de python):
    python herramientas/actualizar.py            muestra qué traería, sin cambiar nada
    python herramientas/actualizar.py --hacer    lo trae, y guarda copia de todo lo que reemplaza
    python herramientas/actualizar.py --volver   deja la carpeta como estaba antes de la última vez

Tu información (contexto, clientes, decisiones, memoria, trabajos, respuestas de WhatsApp, claves) no se toca nunca.
Si un archivo lo cambiaste vos, queda el tuyo, y el de la carpeta nueva se guarda aparte para mirarlo.
Solo usa lo que trae Python: no hay que instalar nada.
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

try:  # Windows imprime en cp1252: forzamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
RAMA = "main"
ORIGEN = f"https://codeload.github.com/udamia/ai-os/zip/refs/heads/{RAMA}"
VERSIONES = "herramientas/versiones.json"
COPIAS = RAIZ / "archivo" / "copias-de-la-carpeta"
# Lo tuyo: acá no se escribe nunca, ni aunque esté vacío.
TUYO = ("contexto/", "clientes-privado/", "decisiones/", "memoria/", "trabajos/", "archivo/", "secretos/", ".env",
        "whatsapp/mis-respuestas.md", "whatsapp/para-el-agente-de-meta.md", "whatsapp/flujos/mi-", "whatsapp/flujos/ficha-del-flujo")


def huella(datos):
    """Igual en Windows y en Mac: los saltos de línea no cuentan."""
    return hashlib.sha256(datos.replace(b"\r\n", b"\n")).hexdigest()[:16]


def es_tuyo(ruta):
    return ruta != ".env.ejemplo" and ruta.startswith(TUYO)


def bajar():
    try:
        with urllib.request.urlopen(ORIGEN, timeout=120) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
    except (urllib.error.URLError, TimeoutError, zipfile.BadZipFile) as e:
        print(f"No pude traer la carpeta ({e}). Revisá internet y probá de nuevo: no se cambió nada.")
        return None
    archivos = {}
    for n in z.namelist():
        ruta = n.split("/", 1)[1] if "/" in n else ""
        if ruta and not n.endswith("/") and ".." not in ruta.split("/"):
            archivos[ruta] = z.read(n)
    return archivos


def comparar(archivos):
    """Separa en: para sumar, para renovar, los que cambiaste vos, los que sacaste vos."""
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
        print("✅ Tu carpeta ya está al día.")
    else:
        print(f"Para sumar: {len(plan['sumar'])} archivos. Para renovar: {len(plan['renovar'])}.")
        if skills:
            print("Comandos que se suman: " + ", ".join("/" + s for s in skills))
    if plan["tuyos"]:
        print("\nEstos los adaptaste vos y quedan como los tenés:")
        for r in plan["tuyos"]:
            print("  ·", r)
    print("\nTu información (contexto, clientes, decisiones, memoria, trabajos y claves) queda intacta.")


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
    print(f"\n✅ Listo. La copia de lo anterior quedó en {copia.relative_to(RAIZ).as_posix()}")
    print("Cerrá Claude y volvé a abrirlo en esta carpeta para ver todos los comandos.")
    return 0


def volver():
    copias = sorted(c for c in COPIAS.glob("*") if (c / "lista.json").exists()) if COPIAS.exists() else []
    if not copias:
        print("No hay ninguna copia para volver atrás.")
        return 1
    copia = copias[-1]
    plan = json.loads((copia / "lista.json").read_text(encoding="utf-8"))
    for ruta in plan["renovar"]:
        shutil.copy2(copia / "antes" / ruta, RAIZ / ruta)
    for ruta in plan["sumar"]:  # no se borran: se guardan en la copia
        if (RAIZ / ruta).exists():
            (copia / "sumados" / ruta).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(RAIZ / ruta), str(copia / "sumados" / ruta))
            carpeta = (RAIZ / ruta).parent
            while carpeta != RAIZ and not any(carpeta.iterdir()):
                carpeta.rmdir()
                carpeta = carpeta.parent
    (copia / "lista.json").rename(copia / "lista-usada.json")
    print("✅ Tu carpeta volvió a estar como antes.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if not (RAIZ / "AGENTS.md").exists():
        print("Esto se corre adentro de tu carpeta mi-cerebro.")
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
