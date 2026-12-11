"""Verbindet Ihren Telegram-Bot mit Ihrem Gehirn. Ihr Assistent führt es gemeinsam mit Ihnen aus (Skill einrichten-telegram).

Verwendung (auf dem Mac python3 statt python schreiben):
    python telegram/verbinden.py --revisar        sagt, was fertig ist und welcher Schritt als Nächstes kommt
    python telegram/verbinden.py --abrir-llave    öffnet ein Fenster zum Einfügen des Bot-Schlüssels (beim Einfügen nicht sichtbar)
    python telegram/verbinden.py --abrir          öffnet das Fenster, in dem Ihr Gehirn Telegram beantwortet
    python telegram/verbinden.py --vincular       richtet die Hinweise über denselben Bot ein
    python telegram/verbinden.py --acceso         erstellt die Verknüpfung auf dem Desktop

Der Schlüssel bleibt auf Ihrem Computer gespeichert: im Ordner von Claude Code und in Ihrer .env, die nicht zu GitHub hochgeladen wird.
Dieses Programm zeigt ihn nie an. Nutzt nur, was Python mitbringt: Es muss nichts installiert werden.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # Windows gibt in cp1252 aus: Wir erzwingen UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import benachrichtigen  # noqa: E402  (das Programm für die Hinweise, in diesem selben Ordner)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Mein Assistent in Telegram"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """Die Umgebung mit den Ordnern, in denen Claude Code und Bun installiert werden, auch wenn das Fenster älter ist."""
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
    print("Ihr Telegram-Bot hat Ihnen einen Schlüssel gegeben: eine Zahl, ein Doppelpunkt und viele Buchstaben.")
    print("Fügen Sie ihn hier unten ein und drücken Sie Enter. Er ist beim Einfügen nicht sichtbar: Das ist Absicht, er gehört nur Ihnen.\n")
    llave = getpass.getpass("Schlüssel des Bots: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nDas sieht nicht wie ein Telegram-Schlüssel aus. Kopieren Sie ihn vollständig aus dem Chat mit @BotFather")
        print("(er beginnt mit Zahlen und hat einen Doppelpunkt in der Mitte) und versuchen Sie es noch einmal.")
        return 1
    respuesta = benachrichtigen.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nTelegram hat geantwortet:", respuesta.get("description"))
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
    if not benachrichtigen.leer_env().get("TELEGRAM_BOT_TOKEN"):  # wenn Sie schon einen Bot für Hinweise hatten, bleibt er, wie er ist
        benachrichtigen.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nFertig! Ihr Bot ist @{respuesta['result'].get('username', '?')}, und sein Schlüssel ist schon gespeichert.")
    print("Gehen Sie zurück zum Chat mit Ihrem Assistenten und sagen Sie: «Ich habe den Schlüssel eingefügt».")
    return 0


def vincular():
    """Ist der Bot schon gekoppelt, kommt die Nummer Ihres Chats aus der Liste der zugelassenen Personen."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("Koppeln Sie zuerst Ihr Telegram mit dem Code, den Ihnen der Bot gibt." if not permitidos else
              f"In der Liste des Bots stehen {len(permitidos)} Personen. Lassen Sie mit /telegram:access nur Ihre stehen und führen Sie das hier noch einmal aus.")
        return 1
    env = benachrichtigen.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("Sie haben schon einen eigenen Bot für Hinweise in Ihrer .env: Ich lasse ihn, wie er ist.")
        return 0
    benachrichtigen.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Hinweise über denselben Bot eingerichtet. Probieren Sie es aus: python telegram/benachrichtigen.py "Hallo, hier ist Ihr Gehirn"')
    return 0


def abrir_ventana(orden, titulo):
    """Öffnet ein sichtbares Terminal, direkt im Ordner des Gehirns."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Öffnen Sie ein Terminal und schreiben Sie:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("Ich habe Ihnen ein Fenster geöffnet: Machen Sie dort weiter.")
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
        print(f"Ich habe den Ordner {carpeta} nicht gefunden. Nennen Sie mir einen anderen: --acceso <Ordner>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: damit Ordnernamen mit Umlauten verstanden werden
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"Ich habe «{destino.name}» in {carpeta} erstellt. Ein Doppelklick, und Ihr Assistent beantwortet Telegram.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = benachrichtigen.llamar(llave, "getMe") if llave else {"ok": False}
    env = benachrichtigen.leer_env()
    pasos = [
        (bool(programa("claude")), "Claude Code im Terminal", "installieren (Schritt 2 des Skills einrichten-telegram)"),
        (bool(programa("bun")), "Bun, das Programm, das Telegram mit Claude verbindet", "installieren (Schritt 2 des Skills einrichten-telegram)"),
        (complemento_instalado(), "Das Telegram-Plugin", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"Ihr Bot{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/verbinden.py --abrir-llave" if not llave else f"Telegram hat geantwortet: {bot.get('description')}"),
        (bool(permitidos), "Ihr Telegram gekoppelt", "python telegram/verbinden.py --abrir und dem Bot «Hallo» schreiben"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "Der Bot antwortet nur Ihnen",
         "im Telegram-Fenster: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Die Hinweise auf dem Handy",
         "python telegram/verbinden.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"Der nächste Schritt: {sigue}" if sigue else "Telegram ist bereit. Öffnen Sie es mit: python telegram/verbinden.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/verbinden.py --llave", "Der Schlüssel Ihres Bots")
    if orden == "--abrir":
        if not programa("claude"):
            print("Installieren Sie zuerst Claude Code im Terminal (Skill einrichten-telegram, Schritt 2).")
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
