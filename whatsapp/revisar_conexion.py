"""Controlla che il numero WhatsApp della tua attività sia ben collegato con la tua applicazione di Meta, e completa quello che manca.

Uso (su Mac, scrivi python3 invece di python):
    python whatsapp/revisar_conexion.py --abrir     apre una finestra per farlo con calma
    python whatsapp/revisar_conexion.py             lo stesso, in questa finestra

Ti chiede la chiave permanente di Meta e il WhatsApp Business Account ID (Skill configurar-meta, Passo 5).
La chiave non si vede mentre la incolli, non viene salvata e non esce da questa finestra.
Usa solo quello che viene con Python: non devi installare niente.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows stampa in cp1252: forziamo UTF-8.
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
        return {"mal": "la chiave è scaduta o non è completa. Generane un'altra (Skill configurar-meta, Passo 5)." if error.get("code") == 190
                else error.get("message") or f"errore {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"non sono riuscito a collegarmi con Meta ({e}). Controlla la connessione."}


def activar(llave, numero, preguntar):
    """Un numero proprio si attiva una sola volta, con un PIN di 6 cifre scelto dalla persona."""
    print("\nQuesto numero è pronto per essere attivato. Scegli un PIN di 6 cifre e segnatelo: è tuo, per sempre.")
    pin = preguntar("PIN di 6 cifre (Invio per farlo più tardi): ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("Resta com'è. Quando vuoi, esegui di nuovo questo.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ Meta ha risposto:", r.get("mal", r))
        return False
    print("✅ Numero attivato")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ Meta ha risposto:", numeros["mal"])
        return 1
    print("✅ La chiave funziona e vede il tuo account di WhatsApp")
    if not numeros.get("data"):
        print("⬜ In quell'account non c'è ancora un numero: aggiungilo in WhatsApp > API Setup > Add phone number")
        return 1
    for n in numeros["data"]:
        print(f"✅ Numero: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ Meta ha risposto:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "la tua applicazione") for a in unidas.get("data", [])]
    if nombres:
        print("✅ I messaggi arrivano a:", ", ".join(nombres))
        return 0
    print("\nManca un ultimo passo: unire la tua applicazione con il tuo numero, perché i messaggi arrivino a n8n.")
    if preguntar("La unisco adesso? Scrivi sì e premi Invio: ").strip().lower() not in ("si", "sí", "s"):
        print("Resta com'è. Quando vuoi, esegui di nuovo questo.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ Meta ha risposto:", r.get("mal", r))
        return 1
    print("✅ Fatto: da adesso i messaggi arrivano alla tua applicazione. Scrivi al numero dell'attività per provare.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import conectar
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/revisar_conexion.py", "Il tuo WhatsApp e Meta")
    cuenta = input("WhatsApp Business Account ID (solo numeri): ").strip()
    if not cuenta.isdigit():
        print("Quel dato è fatto solo di numeri. Si trova nella tua applicazione di Meta: WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("Chiave permanente di Meta (non si vede mentre la incolli): ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
