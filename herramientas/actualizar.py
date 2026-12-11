"""Přinese nejnovější verzi vaší složky a nesáhne na nic vašeho. Spouští to váš asistent (Skill actualizar-mi-cerebro).

Použití (na Macu pište python3 místo python):
    python herramientas/actualizar.py            ukáže, co by přinesl, a nic nezmění
    python herramientas/actualizar.py --hacer    přinese to a uloží kopii všeho, co nahrazuje
    python herramientas/actualizar.py --volver   vrátí složku do stavu před posledním během

Vašich informací (kontext, zákazníci, rozhodnutí, paměť, práce, odpovědi pro WhatsApp, klíče) se nikdy nedotkne.
Pokud jste nějaký soubor změnili, zůstane ten váš a ten z nové složky se uloží zvlášť, abyste se na něj mohli podívat.
Používá jen to, co je součástí Pythonu: není potřeba nic instalovat.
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

try:  # Windows vypisuje v cp1252: vynutíme UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
RAMA = "cs"
ORIGEN = f"https://codeload.github.com/udamia/ai-os/zip/refs/heads/{RAMA}"
VERSIONES = "herramientas/versiones.json"
COPIAS = RAIZ / "archivo" / "copias-de-la-carpeta"
# To, co je vaše: sem se nikdy nezapisuje, ani když je to prázdné.
TUYO = ("contexto/", "clientes-privado/", "decisiones/", "memoria/", "trabajos/", "archivo/", "secretos/", ".env",
        "whatsapp/mis-respuestas.md", "whatsapp/para-el-agente-de-meta.md", "whatsapp/flujos/mi-", "whatsapp/flujos/ficha-del-flujo")


def huella(datos):
    """Stejné ve Windows i na Macu: na koncích řádků nezáleží."""
    x = hashlib.sha256(datos.replace(b"\r\n", b"\n")).hexdigest()[:16]
    return "h" + x if x.isdigit() else x


def es_tuyo(ruta):
    return ruta != ".env.ejemplo" and ruta.startswith(TUYO)


def bajar():
    try:
        with urllib.request.urlopen(ORIGEN, timeout=120) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
    except (urllib.error.URLError, TimeoutError, zipfile.BadZipFile) as e:
        print(f"Složku se nepodařilo přinést ({e}). Zkontrolujte připojení a zkuste to znovu: nic se nezměnilo.")
        return None
    archivos = {}
    for n in z.namelist():
        ruta = n.split("/", 1)[1] if "/" in n else ""
        if ruta and not n.endswith("/") and ".." not in ruta.split("/"):
            archivos[ruta] = z.read(n)
    return archivos


def comparar(archivos):
    """Rozdělí na: k přidání, k obnovení, ty, které jste změnili, ty, které jste odebrali."""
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
        print("✅ Vaše složka už je aktuální.")
    else:
        print(f"K přidání: {len(plan['sumar'])} souborů. K obnovení: {len(plan['renovar'])}.")
        if skills:
            print("Nové příkazy: " + ", ".join("/" + s for s in skills))
    if plan["tuyos"]:
        print("\nTyto jste si upravili a zůstávají tak, jak je máte:")
        for r in plan["tuyos"]:
            print("  ·", r)
    print("\nVaše informace (kontext, zákazníci, rozhodnutí, paměť, práce a klíče) zůstávají nedotčené.")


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
    print(f"\n✅ Hotovo. Kopie předchozího stavu je v {copia.relative_to(RAIZ).as_posix()}")
    print("Zavřete Claude a otevřete ho v této složce znovu, abyste viděli všechny příkazy.")
    return 0


def volver():
    copias = sorted(c for c in COPIAS.glob("*") if (c / "lista.json").exists()) if COPIAS.exists() else []
    if not copias:
        print("Není žádná kopie, ke které by se dalo vrátit.")
        return 1
    copia = copias[-1]
    plan = json.loads((copia / "lista.json").read_text(encoding="utf-8"))
    for ruta in plan["renovar"]:
        shutil.copy2(copia / "antes" / ruta, RAIZ / ruta)
    for ruta in plan["sumar"]:  # nemažou se: uloží se do kopie
        if (RAIZ / ruta).exists():
            (copia / "sumados" / ruta).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(RAIZ / ruta), str(copia / "sumados" / ruta))
            carpeta = (RAIZ / ruta).parent
            while carpeta != RAIZ and not any(carpeta.iterdir()):
                carpeta.rmdir()
                carpeta = carpeta.parent
    (copia / "lista.json").rename(copia / "lista-usada.json")
    print("✅ Vaše složka je zase jako předtím.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if not (RAIZ / "AGENTS.md").exists():
        print("Tohle se spouští uvnitř vaší složky mi-cerebro.")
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
