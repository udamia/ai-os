"""Envoie une courte alerte sur votre Telegram. Vos tâches programmées l'utilisent quand elles finissent.

Utilisation (sur Mac, tapez python3 au lieu de python) :
    python telegram/avisar.py --configurar     la première fois : enregistre le jeton et votre conversation dans le .env
    python telegram/avisar.py "Résumé du lundi prêt : il est dans trabajos/lunes.md"
    python telegram/avisar.py --ver "texte"    montre ce qu'il enverrait, sans rien envoyer
    python telegram/avisar.py --mi-chat        affiche le numéro de votre conversation (écrivez d'abord au bot)

Il lit TELEGRAM_BOT_TOKEN et TELEGRAM_CHAT_ID dans les variables de votre ordinateur ou dans le
fichier .env du dossier principal. Le .env n'est pas envoyé sur GitHub (il est dans .gitignore).
Utilisez un bot réservé aux alertes, différent du bot du canal Claude Code : si les deux utilisent le
même bot, Telegram ne les laisse pas lire les messages en même temps.
N'écrivez jamais le jeton dans ce fichier. N'envoyez jamais de clés ni de données de clients.
Il n'utilise que ce qui est fourni avec Python : rien à installer.
"""
import getpass
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows affiche en cp1252 et bloque sur certains accents et émojis : on force l'UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
LARGO_MAXIMO = 1000


def leer_env():
    valores = {}
    if ENV.exists():
        # utf-8-sig : le Bloc-notes enregistre parfois avec une marque invisible au début.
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
    """Écrit ou remplace dans le .env les lignes de nuevos, sans toucher aux autres."""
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
            return {"ok": False, "description": "le jeton n'est pas valide. Demandez-en un nouveau à @BotFather avec /token."}
        if e.code == 409:
            return {"ok": False, "description": "un autre programme lit déjà ce bot (le canal Claude Code ?). Utilisez un bot réservé aux alertes."}
        return {"ok": False, "description": detalle or f"erreur {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"Je n'ai pas pu me connecter à Telegram ({e}). Vérifiez votre connexion internet."}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("Telegram n'a pas bien répondu :", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def configurar():
    print("Réglage des alertes. Le jeton reste caché pendant que vous le collez et il ne reste que dans votre .env.")
    token = getpass.getpass("Collez le jeton de votre bot d'alertes (c'est @BotFather qui vous l'a donné) et appuyez sur Entrée : ").strip()
    if not token:
        print("Vous n'avez rien collé. Relancez quand vous aurez le jeton.")
        return 1
    input("Maintenant, écrivez « bonjour » à ce bot depuis Telegram et appuyez sur Entrée ici... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("Je n'ai pas trouvé exactement une conversation. Écrivez « bonjour » au bot (vous seul) et relancez.")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("C'est fait : j'ai enregistré le jeton et votre conversation dans le .env. Testez avec : python telegram/avisar.py \"Bonjour\"")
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
            print("Écrivez l'alerte entre guillemets après --ver.")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mi-chat":
        if not token:
            print("Il manque TELEGRAM_BOT_TOKEN dans votre .env. Lancez : python telegram/avisar.py --configurar")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("Je n'ai trouvé aucun message. Écrivez « bonjour » à votre bot et relancez.")
            return 1
        print("Numéro de votre conversation :", ", ".join(str(c) for c in chats))
        return 0
    texto = " ".join(args).strip()[:LARGO_MAXIMO]
    if not texto:
        print("Écrivez l'alerte entre guillemets.")
        return 1
    if ver:
        print("J'enverrais :", texto)
        print("Jeton chargé :", "oui" if token else "non", "· Conversation chargée :", "oui" if env.get("TELEGRAM_CHAT_ID") else "non")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print("Il manque TELEGRAM_BOT_TOKEN ou TELEGRAM_CHAT_ID dans votre .env. Lancez : python telegram/avisar.py --configurar")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": texto})
    print("Alerte envoyée." if respuesta.get("ok") else f"Telegram ne l'a pas acceptée : {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
