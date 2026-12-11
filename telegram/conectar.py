"""Telegram botunuzu beyninize bağlar. Asistanınız onu sizinle birlikte çalıştırır (Skill configurar-telegram).

Kullanım (Mac'te python yerine python3 yazın):
    python telegram/conectar.py --revisar        neyin hazır olduğunu ve sıradaki adımı söyler
    python telegram/conectar.py --abrir-llave    botun anahtarını yapıştırmak için bir pencere açar (yapıştırırken görünmez)
    python telegram/conectar.py --abrir          beyninizin Telegram'a cevap verdiği pencereyi açar
    python telegram/conectar.py --vincular       bildirimleri aynı botla hazırlar
    python telegram/conectar.py --acceso         Masaüstünde kısayol oluşturur

Anahtar bilgisayarınızda saklanır: Claude Code klasöründe ve GitHub'a yüklenmeyen .env dosyanızda.
Bu program onu asla göstermez. Yalnızca Python ile gelenleri kullanır: hiçbir şey kurmanız gerekmez.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # Windows cp1252 ile yazar: UTF-8'i zorunlu kılıyoruz.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avisar  # noqa: E402  (bildirim programı, aynı klasörde)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Telegram'daki asistanım"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """Pencere eski olsa bile Claude Code ve Bun'un kurulduğu klasörleri içeren ortam."""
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
    print("Telegram botunuz size bir anahtar verdi: bir sayı, iki nokta üst üste ve bir sürü harf.")
    print("Aşağıya yapıştırıp Enter'a basın. Yapıştırırken görünmez: bilerek böyle, yalnızca size ait.\n")
    llave = getpass.getpass("Botun anahtarı: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nBu, Telegram anahtarına benzemiyor. @BotFather sohbetinden tamamını kopyalayın")
        print("(rakamlarla başlar ve ortasında iki nokta üst üste vardır) ve yeniden deneyin.")
        return 1
    respuesta = avisar.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nTelegram'ın cevabı:", respuesta.get("description"))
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
    if not avisar.leer_env().get("TELEGRAM_BOT_TOKEN"):  # bildirimler için zaten bir botunuz varsa olduğu gibi kalır
        avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nHazır! Botunuz @{respuesta['result'].get('username', '?')} ve anahtarı kaydedildi.")
    print("Asistanınızla sohbete dönüp şunu söyleyin: “anahtarı yapıştırdım”.")
    return 0


def vincular():
    """Bot eşleştirildiyse sohbetinizin numarası izin verilenler listesinden alınır."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("Önce Telegram'ınızı botun verdiği kodla eşleştirin." if not permitidos else
              f"Botun listesinde {len(permitidos)} kişi var. /telegram:access ile yalnızca kendinizi bırakıp bunu yeniden çalıştırın.")
        return 1
    env = avisar.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print(".env dosyanızda bildirimler için kendi botunuz var: olduğu gibi bırakıyorum.")
        return 0
    avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Bildirimler aynı botla hazır. Deneyin: python telegram/avisar.py "Merhaba, ben beyninizim"')
    return 0


def abrir_ventana(orden, titulo):
    """Beynin klasöründe, görünür bir terminal açar."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Bir terminal açıp şunu yazın:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("Size bir pencere açtım: oradan devam edin.")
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
        print(f"{carpeta} klasörünü bulamadım. Başka bir klasör verin: --acceso <klasör>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: adında ı, ş, ğ gibi harfler olan klasörleri de anlasın diye
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"“{destino.name}” kısayolunu oluşturdum: {carpeta}. Çift tıklayın, asistanınız Telegram'a cevap versin.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = avisar.llamar(llave, "getMe") if llave else {"ok": False}
    env = avisar.leer_env()
    pasos = [
        (bool(programa("claude")), "Terminalde Claude Code", "kurun (Skill configurar-telegram, Adım 2)"),
        (bool(programa("bun")), "Telegram ile Claude'u birleştiren program Bun", "kurun (Skill configurar-telegram, Adım 2)"),
        (complemento_instalado(), "Telegram eklentisi", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"Botunuz{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/conectar.py --abrir-llave" if not llave else f"Telegram'ın cevabı: {bot.get('description')}"),
        (bool(permitidos), "Telegram'ınız eşleşti", "python telegram/conectar.py --abrir, sonra bota “merhaba” yazın"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "Bot yalnızca size cevap veriyor",
         "Telegram penceresinde: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Telefonunuza gelen bildirimler",
         "python telegram/conectar.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"Sıradaki adım: {sigue}" if sigue else "Telegram hazır. Şununla açın: python telegram/conectar.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/conectar.py --llave", "Botunuzun anahtarı")
    if orden == "--abrir":
        if not programa("claude"):
            print("Önce terminale Claude Code'u kurun (Skill configurar-telegram, Adım 2).")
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
