"""Проверява дали номерът на бизнеса ви в WhatsApp е правилно свързан с приложението ви на Meta и допълва, каквото липсва.

Употреба (на Mac пишете python3 вместо python):
    python whatsapp/revisar_conexion.py --abrir     отваря прозорец, за да го направите спокойно
    python whatsapp/revisar_conexion.py             същото, в този прозорец

Иска постоянния ключ на Meta и WhatsApp Business Account ID (Skill configurar-meta, Стъпка 5).
Ключът не се вижда, докато го поставяте, не се записва и не излиза от този прозорец.
Ползва само това, което идва с Python: не е нужно да инсталирате нищо.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows пише в cp1252: налагаме UTF-8.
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
        return {"mal": "ключът е изтекъл или не е пълен. Създайте нов (Skill configurar-meta, Стъпка 5)." if error.get("code") == 190
                else error.get("message") or f"грешка {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"не успях да се свържа с Meta ({e}). Проверете интернета."}


def activar(llave, numero, preguntar):
    """Собственият номер се активира само веднъж, с 6-цифрен PIN, който човекът избира."""
    print("\nТози номер е готов за активиране. Изберете 6-цифрен PIN и си го запишете: той е ваш, завинаги.")
    pin = preguntar("6-цифрен PIN (Enter, за да го оставите за по-късно): ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("Остава както е. Когато пожелаете, изпълнете това пак.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ Meta отговори:", r.get("mal", r))
        return False
    print("✅ Номерът е активиран")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ Meta отговори:", numeros["mal"])
        return 1
    print("✅ Ключът работи и вижда профила ви в WhatsApp")
    if not numeros.get("data"):
        print("⬜ В този профил още няма номер: добавете го в WhatsApp > API Setup > Add phone number")
        return 1
    for n in numeros["data"]:
        print(f"✅ Номер: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ Meta отговори:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "вашето приложение") for a in unidas.get("data", [])]
    if nombres:
        print("✅ Съобщенията пристигат в:", ", ".join(nombres))
        return 0
    print("\nОстава последна стъпка: да свържете приложението си с номера си, за да стигат съобщенията до n8n.")
    if preguntar("Да го свържа ли сега? Напишете да и натиснете Enter: ").strip().lower() not in ("si", "sí", "s"):
        print("Остава както е. Когато пожелаете, изпълнете това пак.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ Meta отговори:", r.get("mal", r))
        return 1
    print("✅ Готово: отсега съобщенията стигат до приложението ви. Пишете на номера на бизнеса, за да пробвате.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import conectar
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/revisar_conexion.py", "Вашият WhatsApp и Meta")
    cuenta = input("WhatsApp Business Account ID (само цифри): ").strip()
    if not cuenta.isdigit():
        print("Тази информация е само от цифри. Ще я намерите в приложението си на Meta: WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("Постоянен ключ на Meta (не се вижда, докато го поставяте): ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
