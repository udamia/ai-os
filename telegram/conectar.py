"""Conecta tu bot de Telegram con tu cerebro. Lo corre tu asistente con vos (Skill telegram).

Uso (en Mac, escribí python3 en lugar de python):
    python telegram/conectar.py --revisar        dice qué está listo y cuál es el paso que sigue
    python telegram/conectar.py --abrir-llave    abre una ventana para pegar la llave del bot (no se ve al pegarla)
    python telegram/conectar.py --abrir          abre la ventana donde tu cerebro atiende Telegram
    python telegram/conectar.py --vincular       deja listos los avisos con el mismo bot
    python telegram/conectar.py --acceso         crea el acceso directo en el Escritorio

La llave queda guardada en tu computadora: en la carpeta de Claude Code y en tu .env, que no se sube a GitHub.
Este programa nunca la muestra. Solo usa lo que trae Python: no hay que instalar nada.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # Windows imprime en cp1252: forzamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avisar  # noqa: E402  (el programa de avisos, en esta misma carpeta)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Mi asistente en Telegram"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """El entorno con las carpetas donde se instalan Claude Code y Bun, aunque la ventana sea vieja."""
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
    print("Tu bot de Telegram te dio una llave: un número, dos puntos y muchas letras.")
    print("Pegala acá abajo y tocá Enter. No se ve mientras la pegás: es así a propósito, es solo tuya.\n")
    llave = getpass.getpass("Llave del bot: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nEso no tiene la forma de una llave de Telegram. Copiala entera desde el chat de @BotFather")
        print("(empieza con números y tiene dos puntos en el medio) y volvé a intentarlo.")
        return 1
    respuesta = avisar.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nTelegram contestó:", respuesta.get("description"))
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
    if not avisar.leer_env().get("TELEGRAM_BOT_TOKEN"):  # si ya tenías un bot de avisos, queda como está
        avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\n¡Listo! Tu bot es @{respuesta['result'].get('username', '?')} y su llave ya está guardada.")
    print("Volvé al chat con tu asistente y decile: «ya pegué la llave».")
    return 0


def vincular():
    """Con el bot ya emparejado, el número de tu chat sale de la lista de permitidos."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("Primero emparejá tu Telegram con el código que te da el bot." if not permitidos else
              f"Hay {len(permitidos)} personas en la lista del bot. Dejá solo la tuya con /telegram:access y volvé a correr esto.")
        return 1
    env = avisar.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("Ya tenés un bot de avisos propio en tu .env: lo dejo como está.")
        return 0
    avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Avisos listos con el mismo bot. Probalo: python telegram/avisar.py "Hola, soy tu cerebro"')
    return 0


def abrir_ventana(orden, titulo):
    """Abre una terminal a la vista, parada en la carpeta del cerebro."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Abrí una terminal y escribí:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("Te abrí una ventana: seguí ahí.")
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
        print(f"No encontré la carpeta {carpeta}. Pasame otra: --acceso <carpeta>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: para que entienda una carpeta con tildes o eñes
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"Creé «{destino.name}» en {carpeta}. Doble clic y tu asistente atiende Telegram.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = avisar.llamar(llave, "getMe") if llave else {"ok": False}
    env = avisar.leer_env()
    pasos = [
        (bool(programa("claude")), "Claude Code en la terminal", "instalarlo (Paso 2 de la Skill telegram)"),
        (bool(programa("bun")), "Bun, el programa que une Telegram con Claude", "instalarlo (Paso 2 de la Skill telegram)"),
        (complemento_instalado(), "El complemento de Telegram", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"Tu bot{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/conectar.py --abrir-llave" if not llave else f"Telegram contestó: {bot.get('description')}"),
        (bool(permitidos), "Tu Telegram emparejado", "python telegram/conectar.py --abrir, y escribirle «hola» al bot"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "El bot te contesta solo a vos",
         "en la ventana de Telegram: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Los avisos al celular",
         "python telegram/conectar.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"El paso que sigue: {sigue}" if sigue else "Telegram está listo. Abrilo con: python telegram/conectar.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/conectar.py --llave", "La llave de tu bot")
    if orden == "--abrir":
        if not programa("claude"):
            print("Primero instalá Claude Code en la terminal (Skill telegram, Paso 2).")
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
