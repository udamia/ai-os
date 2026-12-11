"""Telegramのボットを、あなたのセカンドブレインにつなぎます。アシスタントがあなたと一緒に実行します（Skill configurar-telegram）。

使い方（Macではpythonの代わりにpython3と入力します）:
    python telegram/conectar.py --revisar        何ができていて、次のステップはどれかを伝えます
    python telegram/conectar.py --abrir-llave    ボットのキーを貼り付けるウィンドウを開きます（貼り付けても表示されません）
    python telegram/conectar.py --abrir          セカンドブレインがTelegramに答えるウィンドウを開きます
    python telegram/conectar.py --vincular       同じボットでお知らせが届くようにします
    python telegram/conectar.py --acceso         デスクトップにショートカットを作ります

キーはあなたのパソコンに保存されます。場所はClaude Codeのフォルダと、GitHubにアップロードされない.envです。
このプログラムがキーを表示することはありません。Pythonに入っているものだけを使います。何もインストールする必要はありません。
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # Windowsはcp1252で出力するため、UTF-8にします。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avisar  # noqa: E402  （お知らせのプログラム。この同じフォルダにあります）

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Telegramのアシスタント"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """Claude CodeとBunがインストールされるフォルダを含めた環境。古いウィンドウからでも使えます。"""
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
    print("Telegramのボットから、キーを受け取りましたね。数字、コロン、たくさんの文字でできています。")
    print("下に貼り付けて、Enterキーを押してください。貼り付けても表示されません。あなただけのものなので、わざとそうしています。\n")
    llave = getpass.getpass("ボットのキー: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nTelegramのキーの形ではないようです。@BotFatherとのチャットから、全体をコピーして")
        print("（数字で始まり、途中にコロンがあります）、もう一度試してください。")
        return 1
    respuesta = avisar.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nTelegramの返答:", respuesta.get("description"))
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
    if not avisar.leer_env().get("TELEGRAM_BOT_TOKEN"):  # お知らせ用のボットがすでにあれば、そのまま残します
        avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nできました！あなたのボットは@{respuesta['result'].get('username', '?')}で、キーは保存済みです。")
    print("アシスタントとのチャットに戻って、「キーを貼り付けました」と伝えてください。")
    return 0


def vincular():
    """ボットとペアリング済みなら、チャットの番号は許可された人の一覧からわかります。"""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("先に、ボットから届くコードでTelegramをペアリングしてください。" if not permitidos else
              f"ボットの一覧に{len(permitidos)}人います。/telegram:accessであなただけを残して、もう一度これを実行してください。")
        return 1
    env = avisar.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("お知らせ専用のボットがすでに.envにあります。そのままにします。")
        return 0
    avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('同じボットでお知らせが届くようになりました。試してみましょう: python telegram/avisar.py "こんにちは、あなたのセカンドブレインです"')
    return 0


def abrir_ventana(orden, titulo):
    """セカンドブレインのフォルダで、見える形でターミナルを開きます。"""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"ターミナルを開いて、こう入力してください:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("ウィンドウを開きました。続きはそちらでどうぞ。")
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
        print(f"フォルダ{carpeta}が見つかりませんでした。別の場所を教えてください: --acceso <フォルダ>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: 日本語の名前のフォルダでも読めるようにします
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"{carpeta}に「{destino.name}」を作りました。ダブルクリックすると、アシスタントがTelegramに答えます。")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = avisar.llamar(llave, "getMe") if llave else {"ok": False}
    env = avisar.leer_env()
    pasos = [
        (bool(programa("claude")), "ターミナルのClaude Code", "インストールします（Skill configurar-telegramのステップ2）"),
        (bool(programa("bun")), "Bun（TelegramとClaudeをつなぐプログラム）", "インストールします（Skill configurar-telegramのステップ2）"),
        (complemento_instalado(), "Telegramのプラグイン", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"あなたのボット{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/conectar.py --abrir-llave" if not llave else f"Telegramの返答: {bot.get('description')}"),
        (bool(permitidos), "Telegramのペアリング", "python telegram/conectar.py --abrirを実行し、ボットに「こんにちは」と送ります"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "ボットが答えるのはあなただけ",
         "Telegramのウィンドウで: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "スマホへのお知らせ",
         "python telegram/conectar.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"次のステップ: {sigue}" if sigue else "Telegramの準備ができました。開くには: python telegram/conectar.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/conectar.py --llave", "ボットのキー")
    if orden == "--abrir":
        if not programa("claude"):
            print("先に、ターミナルにClaude Codeをインストールしてください（Skill configurar-telegramのステップ2）。")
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
