"""Свързва бота ви в Telegram с мозъка ви. Изпълнява го асистентът заедно с вас (Skill configurar-telegram).

Употреба (на Mac пишете python3 вместо python):
    python telegram/conectar.py --revisar        казва какво е готово и коя е следващата стъпка
    python telegram/conectar.py --abrir-llave    отваря прозорец за поставяне на ключа на бота (не се вижда, докато го поставяте)
    python telegram/conectar.py --abrir          отваря прозореца, в който мозъкът ви отговаря в Telegram
    python telegram/conectar.py --vincular       подготвя известията през същия бот
    python telegram/conectar.py --acceso         създава пряк път на работния плот

Ключът остава записан на компютъра ви: в папката на Claude Code и във вашия .env, който не се качва в GitHub.
Тази програма никога не го показва. Ползва само това, което идва с Python: не е нужно да инсталирате нищо.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # Windows пише в cp1252: налагаме UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avisar  # noqa: E402  (програмата за известия, в същата папка)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Моят асистент в Telegram"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """Средата с папките, в които се инсталират Claude Code и Bun, дори прозорецът да е стар."""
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
    print("Ботът ви в Telegram ви даде ключ: число, двоеточие и много букви.")
    print("Поставете го тук долу и натиснете Enter. Не се вижда, докато го поставяте: нарочно е така, той е само ваш.\n")
    llave = getpass.getpass("Ключ на бота: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nТова не прилича на ключ от Telegram. Копирайте го целия от чата с @BotFather")
        print("(започва с цифри и има двоеточие по средата) и пробвайте пак.")
        return 1
    respuesta = avisar.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nTelegram отговори:", respuesta.get("description"))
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
    if not avisar.leer_env().get("TELEGRAM_BOT_TOKEN"):  # ако вече сте имали бот за известия, остава както си е
        avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nГотово! Вашият бот е @{respuesta['result'].get('username', '?')} и ключът му вече е записан.")
    print("Върнете се в чата с асистента си и му кажете: „поставих ключа“.")
    return 0


def vincular():
    """Когато ботът е сдвоен, номерът на чата ви се взема от списъка с разрешени хора."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("Първо сдвоете своя Telegram с кода, който ви дава ботът." if not permitidos else
              f"В списъка на бота има {len(permitidos)} души. Оставете само себе си с /telegram:access и изпълнете това пак.")
        return 1
    env = avisar.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("Във вашия .env вече имате собствен бот за известия: оставям го както си е.")
        return 0
    avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Известията са готови през същия бот. Пробвайте: python telegram/avisar.py "Здравейте, аз съм вашият мозък"')
    return 0


def abrir_ventana(orden, titulo):
    """Отваря видим терминал, вече в папката на мозъка."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Отворете терминал и напишете:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("Отворих ви прозорец: продължете там.")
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
        print(f"Не намерих папката {carpeta}. Дайте ми друга: --acceso <папка>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: за да разбира папка с кирилица в името
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"Създадох „{destino.name}“ в {carpeta}. Двойно щракване и асистентът ви отговаря в Telegram.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = avisar.llamar(llave, "getMe") if llave else {"ok": False}
    env = avisar.leer_env()
    pasos = [
        (bool(programa("claude")), "Claude Code в терминала", "инсталирайте го (Стъпка 2 от Skill configurar-telegram)"),
        (bool(programa("bun")), "Bun, програмата, която свързва Telegram с Claude", "инсталирайте го (Стъпка 2 от Skill configurar-telegram)"),
        (complemento_instalado(), "Добавката за Telegram", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"Вашият бот{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/conectar.py --abrir-llave" if not llave else f"Telegram отговори: {bot.get('description')}"),
        (bool(permitidos), "Вашият Telegram е сдвоен", "python telegram/conectar.py --abrir и напишете „здравей“ на бота"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "Ботът отговаря само на вас",
         "в прозореца на Telegram: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Известията на телефона",
         "python telegram/conectar.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"Следващата стъпка: {sigue}" if sigue else "Telegram е готов. Отворете го с: python telegram/conectar.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/conectar.py --llave", "Ключът на вашия бот")
    if orden == "--abrir":
        if not programa("claude"):
            print("Първо инсталирайте Claude Code в терминала (Skill configurar-telegram, Стъпка 2).")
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
