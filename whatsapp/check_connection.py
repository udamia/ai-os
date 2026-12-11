"""Checks that your business WhatsApp number is properly joined to your Meta app, and completes it if something is missing.

How to use it (on a Mac, type python3 instead of python):
    python whatsapp/check_connection.py --abrir     opens a window so you can do it calmly
    python whatsapp/check_connection.py             the same, in this window

It asks for the permanent Meta key and the WhatsApp Business Account ID (Skill set-up-meta, Step 5).
The key isn't visible as you paste it, isn't saved and never leaves this window.
It only uses what comes with Python: there is nothing to install.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows prints in cp1252: we force UTF-8.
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
        return {"mal": "the key expired or is incomplete. Generate another one (Skill set-up-meta, Step 5)." if error.get("code") == 190
                else error.get("message") or f"error {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"I couldn't connect to Meta ({e}). Check the internet."}


def activar(llave, numero, preguntar):
    """A number of your own is activated only once, with a 6-digit PIN chosen by the person."""
    print("\nThis number is ready to be activated. Choose a 6-digit PIN and write it down: it is yours, for good.")
    pin = preguntar("6-digit PIN (Enter to leave it for later): ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("It stays as it is. Whenever you like, run this again.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ Meta answered:", r.get("mal", r))
        return False
    print("✅ Number activated")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ Meta answered:", numeros["mal"])
        return 1
    print("✅ The key works and can see your WhatsApp account")
    if not numeros.get("data"):
        print("⬜ There is no number in that account yet: add it in WhatsApp > API Setup > Add phone number")
        return 1
    for n in numeros["data"]:
        print(f"✅ Number: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ Meta answered:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "your app") for a in unidas.get("data", [])]
    if nombres:
        print("✅ Messages arrive at:", ", ".join(nombres))
        return 0
    print("\nOne last step: join your app to your number, so that messages reach n8n.")
    if preguntar("Shall I join it now? Type yes and press Enter: ").strip().lower() not in ("si", "sí", "s"):
        print("It stays as it is. Whenever you like, run this again.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ Meta answered:", r.get("mal", r))
        return 1
    print("✅ Done: from now on messages reach your app. Write to the business number to try it.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import connect
        return connect.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/check_connection.py", "Your WhatsApp and Meta")
    cuenta = input("WhatsApp Business Account ID (numbers only): ").strip()
    if not cuenta.isdigit():
        print("That detail is numbers only. It is in your Meta app: WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("Permanent Meta key (it isn't visible as you paste it): ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
