"""仕事用のWhatsAppの番号が、Metaのアプリに正しくつながっているかを確認し、足りないところを仕上げます。

使い方（Macではpythonの代わりにpython3と入力します）:
    python whatsapp/revisar_conexion.py --abrir     落ち着いてできるように、ウィンドウを開きます
    python whatsapp/revisar_conexion.py             同じことを、このウィンドウでします

Metaの永続キーと、WhatsApp Business Account IDを聞きます（Skill configurar-metaのステップ5）。
キーは貼り付けても表示されず、保存もされず、このウィンドウから外に出ません。
Pythonに入っているものだけを使います。何もインストールする必要はありません。
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windowsはcp1252で出力するため、UTF-8にします。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
API = "https://graph.facebook.com/v27.0"


def llamar(metodo, ruta, llave, **datos):
    url = f"{API}/{ruta}" + ("?" + urllib.parse.urlencode(datos) if datos and metodo == "GET" else "")
    pedido = urllib.request.Request(url, method=metodo, data=urllib.parse.urlencode(datos).encode() if metodo == "POST" else None, headers={"Authorization": f"Bearer {llave}"})
    try:
        with urllib.request.urlopen(pedido, timeout=40) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            error = json.loads(e.read().decode()).get("error", {})
        except ValueError:
            error = {}
        return {"mal": "キーの期限が切れているか、途中までしかありません。新しいキーを作ってください（Skill configurar-metaのステップ5）。" if error.get("code") == 190
                else error.get("message") or f"エラー {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"Metaに接続できませんでした（{e}）。インターネットを確認してください。"}


def activar(llave, numero, preguntar):
    """自分の番号を有効にするのは一度だけです。本人が選ぶ6桁のPINを使います。"""
    print("\nこの番号は有効にできます。6桁のPINを選んで、メモしておいてください。ずっとあなたのものです。")
    pin = preguntar("6桁のPIN（あとにするならEnter）: ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("このままにします。いつでも、もう一度これを実行してください。")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ Metaの返答:", r.get("mal", r))
        return False
    print("✅ 番号が有効になりました")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ Metaの返答:", numeros["mal"])
        return 1
    print("✅ キーは使えます。WhatsAppのアカウントも見えています")
    if not numeros.get("data"):
        print("⬜ そのアカウントには、まだ番号がありません。WhatsApp > API Setup > Add phone numberで追加してください")
        return 1
    for n in numeros["data"]:
        print(f"✅ 番号: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ Metaの返答:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "あなたのアプリ") for a in unidas.get("data", [])]
    if nombres:
        print("✅ メッセージの届き先:", ", ".join(nombres))
        return 0
    print("\n最後のひと手間です。メッセージがn8nに届くように、あなたのアプリと番号をつなぎます。")
    if preguntar("今つなぎますか？「はい」と入力して、Enterキーを押してください: ").strip().lower() not in ("si", "sí", "s"):
        print("このままにします。いつでも、もう一度これを実行してください。")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ Metaの返答:", r.get("mal", r))
        return 1
    print("✅ できました。これからはメッセージがあなたのアプリに届きます。仕事用の番号にメッセージを送って試してください。")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import conectar
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/revisar_conexion.py", "WhatsAppとMeta")
    cuenta = input("WhatsApp Business Account ID（数字だけ）: ").strip()
    if not cuenta.isdigit():
        print("これは数字だけの情報です。Metaのアプリにあります: WhatsApp > API Setup。")
        return 1
    llave = getpass.getpass("Metaの永続キー（貼り付けても表示されません）: ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
