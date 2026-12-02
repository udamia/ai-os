"""Sends a short alert to your Telegram. Your scheduled tasks use it when they finish.

Usage (on Mac, type python3 instead of python):
    python telegram/avisar.py --configurar     the first time: saves the token and your chat in the .env
    python telegram/avisar.py "Monday summary ready: it's in trabajos/lunes.md"
    python telegram/avisar.py --ver "text"     shows what it would send, without sending anything
    python telegram/avisar.py --mi-chat        shows your chat number (write to the bot first)

It reads TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID from your computer's variables or from the
.env file in the main folder. The .env is not uploaded to GitHub (it is in .gitignore).
Use a bot only for alerts, different from the Claude Code channel bot: if both use the
same bot, Telegram doesn't let them read the messages at the same time.
Never write the token in this file. Never send keys or client data.
It only uses what comes with Python: you don't need to install anything.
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
        # utf-8-sig: Notepad sometimes saves with an invisible mark at the beginning.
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
    """Writes or replaces the lines in nuevos in the .env, without touching the others."""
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
            return {"ok": False, "description": "the token is not valid. Ask @BotFather for a new one with /token."}
        if e.code == 409:
            return {"ok": False, "description": "another program is already reading that bot (the Claude Code channel?). Use a bot only for alerts."}
        return {"ok": False, "description": detalle or f"error {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"I couldn't connect to Telegram ({e}). Check your internet."}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("Telegram didn't answer properly:", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def configurar():
    print("Alert setup. The token is hidden while you paste it and it stays only in your .env.")
    token = getpass.getpass("Paste the token of your alerts bot (@BotFather gave it to you) and press Enter: ").strip()
    if not token:
        print("You didn't paste anything. Run it again when you have the token.")
        return 1
    input("Now write «hello» to that bot from Telegram and press Enter here... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("I didn't find exactly one chat. Write «hello» to the bot (only you) and run it again.")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("Done: I saved the token and your chat in the .env. Test it with: python telegram/avisar.py \"Hello\"")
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
            print("Write the alert in quotes after --ver.")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mi-chat":
        if not token:
            print("TELEGRAM_BOT_TOKEN is missing in your .env. Run: python telegram/avisar.py --configurar")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("I didn't find any messages. Write «hello» to your bot and run it again.")
            return 1
        print("Your chat number:", ", ".join(str(c) for c in chats))
        return 0
    texto = " ".join(args).strip()[:LARGO_MAXIMO]
    if not texto:
        print("Write the alert in quotes.")
        return 1
    if ver:
        print("I would send:", texto)
        print("Token loaded:", "yes" if token else "no", "· Chat loaded:", "yes" if env.get("TELEGRAM_CHAT_ID") else "no")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print("TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID is missing in your .env. Run: python telegram/avisar.py --configurar")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": texto})
    print("Alert sent." if respuesta.get("ok") else f"Telegram didn't accept it: {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
