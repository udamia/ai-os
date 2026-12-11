"""Праща кратко известие във вашия Telegram. Ползват го задачите ви по график, когато приключат.

Употреба (на Mac пишете python3 вместо python):
    python telegram/avisar.py --configurar     първия път: записва токена и чата ви в .env
    python telegram/avisar.py "Обобщението за понеделник е готово: в trabajos/lunes.md е"
    python telegram/avisar.py --ver "текст"    показва какво би пратил, без да праща нищо
    python telegram/avisar.py --mi-chat        показва номера на вашия чат (първо пишете на бота)

Чете TELEGRAM_BOT_TOKEN и TELEGRAM_CHAT_ID от променливите на компютъра ви или от файла
.env в главната папка. .env не се качва в GitHub (в .gitignore е).
Ползвайте бот само за известия, различен от бота на канала на Claude Code: ако двата ползват
един и същ бот, Telegram не позволява да се четат съобщенията едновременно.
Никога не пишете токена в този файл. Никога не пращайте ключове или данни на клиенти.
Ползва само това, което идва с Python: не е нужно да инсталирате нищо.
"""
import getpass
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
LARGO_MAXIMO = 1000


def leer_env():
    valores = {}
    if ENV.exists():
        # utf-8-sig: Notepad понякога записва с невидим знак в началото.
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
    """Записва или заменя редовете от nuevos в .env, без да пипа останалите."""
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
            return {"ok": False, "description": "токенът не е валиден. Поискайте нов от @BotFather с /token."}
        if e.code == 409:
            return {"ok": False, "description": "този бот вече го чете друга програма (каналът на Claude Code?). Ползвайте бот само за известия."}
        return {"ok": False, "description": detalle or f"грешка {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"не успях да се свържа с Telegram ({e}). Проверете интернета."}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("Telegram не отговори както трябва:", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def configurar():
    print("Настройка на известието. Токенът не се вижда, докато го поставяте, и остава само във вашия .env.")
    token = getpass.getpass("Поставете токена на бота си за известия (даде ви го @BotFather) и натиснете Enter: ").strip()
    if not token:
        print("Не поставихте нищо. Изпълнете го пак, когато имате токена.")
        return 1
    input("Сега напишете „здравей“ на този бот от Telegram и натиснете Enter тук... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("Не намерих точно един чат. Напишете „здравей“ на бота (само вие) и го изпълнете пак.")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("Готово: записах токена и чата ви в .env. Пробвайте с: python telegram/avisar.py \"Здравей\"")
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
            print("Напишете известието в кавички след --ver.")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mi-chat":
        if not token:
            print("Във вашия .env липсва TELEGRAM_BOT_TOKEN. Изпълнете: python telegram/avisar.py --configurar")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("Не намерих съобщения. Напишете „здравей“ на бота си и го изпълнете пак.")
            return 1
        print("Номерът на вашия чат:", ", ".join(str(c) for c in chats))
        return 0
    texto = " ".join(args).strip()[:LARGO_MAXIMO]
    if not texto:
        print("Напишете известието в кавички.")
        return 1
    if ver:
        print("Бих пратил:", texto)
        print("Зареден токен:", "sí" if token else "no", "· Зареден чат:", "sí" if env.get("TELEGRAM_CHAT_ID") else "no")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print("Във вашия .env липсват TELEGRAM_BOT_TOKEN или TELEGRAM_CHAT_ID. Изпълнете: python telegram/avisar.py --configurar")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": texto})
    print("Известието е изпратено." if respuesta.get("ok") else f"Telegram не го прие: {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
