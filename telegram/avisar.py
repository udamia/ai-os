"""Envia um aviso curto para o seu Telegram. As suas tarefas agendadas usam quando terminam.

Uso (no Mac, escreva python3 em vez de python):
    python telegram/avisar.py --configurar     na primeira vez: guarda o token e o seu chat no .env
    python telegram/avisar.py "Resumo da segunda pronto: está em trabajos/lunes.md"
    python telegram/avisar.py --ver "texto"    mostra o que enviaria, sem enviar nada
    python telegram/avisar.py --mi-chat        mostra o número do seu chat (antes, escreva para o bot)

Lê TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID das variáveis do seu computador ou do
arquivo .env da pasta principal. O .env não sobe para o GitHub (está no .gitignore).
Use um bot só para avisos, diferente do bot do canal do Claude Code: se os dois usarem o
mesmo bot, o Telegram não deixa os dois lerem as mensagens ao mesmo tempo.
Nunca escreva o token neste arquivo. Nunca envie chaves nem dados de clientes.
Só usa o que vem com o Python: você não precisa instalar nada.
"""
import getpass
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:  # O Windows imprime em cp1252 e trava nas letras com acento: forçamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
LARGO_MAXIMO = 1000


def leer_env():
    valores = {}
    if ENV.exists():
        # utf-8-sig: o Bloco de Notas às vezes salva com uma marca invisível no começo.
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                clave, valor = linea.split("=", 1)
                valores[clave.strip()] = valor.strip().strip('"').strip("'")
    for clave in ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"):
        if os.environ.get(clave):
            valores[clave] = os.environ[clave]
    return valores


def guardar_env(nuevos):
    """Escreve ou substitui no .env as linhas de nuevos, sem mexer nas outras."""
    lineas = ENV.read_text(encoding="utf-8-sig").splitlines() if ENV.exists() else []
    pendientes = dict(nuevos)
    salida = []
    for linea in lineas:
        clave = linea.split("=", 1)[0].strip() if "=" in linea and not linea.strip().startswith("#") else None
        if clave in pendientes:
            salida.append(f"{clave}={pendientes.pop(clave)}")
        else:
            salida.append(linea)
    salida += [f"{k}={v}" for k, v in pendientes.items()]
    ENV.write_text("\n".join(salida) + "\n", encoding="utf-8")


def llamar(token, metodo, datos=None):
    url = f"https://api.telegram.org/bot{token}/{metodo}"
    cuerpo = urllib.parse.urlencode(datos).encode() if datos else None
    try:
        with urllib.request.urlopen(url, data=cuerpo, timeout=20) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            detalle = json.loads(e.read().decode()).get("description", "")
        except ValueError:
            detalle = ""
        if e.code == 401:
            return {"ok": False, "description": "o token não é válido. Peça um novo ao @BotFather com /token."}
        if e.code == 409:
            return {"ok": False, "description": "outro programa já está lendo esse bot (o canal do Claude Code?). Use um bot só para avisos."}
        return {"ok": False, "description": detalle or f"erro {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"ok": False, "description": f"Não consegui conectar ao Telegram ({e}). Confira a sua internet."}


def buscar_chats(token):
    respuesta = llamar(token, "getUpdates")
    if not respuesta.get("ok"):
        print("O Telegram não respondeu direito:", respuesta.get("description"))
        return None
    return {u["message"]["chat"]["id"] for u in respuesta.get("result", []) if "message" in u}


def configurar():
    print("Configuração dos avisos. O token fica escondido enquanto você cola e fica só no seu .env.")
    token = getpass.getpass("Cole o token do seu bot de avisos (quem deu foi o @BotFather) e aperte Enter: ").strip()
    if not token:
        print("Você não colou nada. Rode de novo quando tiver o token.")
        return 1
    input("Agora escreva «oi» para esse bot pelo Telegram e aperte Enter aqui... ")
    chats = buscar_chats(token)
    if chats is None:
        return 1
    if len(chats) != 1:
        print("Não encontrei exatamente um chat. Escreva «oi» para o bot (só você) e rode de novo.")
        return 1
    guardar_env({"TELEGRAM_BOT_TOKEN": token, "TELEGRAM_CHAT_ID": str(chats.pop())})
    print("Pronto: guardei o token e o seu chat no .env. Teste com: python telegram/avisar.py \"Olá\"")
    return 0


def main(args):
    if not args:
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        return configurar()
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
        if not args:
            print("Escreva o aviso entre aspas depois de --ver.")
            return 1
    env = leer_env()
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if args[0] == "--mi-chat":
        if not token:
            print("Falta TELEGRAM_BOT_TOKEN no seu .env. Rode: python telegram/avisar.py --configurar")
            return 1
        chats = buscar_chats(token)
        if chats is None:
            return 1
        if not chats:
            print("Não encontrei mensagens. Escreva «oi» para o seu bot e rode de novo.")
            return 1
        print("O número do seu chat:", ", ".join(str(c) for c in chats))
        return 0
    texto = " ".join(args).strip()[:LARGO_MAXIMO]
    if not texto:
        print("Escreva o aviso entre aspas.")
        return 1
    if ver:
        print("Enviaria:", texto)
        print("Token carregado:", "sim" if token else "não", "· Chat carregado:", "sim" if env.get("TELEGRAM_CHAT_ID") else "não")
        return 0
    chat = env.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        print("Falta TELEGRAM_BOT_TOKEN ou TELEGRAM_CHAT_ID no seu .env. Rode: python telegram/avisar.py --configurar")
        return 1
    respuesta = llamar(token, "sendMessage", {"chat_id": chat, "text": texto})
    print("Aviso enviado." if respuesta.get("ok") else f"O Telegram não aceitou: {respuesta.get('description')}")
    return 0 if respuesta.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
