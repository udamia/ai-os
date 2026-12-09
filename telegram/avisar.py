"""Pošle krátké upozornění na váš Telegram. Používají ho vaše naplánované úkoly, když skončí.

Použití (na Macu pište python3 místo python):
    python telegram/avisar.py --configurar     poprvé: uloží token a váš chat do .env
    python telegram/avisar.py "Shrnutí na pondělí je hotové: je v trabajos/lunes.md"
    python telegram/avisar.py --ver "text"     ukáže, co by poslal, aniž by cokoli poslal
    python telegram/avisar.py --mi-chat        ukáže číslo vašeho chatu (nejdřív botovi napište)

Čte TELEGRAM_BOT_TOKEN a TELEGRAM_CHAT_ID z proměnných vašeho počítače nebo ze souboru
.env v hlavní složce. Soubor .env se nenahrává na GitHub (je v .gitignore).
Používejte bota jen na upozornění, jiného než bota kanálu Claude Code: pokud oba používají
stejného bota, Telegram jim nedovolí číst zprávy současně.
Token do tohoto souboru nikdy nepište. Nikdy neposílejte klíče ani údaje zákazníků.
Používá jen to, co je součástí Pythonu: nemusíte nic instalovat.
"""
import getpass
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows tiskne v cp1250/cp1252 a zasekne se na českých písmenech: vynutíme UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
LARGO_MAXIMO = 1000


def leer_env():
    valores = {}
    if ENV.exists():
        # utf-8-sig: Poznámkový blok někdy ukládá s neviditelnou značkou na začátku.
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
    """Zapíše nebo nahradí řádky z nuevos v .env, ostatních se nedotkne."""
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
            return {"ok": False, "description": "token není platný. Požádejte @BotFather o nový příkazem /token."}
        if e.code == 409:
            return {"ok": False, "description": "toho bota už čte jiný program (kanál Claude Code?). Používejte bota jen na upozornění."}
        return {"ok": False, "description": detalle or f"chyba {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"Nepodařilo se připojit k Telegramu ({e}). Zkontrolujte internet."}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("Telegram neodpověděl, jak má:", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def configurar():
    print("Nastavení upozornění. Token je při vkládání skrytý a zůstane jen ve vašem .env.")
    token = getpass.getpass("Vložte token svého bota na upozornění (dal vám ho @BotFather) a stiskněte Enter: ").strip()
    if not token:
        print("Nic jste nevložili. Spusťte to znovu, až budete mít token.")
        return 1
    input("Teď napište tomu botovi z Telegramu „ahoj“ a tady stiskněte Enter... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("Nenašel jsem právě jeden chat. Napište botovi „ahoj“ (jen vy) a spusťte to znovu.")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("Hotovo: token a váš chat jsem uložil do .env. Vyzkoušejte to: python telegram/avisar.py \"Ahoj\"")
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
            print("Za --ver napište upozornění v uvozovkách.")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mi-chat":
        if not token:
            print("Ve vašem .env chybí TELEGRAM_BOT_TOKEN. Spusťte: python telegram/avisar.py --configurar")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("Nenašel jsem žádné zprávy. Napište svému botovi „ahoj“ a spusťte to znovu.")
            return 1
        print("Číslo vašeho chatu:", ", ".join(str(c) for c in chats))
        return 0
    texto = " ".join(args).strip()[:LARGO_MAXIMO]
    if not texto:
        print("Napište upozornění v uvozovkách.")
        return 1
    if ver:
        print("Poslal bych:", texto)
        print("Token načtený:", "ano" if token else "ne", "· Chat načtený:", "ano" if env.get("TELEGRAM_CHAT_ID") else "ne")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print("Ve vašem .env chybí TELEGRAM_BOT_TOKEN nebo TELEGRAM_CHAT_ID. Spusťte: python telegram/avisar.py --configurar")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": texto})
    print("Upozornění odesláno." if respuesta.get("ok") else f"Telegram ho nepřijal: {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
