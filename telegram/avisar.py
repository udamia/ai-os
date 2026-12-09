"""Telegramに短いお知らせを送ります。定期タスクが終わったときに使います。

使い方（Macではpythonの代わりにpython3と入力します）:
    python telegram/avisar.py --configurar     最初の1回: トークンとあなたのチャットを.envに保存します
    python telegram/avisar.py "月曜日のまとめができました: trabajos/lunes.mdにあります"
    python telegram/avisar.py --ver "文章"     何も送らずに、何を送るかだけ表示します
    python telegram/avisar.py --mi-chat        あなたのチャット番号を表示します（先にボットにメッセージを送ってください）

TELEGRAM_BOT_TOKENとTELEGRAM_CHAT_IDを、パソコンの環境変数か、メインのフォルダの
.envファイルから読みます。.envはGitHubにアップロードされません（.gitignoreに入っています）。
お知らせ専用のボットを使い、Claude Codeのチャンネル用のボットとは分けてください。両方が同じ
ボットを使うと、Telegramは同時にメッセージを読ませてくれません。
このファイルにトークンを書かないでください。キーやお客様のデータは絶対に送らないでください。
Pythonに最初から入っているものだけを使うので、何もインストールする必要はありません。
"""
import getpass
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windowsは文字コードの違うコンソールに表示します。日本語で止まらないよう、UTF-8にそろえます。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
LARGO_MAXIMO = 1000


def leer_env():
    valores = {}
    if ENV.exists():
        # utf-8-sig: メモ帳は、先頭に見えない印をつけて保存することがあります。
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                clave, valor = linea.split("=", 1)
                valores[clave.strip()] = valor.strip().strip('"').strip("'")
    for clave in ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"):
        if os.environ.get(clave):
            valores[clave] = os.environ[clave]
    return valores


def guardar_env(nuevos):
    """nuevosの行を.envに書くか置き換えます。ほかの行にはさわりません。"""
    lineas = ENV.read_text(encoding="utf-8-sig").splitlines() if ENV.exists() else []
    pendientes = dict(nuevos)
    salida = []
    for linea in lineas:
        clave = linea.split("=", 1)[0].strip() if "=" in linea and not linea.strip().startswith("#") else None
        if clave in pendientes:
            salida.append(f"{clave}={pendientes.pop(clave)}")
        else:
            salida.append(linea)
    salida += [f"{k}={v}" for k, v in pendientes.items()]
    ENV.write_text("\n".join(salida) + "\n", encoding="utf-8")


def llamar(token, metodo, datos=None):
    url = f"https://api.telegram.org/bot{token}/{metodo}"
    cuerpo = urllib.parse.urlencode(datos).encode() if datos else None
    try:
        with urllib.request.urlopen(url, data=cuerpo, timeout=20) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            detalle = json.loads(e.read().decode()).get("description", "")
        except ValueError:
            detalle = ""
        if e.code == 401:
            return {"ok": False, "description": "トークンが無効です。@BotFatherに/tokenで新しいものをもらってください。"}
        if e.code == 409:
            return {"ok": False, "description": "別のプログラムがすでにそのボットを読んでいます（Claude Codeのチャンネル？）。お知らせ専用のボットを使ってください。"}
        return {"ok": False, "description": detalle or f"エラー{e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"Telegramに接続できませんでした（{e}）。インターネットを確認してください。"}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("Telegramから正しい答えがありませんでした:", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def configurar():
    print("お知らせの設定です。トークンは貼り付けている間は表示されず、あなたの.envにだけ保存されます。")
    token = getpass.getpass("お知らせ用ボットのトークン（@BotFatherがくれたもの）を貼り付けて、Enterを押してください: ").strip()
    if not token:
        print("何も貼り付けられていません。トークンが手元にあるときに、もう一度実行してください。")
        return 1
    input("次に、Telegramからそのボットに「こんにちは」と送り、ここでEnterを押してください... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("チャットがちょうど1つ見つかりませんでした。ボットに「こんにちは」と送り（あなただけが）、もう一度実行してください。")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("完了: トークンとあなたのチャットを.envに保存しました。テスト: python telegram/avisar.py \"こんにちは\"")
    return 0


def main(args):
    if not args:
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        return configurar()
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
        if not args:
            print("--verのあとに、お知らせの文章を引用符でかこんで書いてください。")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mi-chat":
        if not token:
            print(".envにTELEGRAM_BOT_TOKENがありません。実行してください: python telegram/avisar.py --configurar")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("メッセージが見つかりません。ボットに「こんにちは」と送り、もう一度実行してください。")
            return 1
        print("あなたのチャット番号:", ", ".join(str(c) for c in chats))
        return 0
    texto = " ".join(args).strip()[:LARGO_MAXIMO]
    if not texto:
        print("お知らせの文章を引用符でかこんで書いてください。")
        return 1
    if ver:
        print("送る予定の文章:", texto)
        print("トークン:", "あり" if token else "なし", "· チャット:", "あり" if env.get("TELEGRAM_CHAT_ID") else "なし")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print(".envにTELEGRAM_BOT_TOKENかTELEGRAM_CHAT_IDがありません。実行してください: python telegram/avisar.py --configurar")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": texto})
    print("お知らせを送りました。" if respuesta.get("ok") else f"Telegramが受けつけませんでした: {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
