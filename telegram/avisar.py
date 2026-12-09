"""Telegram'ınıza kısa bir bildirim gönderir. Zamanlanmış görevleriniz bittiklerinde bunu kullanır.

Kullanım (Mac'te python yerine python3 yazın):
    python telegram/avisar.py --configurar     ilk sefer: token'ı ve sohbetinizi .env içine kaydeder
    python telegram/avisar.py "Pazartesi özeti hazır: trabajos/lunes.md içinde"
    python telegram/avisar.py --ver "metin"    hiçbir şey göndermeden ne göndereceğini gösterir
    python telegram/avisar.py --mi-chat        sohbet numaranızı gösterir (önce bota yazın)

TELEGRAM_BOT_TOKEN ve TELEGRAM_CHAT_ID değerlerini bilgisayarınızın değişkenlerinden ya da
ana klasördeki .env dosyasından okur. .env GitHub'a yüklenmez (.gitignore içindedir).
Claude Code kanalının botundan farklı, yalnızca bildirimler için bir bot kullanın: ikisi aynı
botu kullanırsa Telegram mesajları aynı anda okumalarına izin vermez.
Token'ı asla bu dosyaya yazmayın. Asla anahtar ya da müşteri bilgisi göndermeyin.
Yalnızca Python ile gelenleri kullanır: hiçbir şey kurmanız gerekmez.
"""
import getpass
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows cp1252 ile yazdırır ve Türkçe harflerde takılır: UTF-8'e zorluyoruz.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
LARGO_MAXIMO = 1000


def leer_env():
    valores = {}
    if ENV.exists():
        # utf-8-sig: Not Defteri bazen başa görünmez bir işaretle kaydeder.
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
    """nuevos içindeki satırları .env içine yazar ya da değiştirir, diğerlerine dokunmaz."""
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
            return {"ok": False, "description": "token geçerli değil. @BotFather'dan /token ile yenisini isteyin."}
        if e.code == 409:
            return {"ok": False, "description": "o botu zaten başka bir program okuyor (Claude Code kanalı mı?). Yalnızca bildirimler için bir bot kullanın."}
        return {"ok": False, "description": detalle or f"error {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"Telegram'a bağlanamadım ({e}). İnternetinizi kontrol edin."}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("Telegram düzgün cevap vermedi:", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def configurar():
    print("Bildirim kurulumu. Token yapıştırırken gizlenir ve yalnızca .env dosyanızda kalır.")
    token = getpass.getpass("Bildirim botunuzun token'ını yapıştırın (@BotFather verdi) ve Enter'a basın: ").strip()
    if not token:
        print("Hiçbir şey yapıştırmadınız. Token elinizdeyken yeniden çalıştırın.")
        return 1
    input("Şimdi Telegram'dan o bota “merhaba” yazın ve burada Enter'a basın... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("Tam olarak bir sohbet bulamadım. Bota “merhaba” yazın (yalnızca siz) ve yeniden çalıştırın.")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("Tamam: token ve sohbetiniz .env içine kaydedildi. Şununla deneyin: python telegram/avisar.py \"Merhaba\"")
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
            print("--ver sonrasına bildirimi tırnak içinde yazın.")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mi-chat":
        if not token:
            print(".env dosyanızda TELEGRAM_BOT_TOKEN eksik. Şunu çalıştırın: python telegram/avisar.py --configurar")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("Hiç mesaj bulamadım. Botunuza “merhaba” yazın ve yeniden çalıştırın.")
            return 1
        print("Sohbet numaranız:", ", ".join(str(c) for c in chats))
        return 0
    texto = " ".join(args).strip()[:LARGO_MAXIMO]
    if not texto:
        print("Bildirimi tırnak içinde yazın.")
        return 1
    if ver:
        print("Göndereceğim:", texto)
        print("Token yüklü:", "evet" if token else "hayır", "· Sohbet yüklü:", "evet" if env.get("TELEGRAM_CHAT_ID") else "hayır")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print(".env dosyanızda TELEGRAM_BOT_TOKEN ya da TELEGRAM_CHAT_ID eksik. Şunu çalıştırın: python telegram/avisar.py --configurar")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": texto})
    print("Bildirim gönderildi." if respuesta.get("ok") else f"Telegram kabul etmedi: {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
