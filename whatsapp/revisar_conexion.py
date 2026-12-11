"""Confere se o número de WhatsApp do seu negócio está bem ligado ao seu aplicativo da Meta, e completa o que faltar.

Uso (no Mac, escreva python3 no lugar de python):
    python whatsapp/revisar_conexion.py --abrir     abre uma janela para fazer com calma
    python whatsapp/revisar_conexion.py             o mesmo, nesta janela

Pede a chave permanente da Meta e o WhatsApp Business Account ID (Skill configurar-meta, Passo 5).
A chave não aparece ao colar, não é guardada e não sai desta janela.
Só usa o que já vem com o Python: não precisa instalar nada.
"""
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # O Windows imprime em cp1252: forçamos UTF-8.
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
        return {"mal": "a chave venceu ou não está completa. Gere outra (Skill configurar-meta, Passo 5)." if error.get("code") == 190
                else error.get("message") or f"erro {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"mal": f"não consegui me conectar à Meta ({e}). Confira a internet."}


def activar(llave, numero, preguntar):
    """Um número próprio se ativa uma vez só, com um PIN de 6 números que a pessoa escolhe."""
    print("\nEste número está pronto para ser ativado. Escolha um PIN de 6 números e anote: é seu, para sempre.")
    pin = preguntar("PIN de 6 números (Enter para deixar para depois): ").strip()
    if not (pin.isdigit() and len(pin) == 6):
        print("Fica como está. Quando quiser, rode isto de novo.")
        return False
    r = llamar("POST", f"{numero['id']}/register", llave, messaging_product="whatsapp", pin=pin)
    if not r.get("success"):
        print("⬜ A Meta respondeu:", r.get("mal", r))
        return False
    print("✅ Número ativado")
    return True


def revisar(llave, cuenta, preguntar=input):
    numeros = llamar("GET", f"{cuenta}/phone_numbers", llave, fields="display_phone_number,verified_name,quality_rating,platform_type")
    if numeros.get("mal"):
        print("⬜ A Meta respondeu:", numeros["mal"])
        return 1
    print("✅ A chave funciona e vê a sua conta do WhatsApp")
    if not numeros.get("data"):
        print("⬜ Ainda não há um número nessa conta: adicione em WhatsApp > API Setup > Add phone number")
        return 1
    for n in numeros["data"]:
        print(f"✅ Número: {n.get('display_phone_number')} · {n.get('verified_name')}")
        if n.get("platform_type") != "CLOUD_API" and not activar(llave, n, preguntar):
            return 1
    unidas = llamar("GET", f"{cuenta}/subscribed_apps", llave)
    if unidas.get("mal"):
        print("⬜ A Meta respondeu:", unidas["mal"])
        return 1
    nombres = [a.get("whatsapp_business_api_data", {}).get("name", "o seu aplicativo") for a in unidas.get("data", [])]
    if nombres:
        print("✅ As mensagens chegam em:", ", ".join(nombres))
        return 0
    print("\nFalta um último passo: ligar o seu aplicativo ao seu número, para as mensagens chegarem ao n8n.")
    if preguntar("Ligo agora? Escreva sim e aperte Enter: ").strip().lower() not in ("si", "sí", "s"):
        print("Fica como está. Quando quiser, rode isto de novo.")
        return 1
    r = llamar("POST", f"{cuenta}/subscribed_apps", llave)
    if not r.get("success"):
        print("⬜ A Meta respondeu:", r.get("mal", r))
        return 1
    print("✅ Pronto: a partir de agora as mensagens chegam ao seu aplicativo. Escreva para o número do negócio para testar.")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if "--abrir" in args:
        sys.path.insert(0, str(RAIZ / "telegram"))
        import conectar
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} whatsapp/revisar_conexion.py", "O seu WhatsApp e a Meta")
    cuenta = input("WhatsApp Business Account ID (só números): ").strip()
    if not cuenta.isdigit():
        print("Esse dado é só de números. Está no seu aplicativo da Meta: WhatsApp > API Setup.")
        return 1
    llave = getpass.getpass("Chave permanente da Meta (ela não aparece ao colar): ").strip()
    return revisar(llave, cuenta)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
