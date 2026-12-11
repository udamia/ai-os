"""Rövid értesítést küld a Telegramodra. Az ütemezett feladataid használják, amikor végeznek.

Használat (Macen python helyett python3-at írj):
    python telegram/avisar.py --configurar     első alkalommal: elmenti a kulcsot és a csevegésed számát a .env fájlba
    python telegram/avisar.py "Kész a hétfői összefoglaló: a trabajos/lunes.md fájlban van"
    python telegram/avisar.py --ver "szöveg"    megmutatja, mit küldene, de nem küld el semmit
    python telegram/avisar.py --mi-chat        megmutatja a csevegésed számát (előtte írj a botnak)

A TELEGRAM_BOT_TOKEN és a TELEGRAM_CHAT_ID értékét a számítógéped változóiból vagy a fő mappa
.env fájljából olvassa. A .env nem kerül fel a GitHubra (benne van a .gitignore-ban).
Az értesítésekhez külön botot használj, ne a Claude Code csatornájának botját: ha mindkettő
ugyanazt a botot használja, a Telegram nem engedi, hogy egyszerre olvassák az üzeneteket.
Soha ne írd bele a kulcsot ebbe a fájlba. Soha ne küldj jelszót vagy ügyféladatot.
Csak azt használja, ami a Pythonban eleve benne van: semmit nem kell telepíteni.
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
        # utf-8-sig: a Jegyzettömb néha egy láthatatlan jelet tesz a fájl elejére.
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
    """Beírja vagy lecseréli a megadott sorokat a .env fájlban, a többihez nem nyúl."""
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
            return {"ok": False, "description": "a kulcs nem érvényes. Kérj újat a @BotFather-től a /token paranccsal."}
        if e.code == 409:
            return {"ok": False, "description": "ezt a botot már egy másik program olvassa (talán a Claude Code csatornája?). Az értesítésekhez használj külön botot."}
        return {"ok": False, "description": detalle or f"hiba: {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"nem tudtam csatlakozni a Telegramhoz ({e}). Nézd meg, van-e internet."}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("A Telegram nem jól válaszolt:", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def configurar():
    print("Az értesítés beállítása. A kulcs beillesztés közben nem látszik, és csak a .env fájlodban marad.")
    token = getpass.getpass("Illeszd be az értesítő botod kulcsát (a @BotFather-től kaptad), és nyomj Entert: ").strip()
    if not token:
        print("Nem illesztettél be semmit. Futtasd újra, ha meglesz a kulcs.")
        return 1
    input("Most írd meg Telegramon ennek a botnak, hogy „szia”, aztán nyomj itt Entert... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("Nem pontosan egy csevegést találtam. Írd meg a botnak, hogy „szia” (csak te), és futtasd újra.")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("Kész: elmentettem a kulcsot és a csevegésed számát a .env fájlba. Próbáld ki így: python telegram/avisar.py \"Szia\"")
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
            print("Írd be az értesítést idézőjelek között a --ver után.")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mi-chat":
        if not token:
            print("Hiányzik a TELEGRAM_BOT_TOKEN a .env fájlodból. Futtasd: python telegram/avisar.py --configurar")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("Nem találtam üzenetet. Írd meg a botodnak, hogy „szia”, és futtasd újra.")
            return 1
        print("A csevegésed száma:", ", ".join(str(c) for c in chats))
        return 0
    texto = " ".join(args).strip()[:LARGO_MAXIMO]
    if not texto:
        print("Írd be az értesítést idézőjelek között.")
        return 1
    if ver:
        print("Ezt küldené:", texto)
        print("Kulcs megadva:", "igen" if token else "nem", "· Csevegés megadva:", "igen" if env.get("TELEGRAM_CHAT_ID") else "nem")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print("Hiányzik a TELEGRAM_BOT_TOKEN vagy a TELEGRAM_CHAT_ID a .env fájlodból. Futtasd: python telegram/avisar.py --configurar")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": texto})
    print("Értesítés elküldve." if respuesta.get("ok") else f"A Telegram nem fogadta el: {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
