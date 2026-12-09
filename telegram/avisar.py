"""Manda un avviso breve al tuo Telegram. Lo usano le tue attività programmate quando finiscono.

Uso (su Mac, scrivi python3 invece di python):
    python telegram/avisar.py --configurar     la prima volta: salva il token e la tua chat nel .env
    python telegram/avisar.py "Riassunto del lunedì pronto: è in trabajos/lunes.md"
    python telegram/avisar.py --ver "testo"    mostra cosa manderebbe, senza mandare niente
    python telegram/avisar.py --mi-chat        mostra il numero della tua chat (prima scrivi al bot)

Legge TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID dalle variabili del tuo computer o dal file
.env della cartella principale. Il .env non si carica su GitHub (è nel .gitignore).
Usa un bot solo per gli avvisi, diverso dal bot del canale di Claude Code: se tutti e due usano lo
stesso bot, Telegram non li lascia leggere i messaggi nello stesso momento.
Non scrivere mai il token in questo file. Non mandare mai chiavi o dati dei clienti.
Usa solo quello che viene con Python: non devi installare niente.
"""
import getpass
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows stampa in cp1252 e si blocca sulle lettere accentate: forziamo UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
LARGO_MAXIMO = 1000


def leer_env():
    valores = {}
    if ENV.exists():
        # utf-8-sig: il Blocco note a volte salva con un segno invisibile all'inizio.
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
    """Scrive o sostituisce nel .env le righe di nuevos, senza toccare le altre."""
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
            return {"ok": False, "description": "il token non è valido. Chiedine uno nuovo a @BotFather con /token."}
        if e.code == 409:
            return {"ok": False, "description": "un altro programma sta già leggendo quel bot (il canale di Claude Code?). Usa un bot solo per gli avvisi."}
        return {"ok": False, "description": detalle or f"errore {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"Non sono riuscito a collegarmi a Telegram ({e}). Controlla internet."}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("Telegram non ha risposto bene:", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def configurar():
    print("Configurazione degli avvisi. Il token resta nascosto mentre lo incolli e rimane solo nel tuo .env.")
    token = getpass.getpass("Incolla il token del tuo bot degli avvisi (te l'ha dato @BotFather) e premi Invio: ").strip()
    if not token:
        print("Non hai incollato niente. Eseguilo di nuovo quando hai il token.")
        return 1
    input("Ora scrivi «ciao» a quel bot da Telegram e premi Invio qui... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("Non ho trovato esattamente una chat. Scrivi «ciao» al bot (solo tu) ed eseguilo di nuovo.")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("Fatto: ho salvato il token e la tua chat nel .env. Provalo con: python telegram/avisar.py \"Ciao\"")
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
            print("Scrivi l'avviso tra virgolette dopo --ver.")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mi-chat":
        if not token:
            print("Nel tuo .env manca TELEGRAM_BOT_TOKEN. Esegui: python telegram/avisar.py --configurar")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("Non ho trovato messaggi. Scrivi «ciao» al tuo bot ed eseguilo di nuovo.")
            return 1
        print("Il numero della tua chat:", ", ".join(str(c) for c in chats))
        return 0
    texto = " ".join(args).strip()[:LARGO_MAXIMO]
    if not texto:
        print("Scrivi l'avviso tra virgolette.")
        return 1
    if ver:
        print("Manderei:", texto)
        print("Token caricato:", "sì" if token else "no", "· Chat caricata:", "sì" if env.get("TELEGRAM_CHAT_ID") else "no")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print("Nel tuo .env manca TELEGRAM_BOT_TOKEN o TELEGRAM_CHAT_ID. Esegui: python telegram/avisar.py --configurar")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": texto})
    print("Avviso inviato." if respuesta.get("ok") else f"Telegram non l'ha accettato: {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
