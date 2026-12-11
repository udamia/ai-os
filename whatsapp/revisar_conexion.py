"""Zkontroluje, jestli je číslo WhatsApp vaší firmy správně propojené s vaší aplikací Meta, a doplní, co chybí.

Použití (na Macu pište python3 místo python):
    python whatsapp/revisar_conexion.py --abrir     otevře okno, abyste to mohli udělat v klidu
    python whatsapp/revisar_conexion.py             totéž, v tomto okně

Chce trvalý klíč od Meta a WhatsApp Business Account ID (Skill configurar-meta, Krok 5).
Klíč při vkládání není vidět, neukládá se a z tohoto okna neodchází.
Používá jen to, co je součástí Pythonu: není potřeba nic instalovat.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows vypisuje v cp1252: vynutíme UTF-8.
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
        return {"mal": "klíč vypršel nebo není celý. Vytvořte nový (Skill configurar-meta, Krok 5)." if error.get("code") == 190
                else error.get("message") or f"chyba {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"k Meta se nepodařilo připojit ({e}). Zkontrolujte připojení."}


def activar(llave, numero, preguntar):
    """Vlastní číslo se aktivuje jen jednou, šestimístným PINem, který si uživatel zvolí."""
    print("\nToto číslo je připravené k aktivaci. Zvolte si šestimístný PIN a zapište si ho: je váš, napořád.")
    pin = preguntar("Šestimístný PIN (Enter, když to necháte na později): ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("Zůstává to, jak to je. Až budete chtít, spusťte to znovu.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ Meta odpověděla:", r.get("mal", r))
        return False
    print("✅ Číslo je aktivované")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ Meta odpověděla:", numeros["mal"])
        return 1
    print("✅ Klíč funguje a vidí váš účet WhatsApp")
    if not numeros.get("data"):
        print("⬜ V tomto účtu ještě není žádné číslo: přidejte ho ve WhatsApp > API Setup > Add phone number")
        return 1
    for n in numeros["data"]:
        print(f"✅ Číslo: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ Meta odpověděla:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "vaše aplikace") for a in unidas.get("data", [])]
    if nombres:
        print("✅ Zprávy chodí do:", ", ".join(nombres))
        return 0
    print("\nChybí poslední krok: propojit vaši aplikaci s vaším číslem, aby zprávy chodily do n8n.")
    if preguntar("Propojit teď? Napište ano a stiskněte Enter: ").strip().lower() not in ("si", "sí", "s"):
        print("Zůstává to, jak to je. Až budete chtít, spusťte to znovu.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ Meta odpověděla:", r.get("mal", r))
        return 1
    print("✅ Hotovo: odteď zprávy chodí do vaší aplikace. Na zkoušku napište na firemní číslo.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import conectar
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/revisar_conexion.py", "Váš WhatsApp a Meta")
    cuenta = input("WhatsApp Business Account ID (jen číslice): ").strip()
    if not cuenta.isdigit():
        print("Tento údaj tvoří jen číslice. Najdete ho ve své aplikaci Meta: WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("Trvalý klíč od Meta (při vkládání není vidět): ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
