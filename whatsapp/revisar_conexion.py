"""Ellenőrzi, hogy a vállalkozásod WhatsApp-száma rendben össze van-e kapcsolva a Meta-alkalmazásoddal, és pótolja, ami hiányzik.

Használat (Macen python helyett python3-at írj):
    python whatsapp/revisar_conexion.py --abrir     megnyit egy ablakot, hogy nyugodtan elvégezhesd
    python whatsapp/revisar_conexion.py             ugyanez, ebben az ablakban

Kéri a Meta állandó kulcsát és a WhatsApp Business Account ID-t (Skill configurar-meta, 5. lépés).
A kulcs beillesztéskor nem látszik, nem mentődik el, és nem hagyja el ezt az ablakot.
Csak azt használja, ami a Pythonban benne van: semmit sem kell telepíteni.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # A Windows cp1252 kódolással ír ki: UTF-8-at kérünk.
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
        return {"mal": "a kulcs lejárt, vagy nem teljes. Készíts egy másikat (Skill configurar-meta, 5. lépés)." if error.get("code") == 190
                else error.get("message") or f"hiba: {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"nem sikerült elérni a Metát ({e}). Nézd meg az internetkapcsolatot."}


def activar(llave, numero, preguntar):
    """Saját számot egyszer kell aktiválni, egy 6 számjegyű PIN-kóddal, amit te választasz."""
    print("\nEz a szám készen áll az aktiválásra. Válassz egy 6 számjegyű PIN-kódot, és írd fel magadnak: ez a tiéd marad.")
    pin = preguntar("6 számjegyű PIN-kód (Enter, ha később csinálnád): ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("Marad minden úgy, ahogy van. Futtasd újra, amikor szeretnéd.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ A Meta válasza:", r.get("mal", r))
        return False
    print("✅ A szám aktív")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ A Meta válasza:", numeros["mal"])
        return 1
    print("✅ A kulcs működik, és látja a WhatsApp-fiókodat")
    if not numeros.get("data"):
        print("⬜ Ebben a fiókban még nincs szám: add hozzá itt: WhatsApp > API Setup > Add phone number")
        return 1
    for n in numeros["data"]:
        print(f"✅ Szám: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ A Meta válasza:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "az alkalmazásod") for a in unidas.get("data", [])]
    if nombres:
        print("✅ Az üzenetek ide érkeznek:", ", ".join(nombres))
        return 0
    print("\nMár csak egy lépés van hátra: összekapcsolni az alkalmazásodat a számoddal, hogy az üzenetek eljussanak az n8n-be.")
    if preguntar("Összekapcsoljam most? Írd be, hogy igen, és nyomj Entert: ").strip().lower() not in ("igen", "i", "ok"):
        print("Marad minden úgy, ahogy van. Futtasd újra, amikor szeretnéd.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ A Meta válasza:", r.get("mal", r))
        return 1
    print("✅ Kész: mostantól az üzenetek megérkeznek az alkalmazásodba. Írj a vállalkozásod számára, és próbáld ki.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import conectar
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/revisar_conexion.py", "WhatsApp es Meta")
    cuenta = input("WhatsApp Business Account ID (csak számok): ").strip()
    if not cuenta.isdigit():
        print("Ez az adat csak számokból áll. A Meta-alkalmazásodban találod: WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("A Meta állandó kulcsa (beillesztéskor nem látszik): ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
