"""Conecta o seu bot do Telegram ao seu cérebro. Quem roda é o seu assistente, junto com você (Skill configurar-telegram).

Uso (no Mac, escreva python3 no lugar de python):
    python telegram/conectar.py --revisar        diz o que está pronto e qual é o próximo passo
    python telegram/conectar.py --abrir-llave    abre uma janela para colar a chave do bot (ela não aparece ao colar)
    python telegram/conectar.py --abrir          abre a janela onde o seu cérebro atende o Telegram
    python telegram/conectar.py --vincular       deixa os avisos prontos com o mesmo bot
    python telegram/conectar.py --acceso         cria o atalho na Área de Trabalho

A chave fica guardada no seu computador: na pasta do Claude Code e no seu .env, que não vai para o GitHub.
Este programa nunca mostra a chave. Só usa o que já vem com o Python: não precisa instalar nada.
"""
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:  # O Windows imprime em cp1252: forçamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avisar  # noqa: E402  (o programa dos avisos, nesta mesma pasta)

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home()
ESTADO = Path(os.environ.get("TELEGRAM_STATE_DIR") or CASA / ".claude" / "channels" / "telegram")
CANAL = "plugin:telegram@claude-plugins-official"
NOMBRE_ACCESO = "Meu assistente no Telegram"
FORMA_LLAVE = re.compile(r"^\d{6,12}:[A-Za-z0-9_\-]{30,}$")


def entorno():
    """O ambiente com as pastas onde ficam o Claude Code e o Bun, mesmo que a janela seja antiga."""
    env = dict(os.environ)
    extra = [str(CASA / ".local" / "bin"), str(CASA / ".bun" / "bin")]
    env["PATH"] = os.pathsep.join(extra + [env.get("PATH", "")])
    return env


def programa(nombre):
    return shutil.which(nombre, path=entorno()["PATH"])


def llave_guardada():
    archivo = ESTADO / ".env"
    if archivo.exists():
        for linea in archivo.read_text(encoding="utf-8-sig").splitlines():
            if linea.strip().startswith("TELEGRAM_BOT_TOKEN="):
                return linea.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def acceso_guardado():
    archivo = ESTADO / "access.json"
    if not archivo.exists():
        return {}
    try:
        return json.loads(archivo.read_text(encoding="utf-8-sig"))
    except ValueError:
        return {}


def complemento_instalado():
    claude = programa("claude")
    if not claude:
        return False
    try:
        r = subprocess.run([claude, "plugin", "list"], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=60, env=entorno(), cwd=RAIZ)
    except (OSError, subprocess.TimeoutExpired):
        return False
    return "telegram@claude-plugins-official" in (r.stdout or "")


def guardar_llave():
    print("O seu bot do Telegram deu uma chave para você: um número, dois pontos e muitas letras.")
    print("Cole aqui embaixo e aperte Enter. Ela não aparece ao colar: é assim de propósito, é só sua.\n")
    llave = getpass.getpass("Chave do bot: ").strip()
    if not FORMA_LLAVE.match(llave):
        print("\nIsso não tem o formato de uma chave do Telegram. Copie inteira da conversa com o @BotFather")
        print("(começa com números e tem dois pontos no meio) e tente de novo.")
        return 1
    respuesta = avisar.llamar(llave, "getMe")
    if not respuesta.get("ok"):
        print("\nO Telegram respondeu:", respuesta.get("description"))
        return 1
    ESTADO.mkdir(parents=True, exist_ok=True)
    archivo = ESTADO / ".env"
    otras = [x for x in archivo.read_text(encoding="utf-8-sig").splitlines()
             if x.strip() and not x.strip().startswith("TELEGRAM_BOT_TOKEN=")] if archivo.exists() else []
    archivo.write_text("\n".join(otras + [f"TELEGRAM_BOT_TOKEN={llave}"]) + "\n", encoding="utf-8")
    try:
        os.chmod(archivo, 0o600)
    except OSError:
        pass
    if not avisar.leer_env().get("TELEGRAM_BOT_TOKEN"):  # se você já tinha um bot de avisos, ele fica como está
        avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave})
    print(f"\nPronto! O seu bot é @{respuesta['result'].get('username', '?')} e a chave dele já está guardada.")
    print("Volte ao chat com o seu assistente e diga: «já colei a chave».")
    return 0


def vincular():
    """Com o bot já pareado, o número do seu chat sai da lista de quem está autorizado."""
    permitidos = [str(x) for x in acceso_guardado().get("allowFrom", [])]
    if len(permitidos) != 1:
        print("Primeiro pareie o seu Telegram com o código que o bot der a você." if not permitidos else
              f"Há {len(permitidos)} pessoas na lista do bot. Deixe só a sua com /telegram:access e rode isto de novo.")
        return 1
    env = avisar.leer_env()
    if env.get("TELEGRAM_BOT_TOKEN") and env["TELEGRAM_BOT_TOKEN"] != llave_guardada():
        print("Você já tem um bot de avisos próprio no seu .env: deixo como está.")
        return 0
    avisar.guardar_env({"TELEGRAM_BOT_TOKEN": llave_guardada(), "TELEGRAM_CHAT_ID": permitidos[0]})
    print('Avisos prontos com o mesmo bot. Teste: python telegram/avisar.py "Oi, sou o seu cérebro"')
    return 0


