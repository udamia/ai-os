"""Στέλνει μια σύντομη ειδοποίηση στο Telegram σας. Τη χρησιμοποιούν οι προγραμματισμένες εργασίες σας όταν τελειώνουν.

Χρήση (σε Mac, γράψτε python3 αντί για python):
    python telegram/avisar.py --configurar     την πρώτη φορά: αποθηκεύει το token και τη συνομιλία σας στο .env
    python telegram/avisar.py "Η σύνοψη της Δευτέρας είναι έτοιμη: είναι στο trabajos/lunes.md"
    python telegram/avisar.py --ver "κείμενο"  δείχνει τι θα έστελνε, χωρίς να στείλει τίποτα
    python telegram/avisar.py --mi-chat        δείχνει τον αριθμό της συνομιλίας σας (γράψτε πρώτα στο bot)

Διαβάζει το TELEGRAM_BOT_TOKEN και το TELEGRAM_CHAT_ID από τις μεταβλητές του υπολογιστή σας ή από το
αρχείο .env του κεντρικού φακέλου. Το .env δεν ανεβαίνει στο GitHub (είναι στο .gitignore).
Χρησιμοποιήστε ένα bot μόνο για ειδοποιήσεις, διαφορετικό από το bot του καναλιού του Claude Code: αν και τα δύο
χρησιμοποιούν το ίδιο bot, το Telegram δεν τα αφήνει να διαβάζουν τα μηνύματα ταυτόχρονα.
Ποτέ μη γράφετε το token σε αυτό το αρχείο. Ποτέ μη στέλνετε κλειδιά ή στοιχεία πελατών.
Χρησιμοποιεί μόνο ό,τι έρχεται με την Python: δεν χρειάζεται να εγκαταστήσετε τίποτα.
"""
import getpass
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Τα Windows τυπώνουν σε cp1252 και κολλάνε στα ελληνικά γράμματα: επιβάλλουμε UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
LARGO_MAXIMO = 1000


def leer_env():
    valores = {}
    if ENV.exists():
        # utf-8-sig: το Σημειωματάριο (Notepad) μερικές φορές αποθηκεύει με ένα αόρατο σημάδι στην αρχή.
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
    """Γράφει ή αντικαθιστά τις γραμμές του nuevos στο .env, χωρίς να αγγίζει τις υπόλοιπες."""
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
            return {"ok": False, "description": "το token δεν είναι έγκυρο. Ζητήστε νέο από το @BotFather με /token."}
        if e.code == 409:
            return {"ok": False, "description": "κάποιο άλλο πρόγραμμα διαβάζει ήδη αυτό το bot (το κανάλι του Claude Code;). Χρησιμοποιήστε ένα bot μόνο για ειδοποιήσεις."}
        return {"ok": False, "description": detalle or f"σφάλμα {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"Δεν μπόρεσα να συνδεθώ με το Telegram ({e}). Ελέγξτε το ίντερνετ."}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("Το Telegram δεν απάντησε σωστά:", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def configurar():
    print("Ρύθμιση ειδοποιήσεων. Το token κρύβεται όσο το επικολλάτε και μένει μόνο στο .env σας.")
    token = getpass.getpass("Επικολλήστε το token του bot ειδοποιήσεων (σας το έδωσε το @BotFather) και πατήστε Enter: ").strip()
    if not token:
        print("Δεν επικολλήσατε τίποτα. Τρέξτε το ξανά όταν έχετε το token.")
        return 1
    input("Τώρα γράψτε «γεια» σε αυτό το bot από το Telegram και πατήστε Enter εδώ... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("Δεν βρήκα ακριβώς μία συνομιλία. Γράψτε «γεια» στο bot (μόνο εσείς) και τρέξτε το ξανά.")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("Έτοιμο: αποθήκευσα το token και τη συνομιλία σας στο .env. Δοκιμάστε το με: python telegram/avisar.py \"Γεια\"")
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
            print("Γράψτε την ειδοποίηση σε εισαγωγικά μετά το --ver.")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mi-chat":
        if not token:
            print("Λείπει το TELEGRAM_BOT_TOKEN από το .env σας. Τρέξτε: python telegram/avisar.py --configurar")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("Δεν βρήκα μηνύματα. Γράψτε «γεια» στο bot σας και τρέξτε το ξανά.")
            return 1
        print("Ο αριθμός της συνομιλίας σας:", ", ".join(str(c) for c in chats))
        return 0
    texto = " ".join(args).strip()[:LARGO_MAXIMO]
    if not texto:
        print("Γράψτε την ειδοποίηση σε εισαγωγικά.")
        return 1
    if ver:
        print("Θα έστελνα:", texto)
        print("Token φορτωμένο:", "ναι" if token else "όχι", "· Συνομιλία φορτωμένη:", "ναι" if env.get("TELEGRAM_CHAT_ID") else "όχι")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print("Λείπει το TELEGRAM_BOT_TOKEN ή το TELEGRAM_CHAT_ID από το .env σας. Τρέξτε: python telegram/avisar.py --configurar")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": texto})
    print("Η ειδοποίηση στάλθηκε." if respuesta.get("ok") else f"Το Telegram δεν τη δέχτηκε: {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
