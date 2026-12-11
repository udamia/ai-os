"""Connecte votre bot Telegram à votre cerveau. Votre assistant le lance avec vous (Skill configurar-telegram).

Utilisation (sur Mac, tapez python3 au lieu de python) :
    python telegram/conectar.py --revisar        dit ce qui est prêt et quelle est la prochaine étape
    python telegram/conectar.py --abrir-llave    ouvre une fenêtre pour coller la clé du bot (elle ne s'affiche pas quand vous la collez)
    python telegram/conectar.py --abrir          ouvre la fenêtre où votre cerveau répond sur Telegram
    python telegram/conectar.py --vincular       prépare les alertes avec le même bot
    python telegram/conectar.py --acceso         crée le raccourci sur le Bureau

La clé reste enregistrée sur votre ordinateur : dans le dossier de Claude Code et dans votre .env, qui n'est pas envoyé sur GitHub.
Ce programme ne la montre jamais. Il n'utilise que ce que Python contient déjà : il n'y a rien à installer.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # Windows affiche en cp1252 : on force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avisar  # noqa: E402  (le programme des alertes, dans ce même dossier)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Mon assistant sur Telegram"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """L'environnement avec les dossiers où s'installent Claude Code et Bun, même si la fenêtre est ancienne."""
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
    print("Votre bot Telegram vous a donné une clé : un nombre, deux points et beaucoup de lettres.")
    print("Collez-la ci-dessous et appuyez sur Entrée. Elle ne s'affiche pas quand vous la collez : c'est voulu, elle n'est qu'à vous.\n")
    llave = getpass.getpass("Clé du bot : ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nCela n'a pas la forme d'une clé Telegram. Copiez-la en entier depuis la conversation avec @BotFather")
        print("(elle commence par des chiffres et contient deux points au milieu) et réessayez.")
        return 1
    respuesta = avisar.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nTelegram a répondu :", respuesta.get("description"))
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
    if not avisar.leer_env().get("TELEGRAM_BOT_TOKEN"):  # si vous aviez déjà un bot d'alertes, il reste tel quel
        avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nC'est fait ! Votre bot est @{respuesta['result'].get('username', '?')} et sa clé est enregistrée.")
    print("Revenez à la conversation avec votre assistant et dites-lui : « j'ai collé la clé ».")
    return 0


def vincular():
    """Une fois le bot associé, le numéro de votre conversation vient de la liste des personnes autorisées."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("Associez d'abord votre Telegram avec le code que vous donne le bot." if not permitidos else
              f"Il y a {len(permitidos)} personnes dans la liste du bot. Ne gardez que la vôtre avec /telegram:access et relancez ceci.")
        return 1
    env = avisar.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("Vous avez déjà un bot d'alertes à vous dans votre .env : je le laisse tel quel.")
        return 0
    avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Alertes prêtes avec le même bot. Essayez : python telegram/avisar.py "Bonjour, je suis votre cerveau"')
    return 0


def abrir_ventana(orden, titulo):
    """Ouvre un terminal bien visible, placé dans le dossier du cerveau."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Ouvrez un terminal et tapez :\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("Je vous ai ouvert une fenêtre : continuez là-bas.")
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
        print(f"Je n'ai pas trouvé le dossier {carpeta}. Donnez-m'en un autre : --acceso <dossier>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001 : pour comprendre un dossier avec des accents
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"J'ai créé « {destino.name} » dans {carpeta}. Un double-clic et votre assistant répond sur Telegram.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = avisar.llamar(llave, "getMe") if llave else {"ok": False}
    env = avisar.leer_env()
    pasos = [
        (bool(programa("claude")), "Claude Code dans le terminal", "l'installer (Étape 2 de la Skill configurar-telegram)"),
        (bool(programa("bun")), "Bun, le programme qui relie Telegram à Claude", "l'installer (Étape 2 de la Skill configurar-telegram)"),
        (complemento_instalado(), "Le module Telegram", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"Votre bot{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/conectar.py --abrir-llave" if not llave else f"Telegram a répondu : {bot.get('description')}"),
        (bool(permitidos), "Votre Telegram associé", "python telegram/conectar.py --abrir, et écrire « bonjour » au bot"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "Le bot ne répond qu'à vous",
         "dans la fenêtre de Telegram : /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Les alertes sur votre téléphone",
         "python telegram/conectar.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"La prochaine étape : {sigue}" if sigue else "Telegram est prêt. Ouvrez-le avec : python telegram/conectar.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/conectar.py --llave", "La clé de votre bot")
    if orden == "--abrir":
        if not programa("claude"):
            print("Installez d'abord Claude Code dans le terminal (Skill configurar-telegram, Étape 2).")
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