def abrir_ventana(orden, titulo):
    """Abre um terminal à vista, já na pasta do cérebro."""
    if sys.platform == "win32":
        subprocess.Popen(f'cmd /k title {titulo} & {orden}', cwd=RAIZ, env=entorno(),
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif sys.platform == "darwin":
        linea = f'export PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"; cd "{RAIZ}" && {orden}'
        guion = 'tell application "Terminal" to do script ' + json.dumps(linea, ensure_ascii=False)
        subprocess.run(["osascript", "-e", guion, "-e", 'tell application "Terminal" to activate'], check=False)
    else:
        print(f"Abra um terminal e escreva:\n  cd '{RAIZ}'\n  {orden}")
        return 0
    print("Abri uma janela para você: continue por lá.")
    return 0


def escritorio():
    if sys.platform == "win32":
        r = subprocess.run(["powershell", "-NoProfile", "-Command", "[Environment]::GetFolderPath('Desktop')"],
                           capture_output=True, text=True)
        if r.stdout.strip():
            return Path(r.stdout.strip())
    return CASA / "Desktop"


def crear_acceso(carpeta=None):
    carpeta = Path(carpeta) if carpeta else escritorio()
    if not carpeta.exists():
        print(f"Não encontrei a pasta {carpeta}. Me passe outra: --acceso <carpeta>")
        return 1
    if sys.platform == "win32":
        destino = carpeta / f"{NOMBRE_ACCESO}.bat"
        # chcp 65001: para entender uma pasta com acentos
        texto = ("@echo off\r\nchcp 65001 >nul\r\n" f"title {NOMBRE_ACCESO}\r\n"
                 'set "PATH=%USERPROFILE%\\.local\\bin;%USERPROFILE%\\.bun\\bin;%PATH%"\r\n'
                 f'cd /d "{RAIZ}"\r\nclaude --channels {CANAL}\r\npause\r\n')
        destino.write_bytes(texto.encode("utf-8"))
    else:
        destino = carpeta / f"{NOMBRE_ACCESO}.command"
        destino.write_text('#!/bin/bash\nexport PATH="$HOME/.local/bin:$HOME/.bun/bin:$PATH"\n'
                           f'cd "{RAIZ}"\nclaude --channels {CANAL}\n', encoding="utf-8")
        os.chmod(destino, 0o755)
    print(f"Criei «{destino.name}» em {carpeta}. Dois cliques e o seu assistente atende o Telegram.")
    return 0


def revisar():
    llave = llave_guardada()
    acceso = acceso_guardado()
    permitidos = acceso.get("allowFrom", [])
    bot = avisar.llamar(llave, "getMe") if llave else {"ok": False}
    env = avisar.leer_env()
    pasos = [
        (bool(programa("claude")), "Claude Code no terminal", "instalar (Passo 2 da Skill configurar-telegram)"),
        (bool(programa("bun")), "Bun, o programa que une o Telegram ao Claude", "instalar (Passo 2 da Skill configurar-telegram)"),
        (complemento_instalado(), "O complemento do Telegram", "claude plugin install telegram@claude-plugins-official"),
        (bool(bot.get("ok")), f"O seu bot{' @' + bot['result'].get('username', '') if bot.get('ok') else ''}",
         "python telegram/conectar.py --abrir-llave" if not llave else f"O Telegram respondeu: {bot.get('description')}"),
        (bool(permitidos), "O seu Telegram pareado", "python telegram/conectar.py --abrir, e escrever «oi» para o bot"),
        (acceso.get("dmPolicy") == "allowlist" and len(permitidos) == 1, "O bot responde só a você",
         "na janela do Telegram: /telegram:access policy allowlist"),
        (bool(env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_CHAT_ID")), "Os avisos no celular",
         "python telegram/conectar.py --vincular"),
    ]
    sigue = None
    for listo, que, como in pasos:
        print(("✅ " if listo else "⬜ ") + que)
        if not listo and sigue is None:
            sigue = como
    print("\n" + (f"O próximo passo: {sigue}" if sigue else "O Telegram está pronto. Abra com: python telegram/conectar.py --abrir"))
    return 0 if sigue is None else 1


def main(args):
    orden = args[0] if args else "--ayuda"
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        python = "python" if sys.platform == "win32" else "python3"
        return abrir_ventana(f"{python} telegram/conectar.py --llave", "A chave do seu bot")
    if orden == "--abrir":
        if not programa("claude"):
            print("Primeiro instale o Claude Code no terminal (Skill configurar-telegram, Passo 2).")
            return 1
        return abrir_ventana(f"claude --channels {CANAL}", NOMBRE_ACCESO)
    if orden == "--vincular":
        return vincular()
    if orden == "--acceso":
        return crear_acceso(args[1] if len(args) > 1 else None)
    print(__doc__)
    return 0 if orden in ("--ayuda", "--help", "-h") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
