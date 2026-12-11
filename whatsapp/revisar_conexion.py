"""İşletmenizin WhatsApp numarasının Meta uygulamanıza doğru bağlı olup olmadığını kontrol eder ve eksik varsa tamamlar.

Kullanım (Mac'te python yerine python3 yazın):
    python whatsapp/revisar_conexion.py --abrir     rahatça yapmanız için bir pencere açar
    python whatsapp/revisar_conexion.py             aynısı, bu pencerede

Sizden kalıcı Meta anahtarını ve WhatsApp Business Account ID'yi ister (Skill configurar-meta, Adım 5).
Anahtar yapıştırırken görünmez, kaydedilmez ve bu pencereden dışarı çıkmaz.
Yalnızca Python ile gelenleri kullanır: hiçbir şey kurmanız gerekmez.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # Windows cp1252 ile yazar: UTF-8'i zorunlu kılıyoruz.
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
        return {"mal": "anahtarın süresi dolmuş ya da tamamı yok. Yenisini oluşturun (Skill configurar-meta, Adım 5)." if error.get("code") == 190
                else error.get("message") or f"hata {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"Meta'ya bağlanamadım ({e}). İnternet bağlantınızı kontrol edin."}


def activar(llave, numero, preguntar):
    """Kendi numaranız yalnızca bir kez, kişinin seçtiği 6 haneli bir PIN ile etkinleştirilir."""
    print("\nBu numara etkinleştirilmeye hazır. 6 haneli bir PIN seçip not edin: artık hep sizin.")
    pin = preguntar("6 haneli PIN (sonraya bırakmak için Enter): ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("Olduğu gibi kalıyor. İstediğinizde bunu yeniden çalıştırın.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ Meta'nın cevabı:", r.get("mal", r))
        return False
    print("✅ Numara etkinleştirildi")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ Meta'nın cevabı:", numeros["mal"])
        return 1
    print("✅ Anahtar çalışıyor ve WhatsApp hesabınızı görüyor")
    if not numeros.get("data"):
        print("⬜ Bu hesapta henüz numara yok: WhatsApp > API Setup > Add phone number bölümünden ekleyin")
        return 1
    for n in numeros["data"]:
        print(f"✅ Numara: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ Meta'nın cevabı:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "uygulamanız") for a in unidas.get("data", [])]
    if nombres:
        print("✅ Mesajların ulaştığı yer:", ", ".join(nombres))
        return 0
    print("\nSon bir adım kaldı: mesajlar n8n'e ulaşsın diye uygulamanızı numaranıza bağlamak.")
    if preguntar("Şimdi bağlayayım mı? evet yazıp Enter'a basın: ").strip().lower() not in ("si", "sí", "s"):
        print("Olduğu gibi kalıyor. İstediğinizde bunu yeniden çalıştırın.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ Meta'nın cevabı:", r.get("mal", r))
        return 1
    print("✅ Hazır: artık mesajlar uygulamanıza ulaşıyor. Denemek için işletme numarasına yazın.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import conectar
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/revisar_conexion.py", "WhatsApp'ınız ve Meta")
    cuenta = input("WhatsApp Business Account ID (yalnızca rakam): ").strip()
    if not cuenta.isdigit():
        print("Bu bilgi yalnızca rakamlardan oluşur. Meta uygulamanızda bulunur: WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("Kalıcı Meta anahtarı (yapıştırırken görünmez): ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
