"""Vérifie que le numéro WhatsApp de votre activité est bien relié à votre application Meta, et complète ce qui manque.

Utilisation (sur Mac, tapez python3 au lieu de python) :
    python whatsapp/revisar_conexion.py --abrir     ouvre une fenêtre pour le faire tranquillement
    python whatsapp/revisar_conexion.py             la même chose, dans cette fenêtre

Demande la clé permanente de Meta et le WhatsApp Business Account ID (Skill configurar-meta, Étape 5).
La clé ne s'affiche pas quand vous la collez, n'est pas enregistrée et ne sort pas de cette fenêtre.
N'utilise que ce que Python contient déjà : il n'y a rien à installer.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows affiche en cp1252 : on force UTF-8.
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
        return {"mal": "la clé a expiré ou n'est pas complète. Générez-en une autre (Skill configurar-meta, Étape 5)." if error.get("code") == 190
                else error.get("message") or f"erreur {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"je n'ai pas pu me connecter à Meta ({e}). Vérifiez la connexion."}


def activar(llave, numero, preguntar):
    """Un numéro à soi s'active une seule fois, avec un PIN à 6 chiffres choisi par la personne."""
    print("\nCe numéro est prêt à être activé. Choisissez un PIN à 6 chiffres et notez-le : il est à vous, pour toujours.")
    pin = preguntar("PIN à 6 chiffres (Entrée pour le faire plus tard) : ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("Rien ne change. Quand vous voudrez, relancez ceci.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ Meta a répondu :", r.get("mal", r))
        return False
    print("✅ Numéro activé")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ Meta a répondu :", numeros["mal"])
        return 1
    print("✅ La clé fonctionne et voit votre compte WhatsApp")
    if not numeros.get("data"):
        print("⬜ Il n'y a pas encore de numéro sur ce compte : ajoutez-le dans WhatsApp > API Setup > Add phone number")
        return 1
    for n in numeros["data"]:
        print(f"✅ Numéro : {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ Meta a répondu :", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "votre application") for a in unidas.get("data", [])]
    if nombres:
        print("✅ Les messages arrivent à :", ", ".join(nombres))
        return 0
    print("\nUne dernière étape : relier votre application à votre numéro, pour que les messages arrivent dans n8n.")
    if preguntar("Je la relie maintenant ? Tapez oui et appuyez sur Entrée : ").strip().lower() not in ("si", "sí", "s"):
        print("Rien ne change. Quand vous voudrez, relancez ceci.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ Meta a répondu :", r.get("mal", r))
        return 1
    print("✅ C'est fait : désormais, les messages arrivent à votre application. Écrivez au numéro de l'activité pour essayer.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import conectar
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/revisar_conexion.py", "Votre WhatsApp et Meta")
    cuenta = input("WhatsApp Business Account ID (chiffres seulement) : ").strip()
    if not cuenta.isdigit():
        print("Cette information ne contient que des chiffres. Elle est dans votre application Meta : WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("Clé permanente de Meta (elle ne s'affiche pas quand vous la collez) : ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
