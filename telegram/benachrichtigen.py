"""Schickt einen kurzen Hinweis an Ihr Telegram. Ihre geplanten Aufgaben nutzen es, wenn sie fertig sind.

Aufruf (auf dem Mac python3 statt python tippen):
    python telegram/benachrichtigen.py --einrichten     beim ersten Mal: speichert den Token und Ihren Chat in der .env
    python telegram/benachrichtigen.py "Montagszusammenfassung fertig: liegt in arbeiten/montag.md"
    python telegram/benachrichtigen.py --zeigen "Text"     zeigt, was es senden würde, ohne etwas zu senden
    python telegram/benachrichtigen.py --mein-chat        zeigt Ihre Chatnummer (schreiben Sie dem Bot vorher)

Es liest TELEGRAM_BOT_TOKEN und TELEGRAM_CHAT_ID aus den Variablen Ihres Computers oder aus der
Datei .env im Hauptordner. Die .env wird nicht zu GitHub hochgeladen (sie steht in .gitignore).
Nutzen Sie einen Bot nur für Hinweise, nicht denselben wie für den Kanal von Claude Code: Wenn beide
denselben Bot nutzen, lässt Telegram sie die Nachrichten nicht gleichzeitig lesen.
Nie den Token in diese Datei schreiben. Nie Schlüssel oder Kundendaten senden.
Es nutzt nur, was bei Python dabei ist: Sie müssen nichts installieren.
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
MAX_LAENGE = 1000

try:  # Windows gibt in cp1252 aus: Wir erzwingen UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass


def leer_env():
    valores = {}
    if ENV.exists():
        # utf-8-sig: Der Editor speichert manchmal mit einem unsichtbaren Zeichen am Anfang.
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
    """Schreibt oder ersetzt die Zeilen aus nuevos in der .env, ohne die anderen anzufassen."""
    lineas = ENV.read_text(encoding="utf-8-sig").splitlines() if ENV.exists() else []
    offenes = dict(nuevos)
    ausgabedatei = []
    for linea in lineas:
        clave = linea.split("=", 1)[0].strip() if "=" in linea and not linea.strip().startswith("#") else None
        if clave in offenes:
            ausgabedatei.append(f"{clave}={offenes.pop(clave)}")
        else:
            ausgabedatei.append(linea)
    ausgabedatei += [f"{k}={v}" for k, v in offenes.items()]
    ENV.write_text("\n".join(ausgabedatei) + "\n", encoding="utf-8")


def llamar(token, metodo, daten=None):
    url = f"https://api.telegram.org/bot{token}/{metodo}"
    cuerpo = urllib.parse.urlencode(daten).encode() if daten else None
    try:
        with urllib.request.urlopen(url, data=cuerpo, timeout=20) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            detalle = json.loads(e.read().decode()).get("description", "")
        except ValueError:
            detalle = ""
        if e.code == 401:
            return {"ok": False, "description": "der Token ist ungültig. Holen Sie sich bei @BotFather mit /token einen neuen."}
        if e.code == 409:
            return {"ok": False, "description": "ein anderes Programm liest diesen Bot schon (der Kanal von Claude Code?). Nutzen Sie einen Bot nur für Hinweise."}
        return {"ok": False, "description": detalle or f"Fehler {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"Ich konnte keine Verbindung zu Telegram herstellen ({e}). Prüfen Sie Ihr Internet."}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("Telegram hat nicht richtig geantwortet:", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def einrichten():
    print("Einrichtung des Hinweises. Der Token bleibt beim Einfügen verborgen und wird nur in Ihrer .env gespeichert.")
    token = getpass.getpass("Fügen Sie den Token Ihres Hinweis-Bots ein (Sie haben ihn von @BotFather) und drücken Sie Enter: ").strip()
    if not token:
        print("Sie haben nichts eingefügt. Starten Sie es noch einmal, wenn Sie den Token haben.")
        return 1
    input("Schreiben Sie diesem Bot jetzt in Telegram «Hallo» und drücken Sie hier Enter ... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("Ich habe nicht genau einen Chat gefunden. Schreiben Sie dem Bot «Hallo» (nur Sie) und starten Sie es noch einmal.")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("Fertig: Token und Chat sind in der .env gespeichert. Testen Sie mit: python telegram/benachrichtigen.py \"Hallo\"")
    return 0


def main(args):
    if not args:
        print(__doc__)
        return 1
    if args[0] == "--einrichten":
        return einrichten()
    zeigen = args[0] == "--zeigen"
    if zeigen:
        args = args[1:]
        if not args:
            print("Schreiben Sie den Hinweis in Anführungszeichen nach --zeigen.")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mein-chat":
        if not token:
            print("TELEGRAM_BOT_TOKEN fehlt in Ihrer .env. Führen Sie aus: python telegram/benachrichtigen.py --einrichten")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("Ich habe keine Nachrichten gefunden. Schreiben Sie Ihrem Bot «Hallo» und starten Sie es noch einmal.")
            return 1
        print("Ihre Chatnummer:", ", ".join(str(c) for c in chats))
        return 0
    text = " ".join(args).strip()[:MAX_LAENGE]
    if not text:
        print("Schreiben Sie den Hinweis in Anführungszeichen.")
        return 1
    if zeigen:
        print("Ich würde senden:", text)
        print("Token geladen:", "ja" if token else "nein", "· Chat geladen:", "ja" if env.get("TELEGRAM_CHAT_ID") else "nein")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print("TELEGRAM_BOT_TOKEN oder TELEGRAM_CHAT_ID fehlt in Ihrer .env. Führen Sie aus: python telegram/benachrichtigen.py --einrichten")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": text})
    print("Hinweis gesendet." if respuesta.get("ok") else f"Telegram hat ihn nicht angenommen: {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
