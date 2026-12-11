"""Συνδέει το bot σας στο Telegram με τον εγκέφαλό σας. Το τρέχει ο βοηθός σας μαζί σας (Skill configurar-telegram).

Χρήση (σε Mac, γράψτε python3 αντί για python):
    python telegram/conectar.py --revisar        λέει τι είναι έτοιμο και ποιο είναι το επόμενο βήμα
    python telegram/conectar.py --abrir-llave    ανοίγει ένα παράθυρο για να επικολλήσετε το κλειδί του bot (δεν φαίνεται όταν το επικολλάτε)
    python telegram/conectar.py --abrir          ανοίγει το παράθυρο όπου ο εγκέφαλός σας απαντά στο Telegram
    python telegram/conectar.py --vincular       ετοιμάζει τις ειδοποιήσεις με το ίδιο bot
    python telegram/conectar.py --acceso         δημιουργεί τη συντόμευση στην Επιφάνεια εργασίας

Το κλειδί μένει αποθηκευμένο στον υπολογιστή σας: στον φάκελο του Claude Code και στο .env σας, που δεν ανεβαίνει στο GitHub.
Αυτό το πρόγραμμα δεν το δείχνει ποτέ. Χρησιμοποιεί μόνο ό,τι έχει η Python: δεν χρειάζεται να εγκαταστήσετε τίποτα.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # Τα Windows τυπώνουν σε cp1252: επιβάλλουμε UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avisar  # noqa: E402  (το πρόγραμμα των ειδοποιήσεων, σε αυτόν τον ίδιο φάκελο)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Ο βοηθός μου στο Telegram"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """Το περιβάλλον με τους φακέλους όπου εγκαθίστανται το Claude Code και το Bun, ακόμη κι αν το παράθυρο είναι παλιό."""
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
    print("Το bot σας στο Telegram σάς έδωσε ένα κλειδί: έναν αριθμό, μια άνω-κάτω τελεία και πολλά γράμματα.")
    print("Επικολλήστε το εδώ κάτω και πατήστε Enter. Δεν φαίνεται όταν το επικολλάτε: είναι επίτηδες έτσι, είναι μόνο δικό σας.\n")
    llave = getpass.getpass("Κλειδί του bot: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nΑυτό δεν έχει τη μορφή κλειδιού του Telegram. Αντιγράψτε το ολόκληρο από τη συνομιλία με το @BotFather")
        print("(ξεκινά με αριθμούς και έχει άνω-κάτω τελεία στη μέση) και δοκιμάστε ξανά.")
        return 1
    respuesta = avisar.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nΤο Telegram απάντησε:", respuesta.get("description"))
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
    if not avisar.leer_env().get("TELEGRAM_BOT_TOKEN"):  # αν είχατε ήδη bot για ειδοποιήσεις, μένει όπως είναι
        avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nΈτοιμο! Το bot σας είναι το @{respuesta['result'].get('username', '?')} και το κλειδί του αποθηκεύτηκε.")
    print("Επιστρέψτε στη συνομιλία με τον βοηθό σας και πείτε: «επικόλλησα το κλειδί».")
    return 0


def vincular():
    """Με το bot ήδη συζευγμένο, ο αριθμός της συνομιλίας σας βγαίνει από τη λίστα των επιτρεπόμενων."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("Πρώτα κάντε σύζευξη του Telegram σας με τον κωδικό που σας δίνει το bot." if not permitidos else
              f"Υπάρχουν {len(permitidos)} άτομα στη λίστα του bot. Αφήστε μόνο το δικό σας με το /telegram:access και τρέξτε το ξανά.")
        return 1
    env = avisar.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("Έχετε ήδη δικό σας bot για ειδοποιήσεις στο .env: το αφήνω όπως είναι.")
        return 0
    avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Οι ειδοποιήσεις είναι έτοιμες με το ίδιο bot. Δοκιμάστε: python telegram/avisar.py "Γεια σας, είμαι ο εγκέφαλός σας"')
    return 0


def abrir_ventana(orden, titulo):
    """Ανοίγει ένα τερματικό σε κοινή θέα, μέσα στον φάκελο του εγκεφάλου."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Ανοίξτε ένα τερματικό και γράψτε:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("Σας άνοιξα ένα παράθυρο: συνεχίστε εκεί.")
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
        print(f"Δεν βρήκα τον φάκελο {carpeta}. Δώστε μου άλλον: --acceso <φάκελος>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: για να καταλαβαίνει έναν φάκελο με ελληνικά γράμματα
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"Δημιούργησα το «{destino.name}» στο {carpeta}. Διπλό κλικ και ο βοηθός σας απαντά στο Telegram.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = avisar.llamar(llave, "getMe") if llave else {"ok": False}
    env = avisar.leer_env()
    pasos = [
        (bool(programa("claude")), "Το Claude Code στο τερματικό", "εγκατάσταση (Βήμα 2 της Skill configurar-telegram)"),
        (bool(programa("bun")), "Το Bun, το πρόγραμμα που ενώνει το Telegram με το Claude", "εγκατάσταση (Βήμα 2 της Skill configurar-telegram)"),
        (complemento_instalado(), "Το πρόσθετο του Telegram", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"Το bot σας{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/conectar.py --abrir-llave" if not llave else f"Το Telegram απάντησε: {bot.get('description')}"),
        (bool(permitidos), "Το Telegram σας συζευγμένο", "python telegram/conectar.py --abrir, και γράψτε «γεια» στο bot"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "Το bot απαντά μόνο σε εσάς",
         "στο παράθυρο του Telegram: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Οι ειδοποιήσεις στο κινητό",
         "python telegram/conectar.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"Το επόμενο βήμα: {sigue}" if sigue else "Το Telegram είναι έτοιμο. Ανοίξτε το με: python telegram/conectar.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/conectar.py --llave", "Το κλειδί του bot σας")
    if orden == "--abrir":
        if not programa("claude"):
            print("Πρώτα εγκαταστήστε το Claude Code στο τερματικό (Skill configurar-telegram, Βήμα 2).")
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
