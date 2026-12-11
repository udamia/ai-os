"""Összekapcsolja a Telegram-botodat a második agyaddal. Az asszisztensed futtatja veled együtt (Skill telegram).

Használat (Macen python helyett írd be: python3):
    python telegram/conectar.py --revisar        megmutatja, mi van kész, és mi a következő lépés
    python telegram/conectar.py --abrir-llave    megnyit egy ablakot, ahová beillesztheted a bot kulcsát (beillesztéskor nem látszik)
    python telegram/conectar.py --abrir          megnyitja az ablakot, ahol a második agyad a Telegramot kezeli
    python telegram/conectar.py --vincular       beállítja az értesítéseket ugyanazzal a bottal
    python telegram/conectar.py --acceso         parancsikont tesz az asztalra

A kulcs a te gépeden marad: a Claude Code mappájában és a .env fájlodban, ami nem kerül fel a GitHubra.
Ez a program soha nem mutatja meg. Csak azt használja, ami a Pythonban eleve benne van: semmit nem kell telepíteni.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # A Windows cp1252-vel ír ki: UTF-8-at kényszerítünk.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avisar  # noqa: E402  (az értesítéseket küldő program, ugyanebben a mappában)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Asszisztensem a Telegramon"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """A környezet azokkal a mappákkal, ahová a Claude Code és a Bun települ, akkor is, ha az ablak régebbi."""
    env = dict(os.environ)
    extra = [str(CASA / ".local" / "bin"), str(CASA / ".bun" / "bin")]
    env["PATH"] = os.pathsep.join(extra + [env.get("PATH", "")])
    return env


def programa(nombre):
    return shutil.which(nombre, path=entorno()["PATH"])


def llave_guardada():
    archivo = ESTADO / ".env"
    if archivo.exists():
        for linea in archivo.read_text(encoding="utf-8-sig").splitlines():
            if linea.strip().startswith("TELEGRAM_BOT_TOKEN="):
                return linea.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def acceso_guardado():
    archivo = ESTADO / "access.json"
    if not archivo.exists():
        return {}
    try:
        return json.loads(archivo.read_text(encoding="utf-8-sig"))
    except ValueError:
        return {}


def complemento_instalado():
    claude = programa("claude")
    if not claude:
        return False
    try:
        r = subprocess.run([claude, "plugin", "list"], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=60, env=entorno(), cwd=RAIZ)
    except (OSError, subprocess.TimeoutExpired):
        return False
    return "telegram@claude-plugins-official" in (r.stdout or "")


def guardar_llave():
    print("A Telegram-botod adott neked egy kulcsot: egy szám, egy kettőspont és sok betű.")
    print("Illeszd be ide alább, és nyomj Entert. Beillesztés közben nem látszik: ez szándékos, csak a tiéd.\n")
    llave = getpass.getpass("A bot kulcsa: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nEz nem úgy néz ki, mint egy Telegram-kulcs. Másold ki egészben a @BotFather csevegéséből")
        print("(számokkal kezdődik, és középen van egy kettőspont), és próbáld újra.")
        return 1
    respuesta = avisar.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nA Telegram ezt válaszolta:", respuesta.get("description"))
        return 1
    ESTADO.mkdir(parents=True, exist_ok=True)
    archivo = ESTADO / ".env"
    otras = [x for x in archivo.read_text(encoding="utf-8-sig").splitlines()
             if x.strip() and not x.strip().startswith("TELEGRAM_BOT_TOKEN=")] if archivo.exists() else []
    archivo.write_text("\n".join(otras + [f"TELEGRAM_BOT_TOKEN={llave}"]) + "\n", encoding="utf-8")
    try:
        os.chmod(archivo, 0o600)
    except OSError:
        pass
    if not avisar.leer_env().get("TELEGRAM_BOT_TOKEN"):  # ha már volt külön értesítő botod, az marad
        avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nKész! A botod: @{respuesta['result'].get('username', '?')}, és a kulcsa már el van mentve.")
    print("Menj vissza a csevegéshez az asszisztenseddel, és írd neki: „beillesztettem a kulcsot”.")
    return 0


def vincular():
    """Ha a bot már párosítva van, a csevegésed száma az engedélyezettek listájából jön."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("Előbb párosítsd a Telegramodat azzal a kóddal, amit a bot ad." if not permitidos else
              f"{len(permitidos)} ember van a bot listáján. Hagyd meg csak magadat a /telegram:access paranccsal, és futtasd ezt újra.")
        return 1
    env = avisar.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("Már van saját értesítő botod a .env fájlodban: azt nem bántom.")
        return 0
    avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Az értesítések készen állnak ugyanazzal a bottal. Próbáld ki: python telegram/avisar.py "Szia, én vagyok a második agyad"')
    return 0


def abrir_ventana(orden, titulo):
    """Megnyit egy látható terminált a második agy mappájában."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Nyiss egy terminált, és írd be:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("Megnyitottam egy ablakot: ott folytasd.")
    return 0


def escritorio():
    if sys.platform == "win32":
        r = subprocess.run(["powershell", "-NoProfile", "-Command", "[Environment]::GetFolderPath('Desktop')"],
                           capture_output=True, text=True)
        if r.stdout.strip():
            return Path(r.stdout.strip())
    return CASA / "Desktop"


def crear_acceso(carpeta=None):
    carpeta = Path(carpeta) if carpeta else escritorio()
    if not carpeta.exists():
        print(f"Nem találtam ezt a mappát: {carpeta}. Adj meg másikat: --acceso <mappa>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: hogy az ékezetes betűket tartalmazó mappanevet is értse
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"Létrehoztam a(z) „{destino.name}” parancsikont itt: {carpeta}. Dupla kattintás, és az asszisztensed már kezeli is a Telegramot.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = avisar.llamar(llave, "getMe") if llave else {"ok": False}
    env = avisar.leer_env()
    pasos = [
        (bool(programa("claude")), "Claude Code a terminálban", "telepítsd (a Skill telegram 2. lépése)"),
        (bool(programa("bun")), "Bun, a program, ami összeköti a Telegramot a Claude-dal", "telepítsd (a Skill telegram 2. lépése)"),
        (complemento_instalado(), "A Telegram-bővítmény", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"A botod{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/conectar.py --abrir-llave" if not llave else f"A Telegram ezt válaszolta: {bot.get('description')}"),
        (bool(permitidos), "A Telegramod párosítva", "python telegram/conectar.py --abrir, aztán írj a botnak: „szia”"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "A bot csak neked válaszol",
         "a Telegram-ablakban: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Értesítések a telefonodra",
         "python telegram/conectar.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"A következő lépés: {sigue}" if sigue else "A Telegram készen áll. Így nyisd meg: python telegram/conectar.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/conectar.py --llave", "A botod kulcsa")
    if orden == "--abrir":
        if not programa("claude"):
            print("Előbb telepítsd a Claude Code-ot a terminálba (Skill telegram, 2. lépés).")
            return 1
        return abrir_ventana(f"claude --channels {CANAL}", NOMBRE_ACCESO)
    if orden == "--vincular":
        return vincular()
    if orden == "--acceso":
        return crear_acceso(args[1] if len(args) > 1 else None)
    print(__doc__)
    return 0 if orden in ("--ayuda", "--help", "-h") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
