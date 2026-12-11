"""Propojí vašeho bota na Telegramu s vaším mozkem. Spouští to asistent společně s vámi (Skill configurar-telegram).

Použití (na Macu pište python3 místo python):
    python telegram/conectar.py --revisar        řekne, co je hotové a jaký je další krok
    python telegram/conectar.py --abrir-llave    otevře okno pro vložení klíče bota (při vkládání není vidět)
    python telegram/conectar.py --abrir          otevře okno, kde váš mozek odpovídá na Telegramu
    python telegram/conectar.py --vincular       připraví upozornění přes stejného bota
    python telegram/conectar.py --acceso         vytvoří zástupce na ploše

Klíč zůstane uložený ve vašem počítači: ve složce Claude Code a ve vašem .env, který se nenahrává na GitHub.
Tento program ho nikdy neukazuje. Používá jen to, co je součástí Pythonu: není potřeba nic instalovat.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # Windows vypisuje v cp1252: vynutíme UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avisar  # noqa: E402  (program na upozornění, v téže složce)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Můj asistent na Telegramu"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """Prostředí se složkami, kam se instaluje Claude Code a Bun, i když je okno starší."""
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
    print("Váš bot na Telegramu vám dal klíč: číslo, dvojtečku a spoustu písmen.")
    print("Vložte ho sem dolů a stiskněte Enter. Při vkládání není vidět: je to schválně, je jen váš.\n")
    llave = getpass.getpass("Klíč bota: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nTohle nevypadá jako klíč z Telegramu. Zkopírujte ho celý z chatu s @BotFather")
        print("(začíná čísly a uprostřed má dvojtečku) a zkuste to znovu.")
        return 1
    respuesta = avisar.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nTelegram odpověděl:", respuesta.get("description"))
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
    if not avisar.leer_env().get("TELEGRAM_BOT_TOKEN"):  # pokud už jste bota na upozornění měli, zůstává, jak je
        avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nHotovo! Váš bot je @{respuesta['result'].get('username', '?')} a jeho klíč už je uložený.")
    print("Vraťte se do chatu s asistentem a řekněte mu: „klíč je vložený“.")
    return 0


def vincular():
    """Když je bot spárovaný, číslo vašeho chatu se vezme ze seznamu povolených."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("Nejdřív spárujte svůj Telegram pomocí kódu, který vám dá bot." if not permitidos else
              f"Počet lidí na seznamu bota: {len(permitidos)}. Nechte tam jen sebe pomocí /telegram:access a spusťte to znovu.")
        return 1
    env = avisar.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("V .env už máte vlastního bota na upozornění: nechávám ho, jak je.")
        return 0
    avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Upozornění jsou připravená přes stejného bota. Vyzkoušejte: python telegram/avisar.py "Dobrý den, tady váš mozek"')
    return 0


def abrir_ventana(orden, titulo):
    """Otevře viditelný terminál přímo ve složce mozku."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Otevřete terminál a napište:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("Otevřelo se vám nové okno: pokračujte tam.")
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
        print(f"Složka {carpeta} se nenašla. Zadejte jinou: --acceso <složka>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: aby rozuměl složkám s háčky a čárkami
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"Zástupce „{destino.name}“ je vytvořený v {carpeta}. Dvojklik a váš asistent odpovídá na Telegramu.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = avisar.llamar(llave, "getMe") if llave else {"ok": False}
    env = avisar.leer_env()
    pasos = [
        (bool(programa("claude")), "Claude Code v terminálu", "nainstalovat (Krok 2 ve Skillu configurar-telegram)"),
        (bool(programa("bun")), "Bun, program, který propojuje Telegram s Claudem", "nainstalovat (Krok 2 ve Skillu configurar-telegram)"),
        (complemento_instalado(), "Doplněk pro Telegram", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"Váš bot{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/conectar.py --abrir-llave" if not llave else f"Telegram odpověděl: {bot.get('description')}"),
        (bool(permitidos), "Váš Telegram je spárovaný", "python telegram/conectar.py --abrir a napsat botovi „ahoj“"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "Bot odpovídá jen vám",
         "v okně Telegramu: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Upozornění v telefonu",
         "python telegram/conectar.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"Další krok: {sigue}" if sigue else "Telegram je připravený. Otevřete ho příkazem: python telegram/conectar.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/conectar.py --llave", "Klíč vašeho bota")
    if orden == "--abrir":
        if not programa("claude"):
            print("Nejdřív nainstalujte Claude Code v terminálu (Skill configurar-telegram, Krok 2).")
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
