"""Connects your Telegram bot to your brain. Your assistant runs it with you (Skill set-up-telegram).

How to use it (on a Mac, type python3 instead of python):
    python telegram/connect.py --revisar        says what is ready and which step comes next
    python telegram/connect.py --abrir-llave    opens a window to paste the bot's key (it isn't visible as you paste it)
    python telegram/connect.py --abrir          opens the window where your brain answers Telegram
    python telegram/connect.py --vincular       sets up the alerts with the same bot
    python telegram/connect.py --acceso         creates the shortcut on the Desktop

The key stays saved on your computer: in the Claude Code folder and in your .env, which is not uploaded to GitHub.
This program never shows it. It only uses what comes with Python: there is nothing to install.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # Windows prints in cp1252: we force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alert  # noqa: E402  (the alerts program, in this same folder)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "My assistant on Telegram"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """The environment with the folders where Claude Code and Bun get installed, even if the window is an old one."""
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
    print("Your Telegram bot gave you a key: a number, a colon and lots of letters.")
    print("Paste it below and press Enter. It isn't visible as you paste it: that is on purpose, it is yours alone.\n")
    llave = getpass.getpass("Bot key: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nThat doesn't have the shape of a Telegram key. Copy the whole of it from the chat with @BotFather")
        print("(it starts with numbers and has a colon in the middle) and try again.")
        return 1
    respuesta = alert.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nTelegram answered:", respuesta.get("description"))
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
    if not alert.leer_env().get("TELEGRAM_BOT_TOKEN"):  # if you already had an alerts bot, it stays as it is
        alert.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nDone! Your bot is @{respuesta['result'].get('username', '?')} and its key is already saved.")
    print("Go back to the chat with your assistant and say: «I pasted the key».")
    return 0


def vincular():
    """Once the bot is paired, your chat number comes from the list of allowed people."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("First pair your Telegram with the code the bot gives you." if not permitidos else
              f"There are {len(permitidos)} people on the bot's list. Leave only yours with /telegram:access and run this again.")
        return 1
    env = alert.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("You already have an alerts bot of your own in your .env: I'm leaving it as it is.")
        return 0
    alert.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Alerts ready with the same bot. Try it: python telegram/alert.py "Hello, this is your brain"')
    return 0


def abrir_ventana(orden, titulo):
    """Opens a terminal in view, already in the brain's folder."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Open a terminal and type:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("I opened a window for you: carry on there.")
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
        print(f"I couldn't find the folder {carpeta}. Give me another one: --acceso <folder>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: so it understands a folder name with accents
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"I created «{destino.name}» in {carpeta}. Double click and your assistant answers Telegram.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = alert.llamar(llave, "getMe") if llave else {"ok": False}
    env = alert.leer_env()
    pasos = [
        (bool(programa("claude")), "Claude Code in the terminal", "install it (Step 2 of the Skill set-up-telegram)"),
        (bool(programa("bun")), "Bun, the program that joins Telegram and Claude", "install it (Step 2 of the Skill set-up-telegram)"),
        (complemento_instalado(), "The Telegram plugin", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"Your bot{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/connect.py --abrir-llave" if not llave else f"Telegram answered: {bot.get('description')}"),
        (bool(permitidos), "Your Telegram, paired", "python telegram/connect.py --abrir, and write «hello» to the bot"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "The bot answers only you",
         "in the Telegram window: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Alerts on your phone",
         "python telegram/connect.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"The next step: {sigue}" if sigue else "Telegram is ready. Open it with: python telegram/connect.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/connect.py --llave", "Your bot's key")
    if orden == "--abrir":
        if not programa("claude"):
            print("First install Claude Code in the terminal (Skill set-up-telegram, Step 2).")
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
