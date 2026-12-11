"""Prüft, ob die WhatsApp-Nummer Ihres Geschäfts richtig mit Ihrer Meta-App verbunden ist, und ergänzt, was fehlt.

Verwendung (auf dem Mac python3 statt python schreiben):
    python whatsapp/verbindung_pruefen.py --abrir     öffnet ein Fenster, um es in Ruhe zu erledigen
    python whatsapp/verbindung_pruefen.py             dasselbe, in diesem Fenster

Fragt nach dem dauerhaften Schlüssel von Meta und der WhatsApp Business Account ID (Skill einrichten-meta, Schritt 5).
Der Schlüssel ist beim Einfügen nicht sichtbar, wird nicht gespeichert und verlässt dieses Fenster nicht.
Nutzt nur, was Python mitbringt: Es muss nichts installiert werden.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows gibt in cp1252 aus: Wir erzwingen UTF-8.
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
        return {"mal": "der Schlüssel ist abgelaufen oder unvollständig. Erzeugen Sie einen neuen (Skill einrichten-meta, Schritt 5)." if error.get("code") == 190
                else error.get("message") or f"Fehler {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"ich konnte keine Verbindung zu Meta herstellen ({e}). Prüfen Sie die Internetverbindung."}


def activar(llave, numero, preguntar):
    """Eine eigene Nummer wird nur einmal aktiviert, mit einer 6-stelligen PIN, die die Person wählt."""
    print("\nDiese Nummer kann jetzt aktiviert werden. Wählen Sie eine 6-stellige PIN und notieren Sie sie: Sie gehört Ihnen, für immer.")
    pin = preguntar("6-stellige PIN (Enter, um es später zu erledigen): ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("Es bleibt, wie es ist. Führen Sie das hier noch einmal aus, wann immer Sie möchten.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ Meta hat geantwortet:", r.get("mal", r))
        return False
    print("✅ Nummer aktiviert")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ Meta hat geantwortet:", numeros["mal"])
        return 1
    print("✅ Der Schlüssel funktioniert und sieht Ihr WhatsApp-Konto")
    if not numeros.get("data"):
        print("⬜ In diesem Konto gibt es noch keine Nummer: Fügen Sie sie unter WhatsApp > API Setup > Add phone number hinzu")
        return 1
    for n in numeros["data"]:
        print(f"✅ Nummer: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ Meta hat geantwortet:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "Ihre App") for a in unidas.get("data", [])]
    if nombres:
        print("✅ Die Nachrichten kommen an bei:", ", ".join(nombres))
        return 0
    print("\nEs fehlt ein letzter Schritt: Ihre App mit Ihrer Nummer verbinden, damit die Nachrichten bei n8n ankommen.")
    if preguntar("Jetzt verbinden? Schreiben Sie ja und drücken Sie Enter: ").strip().lower() not in ("si", "sí", "s"):
        print("Es bleibt, wie es ist. Führen Sie das hier noch einmal aus, wann immer Sie möchten.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ Meta hat geantwortet:", r.get("mal", r))
        return 1
    print("✅ Fertig: Ab jetzt kommen die Nachrichten bei Ihrer App an. Schreiben Sie zum Testen an die Nummer des Geschäfts.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import verbinden
        return verbinden.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/verbindung_pruefen.py", "Ihr WhatsApp und Meta")
    cuenta = input("WhatsApp Business Account ID (nur Zahlen): ").strip()
    if not cuenta.isdigit():
        print("Diese Angabe besteht nur aus Zahlen. Sie steht in Ihrer Meta-App: WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("Dauerhafter Schlüssel von Meta (beim Einfügen nicht sichtbar): ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
