"""Ελέγχει ότι ο αριθμός WhatsApp της επιχείρησής σας είναι σωστά ενωμένος με την εφαρμογή σας της Meta, και συμπληρώνει ό,τι λείπει.

Χρήση (σε Mac, γράψτε python3 αντί για python):
    python whatsapp/revisar_conexion.py --abrir     ανοίγει ένα παράθυρο για να το κάνετε με την ησυχία σας
    python whatsapp/revisar_conexion.py             το ίδιο, σε αυτό το παράθυρο

Ζητά το μόνιμο κλειδί της Meta και το WhatsApp Business Account ID (Skill configurar-meta, Βήμα 5).
Το κλειδί δεν φαίνεται όταν το επικολλάτε, δεν αποθηκεύεται και δεν βγαίνει από αυτό το παράθυρο.
Χρησιμοποιεί μόνο ό,τι έχει η Python: δεν χρειάζεται να εγκαταστήσετε τίποτα.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Τα Windows τυπώνουν σε cp1252: επιβάλλουμε UTF-8.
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
        return {"mal": "το κλειδί έληξε ή δεν είναι πλήρες. Δημιουργήστε άλλο (Skill configurar-meta, Βήμα 5)." if error.get("code") == 190
                else error.get("message") or f"σφάλμα {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"δεν μπόρεσα να συνδεθώ με τη Meta ({e}). Ελέγξτε τη σύνδεση."}


def activar(llave, numero, preguntar):
    """Ένας δικός σας αριθμός ενεργοποιείται μία μόνο φορά, με ένα PIN 6 ψηφίων που διαλέγει ο χρήστης."""
    print("\nΑυτός ο αριθμός είναι έτοιμος για ενεργοποίηση. Διαλέξτε ένα PIN 6 ψηφίων και σημειώστε το: είναι δικό σας, για πάντα.")
    pin = preguntar("PIN 6 ψηφίων (Enter για να το αφήσετε για αργότερα): ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("Μένει όπως είναι. Όποτε θέλετε, τρέξτε το ξανά.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ Η Meta απάντησε:", r.get("mal", r))
        return False
    print("✅ Ο αριθμός ενεργοποιήθηκε")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ Η Meta απάντησε:", numeros["mal"])
        return 1
    print("✅ Το κλειδί λειτουργεί και βλέπει τον λογαριασμό σας στο WhatsApp")
    if not numeros.get("data"):
        print("⬜ Δεν υπάρχει ακόμη αριθμός σε αυτόν τον λογαριασμό: προσθέστε τον στο WhatsApp > API Setup > Add phone number")
        return 1
    for n in numeros["data"]:
        print(f"✅ Αριθμός: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ Η Meta απάντησε:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "η εφαρμογή σας") for a in unidas.get("data", [])]
    if nombres:
        print("✅ Τα μηνύματα φτάνουν σε:", ", ".join(nombres))
        return 0
    print("\nΜένει ένα τελευταίο βήμα: να ενωθεί η εφαρμογή σας με τον αριθμό σας, για να φτάνουν τα μηνύματα στο n8n.")
    if preguntar("Να την ενώσω τώρα; Γράψτε ναι και πατήστε Enter: ").strip().lower() not in ("si", "sí", "s"):
        print("Μένει όπως είναι. Όποτε θέλετε, τρέξτε το ξανά.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ Η Meta απάντησε:", r.get("mal", r))
        return 1
    print("✅ Έτοιμο: από τώρα τα μηνύματα φτάνουν στην εφαρμογή σας. Γράψτε στον αριθμό της επιχείρησης για να δοκιμάσετε.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import conectar
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/revisar_conexion.py", "Το WhatsApp σας και η Meta")
    cuenta = input("WhatsApp Business Account ID (μόνο αριθμοί): ").strip()
    if not cuenta.isdigit():
        print("Αυτό το στοιχείο είναι μόνο αριθμοί. Βρίσκεται στην εφαρμογή σας της Meta: WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("Μόνιμο κλειδί της Meta (δεν φαίνεται όταν το επικολλάτε): ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
