"""Revisa que el número de WhatsApp de tu negocio esté bien unido con tu aplicación de Meta, y lo completa si falta.

Uso (en Mac, escribí python3 en lugar de python):
    python whatsapp/revisar_conexion.py --abrir     abre una ventana para hacerlo tranquila o tranquilo
    python whatsapp/revisar_conexion.py             lo mismo, en esta ventana

Te pide la llave permanente de Meta y el WhatsApp Business Account ID (Skill configurar-meta, Paso 5).
La llave no se ve al pegarla, no se guarda y no sale de esta ventana.
Solo usa lo que trae Python: no hay que instalar nada.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows imprime en cp1252: forzamos UTF-8.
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
        return {"mal": "la llave venció o no está completa. Generá otra (Skill configurar-meta, Paso 5)." if error.get("code") == 190
                else error.get("message") or f"error {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"no pude conectarme con Meta ({e}). Revisá internet."}


def activar(llave, numero, preguntar):
    """Un número propio se activa una sola vez, con un PIN de 6 números que elige la persona."""
    print("\nEste número está listo para activarse. Elegí un PIN de 6 números y anotalo: es tuyo, para siempre.")
    pin = preguntar("PIN de 6 números (Enter para dejarlo para después): ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("Queda como está. Cuando quieras, volvé a correr esto.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ Meta contestó:", r.get("mal", r))
        return False
    print("✅ Número activado")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ Meta contestó:", numeros["mal"])
        return 1
    print("✅ La llave funciona y ve tu cuenta de WhatsApp")
    if not numeros.get("data"):
        print("⬜ Todavía no hay un número en esa cuenta: agregalo en WhatsApp > API Setup > Add phone number")
        return 1
    for n in numeros["data"]:
        print(f"✅ Número: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ Meta contestó:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "tu aplicación") for a in unidas.get("data", [])]
    if nombres:
        print("✅ Los mensajes llegan a:", ", ".join(nombres))
        return 0
    print("\nFalta un último paso: unir tu aplicación con tu número, para que los mensajes lleguen a n8n.")
    if preguntar("¿La uno ahora? Escribí sí y tocá Enter: ").strip().lower() not in ("si", "sí", "s"):
        print("Queda como está. Cuando quieras, volvé a correr esto.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ Meta contestó:", r.get("mal", r))
        return 1
    print("✅ Listo: desde ahora los mensajes llegan a tu aplicación. Escribile al número del negocio para probar.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import conectar
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/revisar_conexion.py", "Tu WhatsApp y Meta")
    cuenta = input("WhatsApp Business Account ID (solo números): ").strip()
    if not cuenta.isdigit():
        print("Ese dato son solo números. Está en tu aplicación de Meta: WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("Llave permanente de Meta (no se ve al pegarla): ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
