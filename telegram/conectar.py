"""Collega il tuo bot di Telegram con il tuo cervello. Lo esegue il tuo assistente insieme a te (Skill configurar-telegram).

Uso (su Mac, scrivi python3 invece di python):
    python telegram/conectar.py --revisar        dice cosa è pronto e qual è il passo successivo
    python telegram/conectar.py --abrir-llave    apre una finestra per incollare la chiave del bot (non si vede mentre la incolli)
    python telegram/conectar.py --abrir          apre la finestra dove il tuo cervello risponde su Telegram
    python telegram/conectar.py --vincular       prepara gli avvisi con lo stesso bot
    python telegram/conectar.py --acceso         crea il collegamento sul Desktop

La chiave resta salvata sul tuo computer: nella cartella di Claude Code e nel tuo .env, che non si carica su GitHub.
Questo programma non la mostra mai. Usa solo quello che viene con Python: non devi installare niente.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # Windows stampa in cp1252: forziamo UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avisar  # noqa: E402  (il programma degli avvisi, in questa stessa cartella)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Il mio assistente su Telegram"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """L'ambiente con le cartelle dove si installano Claude Code e Bun, anche se la finestra è vecchia."""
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
    print("Il tuo bot di Telegram ti ha dato una chiave: un numero, due punti e molte lettere.")
    print("Incollala qui sotto e premi Invio. Non si vede mentre la incolli: è fatto apposta, è solo tua.\n")
    llave = getpass.getpass("Chiave del bot: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nQuesta non ha la forma di una chiave di Telegram. Copiala intera dalla chat di @BotFather")
        print("(inizia con dei numeri e ha due punti in mezzo) e riprova.")
        return 1
    respuesta = avisar.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nTelegram ha risposto:", respuesta.get("description"))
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
    if not avisar.leer_env().get("TELEGRAM_BOT_TOKEN"):  # se avevi già un bot per gli avvisi, resta com'è
        avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nFatto! Il tuo bot è @{respuesta['result'].get('username', '?')} e la sua chiave è già salvata.")
    print("Torna alla chat con il tuo assistente e digli: «ho incollato la chiave».")
    return 0


def vincular():
    """Con il bot già abbinato, il numero della tua chat si legge dall'elenco di chi è autorizzato."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("Prima abbina il tuo Telegram con il codice che ti dà il bot." if not permitidos else
              f"Ci sono {len(permitidos)} persone nell'elenco del bot. Lascia solo la tua con /telegram:access ed esegui di nuovo questo.")
        return 1
    env = avisar.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("Hai già un bot per gli avvisi nel tuo .env: lo lascio com'è.")
        return 0
    avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Avvisi pronti con lo stesso bot. Provalo: python telegram/avisar.py "Ciao, sono il tuo cervello"')
    return 0


def abrir_ventana(orden, titulo):
    """Apre un terminale in vista, posizionato nella cartella del cervello."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Apri un terminale e scrivi:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("Ti ho aperto una finestra: continua lì.")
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
        print(f"Non ho trovato la cartella {carpeta}. Passamene un'altra: --acceso <carpeta>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: perché capisca una cartella con lettere accentate
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"Ho creato «{destino.name}» in {carpeta}. Doppio clic e il tuo assistente risponde su Telegram.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = avisar.llamar(llave, "getMe") if llave else {"ok": False}
    env = avisar.leer_env()
    pasos = [
        (bool(programa("claude")), "Claude Code nel terminale", "installarlo (Passo 2 della Skill configurar-telegram)"),
        (bool(programa("bun")), "Bun, il programma che unisce Telegram e Claude", "installarlo (Passo 2 della Skill configurar-telegram)"),
        (complemento_instalado(), "Il plugin di Telegram", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"Il tuo bot{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/conectar.py --abrir-llave" if not llave else f"Telegram ha risposto: {bot.get('description')}"),
        (bool(permitidos), "Il tuo Telegram abbinato", "python telegram/conectar.py --abrir, e scrivere «ciao» al bot"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "Il bot risponde solo a te",
         "nella finestra di Telegram: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Gli avvisi sul telefono",
         "python telegram/conectar.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"Il passo successivo: {sigue}" if sigue else "Telegram è pronto. Aprilo con: python telegram/conectar.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/conectar.py --llave", "La chiave del tuo bot")
    if orden == "--abrir":
        if not programa("claude"):
            print("Prima installa Claude Code nel terminale (Skill configurar-telegram, Passo 2).")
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
