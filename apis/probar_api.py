"""Testa a sua chave de API do Claude, da OpenAI ou do Gemini com um pedido bem pequeno.

Uso (no Mac, escreva python3 em vez de python):
    python apis/probar_api.py --configurar claude      guarda a sua chave no .env (fica escondida enquanto você cola)
    python apis/probar_api.py --ver claude             diz se encontrou a chave e que modelo usa, sem gastar
    python apis/probar_api.py claude "Me diga numa frase o que é uma API"
    (em vez de claude: openai ou gemini)

Lê a chave do arquivo .env da pasta principal (ANTHROPIC_API_KEY, OPENAI_API_KEY ou
GEMINI_API_KEY) e o modelo de MODELO_CLAUDE, MODELO_OPENAI ou MODELO_GEMINI (veja .env.ejemplo).
Claude: crie a chave dentro de um workspace. Se for uma chave sem workspace, preencha
ANTHROPIC_WORKSPACE_ID (o ID wrkspc_... da página Workspaces do Console).
O .env não sobe para o GitHub (está no .gitignore). Este programa NUNCA mostra a chave.
Cada pedido usa crédito da sua conta de API: antes, coloque um limite (capítulo 17 do livro).
Só usa o que vem com o Python: você não precisa instalar nada.
"""
import getpass
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
# Limite do que cada resposta pode escrever. Os modelos de hoje «pensam» antes de responder
# e esse raciocínio conta dentro deste limite: com menos, a resposta pode chegar cortada.
MAX_TOKENS = 4000

EMPRESAS = {
    "claude": {"clave": "ANTHROPIC_API_KEY", "modelo": "MODELO_CLAUDE", "por_defecto": "claude-haiku-5-5",
               "consola": "platform.claude.com (API keys, Billing e Spend limits)"},
    "openai": {"clave": "OPENAI_API_KEY", "modelo": "MODELO_OPENAI", "por_defecto": "gpt-6-luna",
               "consola": "platform.openai.com (API keys, Billing e Limits)"},
    "gemini": {"clave": "GEMINI_API_KEY", "modelo": "MODELO_GEMINI", "por_defecto": "gemini-4-hydrogen",
               "consola": "aistudio.google.com (API keys, Billing e Spend)"},
}


def leer_env():
    """Lê só o .env desta pasta (não as variáveis do computador, de propósito:
    assim o Claude Code continua usando o seu plano e não uma chave de API)."""
    valores = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                valores[k.strip()] = v.strip().strip('"').strip("'")
    return valores


def guardar_env(nuevos):
    """Escreve ou substitui essas linhas no .env, sem mexer nas outras."""
    lineas = ENV.read_text(encoding="utf-8-sig").splitlines() if ENV.exists() else []
    pendientes = dict(nuevos)
    salida = []
    for linea in lineas:
        sin_numeral = linea.strip().lstrip("#").strip()
        clave = sin_numeral.split("=", 1)[0].strip() if "=" in sin_numeral else None
        if clave in pendientes:
            salida.append(f"{clave}={pendientes.pop(clave)}")
        else:
            salida.append(linea)
    salida += [f"{k}={v}" for k, v in pendientes.items()]
    ENV.write_text("\n".join(salida) + "\n", encoding="utf-8")


def pedido_http(url, cabeceras, cuerpo):
    datos = json.dumps(cuerpo).encode("utf-8")
    req = urllib.request.Request(url, data=datos, headers={"content-type": "application/json", **cabeceras})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return 200, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode("utf-8"))
        except ValueError:
            return e.code, {}
    except (urllib.error.URLError, TimeoutError) as e:
        return 0, {"error": {"message": f"Não consegui conectar ({e}). Confira a sua internet."}}


def preguntar(empresa, clave, modelo, texto, espacio=""):
    """Devolve (código, resposta em texto, tokens lidos, tokens escritos, mensagem de erro).
    espacio: o ID do workspace do Claude (wrkspc_...), só se a sua chave não tiver um."""
    if empresa == "claude":
        cabeceras = {"x-api-key": clave, "anthropic-version": "2026-10-21"}
        if espacio:
            cabeceras["anthropic-workspace-id"] = espacio
        cod, r = pedido_http("https://api.anthropic.com/v1/messages", cabeceras,
                             {"model": modelo, "max_tokens": MAX_TOKENS,
                              "messages": [{"role": "user", "content": texto}]})
        if cod == 200:
            salida = "".join(b.get("text", "") for b in r.get("content", []) if b.get("type") == "text")
            u = r.get("usage", {})
            return cod, salida, u.get("input_tokens"), u.get("output_tokens"), ""
    elif empresa == "openai":
        cod, r = pedido_http("https://api.openai.com/v1/responses",
                             {"Authorization": f"Bearer {clave}"},
                             {"model": modelo, "input": texto, "max_output_tokens": MAX_TOKENS})
        if cod == 200:
            salida = r.get("output_text") or "".join(
                c.get("text", "") for o in r.get("output", []) for c in o.get("content", []) or []
                if c.get("type") == "output_text")
            u = r.get("usage", {})
            return cod, salida, u.get("input_tokens"), u.get("output_tokens"), ""
    else:
        cod, r = pedido_http("https://generativelanguage.googleapis.com/v1beta/interactions",
                             {"x-goog-api-key": clave, "Api-Revision": "2026-05-20"},
                             {"model": modelo, "input": texto})
        if cod == 200:
            # A resposta vem com «steps»: o texto está nos passos do tipo «model_output».
            pasos = [p for p in r.get("steps") or [] if isinstance(p, dict) and p.get("type") == "model_output"]
            salida = r.get("output_text") or texto_de(pasos) or texto_de(r.get("outputs") or [])
            u = r.get("usage", {}) or {}
            return cod, salida, u.get("total_input_tokens") or u.get("input_tokens"), \
                u.get("total_output_tokens") or u.get("output_tokens"), ""
    error = r.get("error")
    if isinstance(error, dict):
        # A mensagem e, se vier, o código da empresa (por exemplo, project_spend_limit_exceeded).
        codigos = [str(error.get("code") or ""), str((error.get("details") or {}).get("error_code") or "")
                   if isinstance(error.get("details"), dict) else ""]
        detalle = " ".join([str(error.get("message") or "")] + [c for c in codigos if c]).strip()
    else:
        detalle = str(error or "")
    return cod, "", None, None, detalle


def texto_de(partes):
    """Junta o texto de uma resposta, venha no formato que vier (lista de partes com 'text')."""
    out = []
    for p in partes if isinstance(partes, list) else [partes]:
        if isinstance(p, dict):
            if isinstance(p.get("text"), str):
                out.append(p["text"])
            for k in ("content", "parts"):
                if k in p:
                    out.append(texto_de(p[k]))
    return "".join(out)


def explicar(cod, detalle, empresa):
    consola = EMPRESAS[empresa]["consola"]
    bajo = detalle.lower()
    if cod == 401 or cod == 403:
        return f"A chave não é válida, venceu ou você apagou ({cod}). Crie outra em {consola} e guarde com --configurar."
    if "workspace" in bajo and "limit" not in bajo:
        return ("A sua chave do Claude não tem workspace. O mais fácil: crie outra chave e, ao criar, "
                "escolha o workspace (Default ou o do seu programa). Veja apis/LEEME.md.")
    if cod == 402 or "credit" in bajo or "billing" in bajo:
        return f"Não há crédito ou falta a cobrança configurada. Confira Billing em {consola}."
    if "spend" in bajo or "usage limit" in bajo:
        return f"Você chegou a um limite de gasto (seu ou da conta). Confira os limites de gasto em {consola}."
    if cod == 404 or "model" in bajo:
        return ("O modelo não existe ou mudou de nome. Confira a lista de modelos da empresa e troque "
                f"a linha {EMPRESAS[empresa]['modelo']} no seu .env.")
    if cod == 429:
        return "Pedidos demais ou cota atingida (429). Espere um minuto e tente de novo."
    if cod == 0:
        return detalle
    return f"Erro {cod}: {detalle[:300]}"


def main(args):
    if not args or args[0] in ("-h", "--ayuda"):
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        empresa = (args[1] if len(args) > 1 else "").lower()
        if empresa not in EMPRESAS:
            print("Diga qual: --configurar claude, --configurar openai ou --configurar gemini")
            return 1
        nombre = EMPRESAS[empresa]["clave"]
        clave = getpass.getpass(f"Cole a sua chave do {empresa} (fica escondida enquanto você cola) e aperte Enter: ").strip()
        if not clave:
            print("Você não colou nada. Rode de novo quando tiver a chave.")
            return 1
        guardar_env({nombre: clave})
        print(f"Pronto: guardei {nombre} no seu .env (não sobe para o GitHub). Teste com: python apis/probar_api.py {empresa} \"Olá\"")
        return 0
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
    empresa = (args[0] if args else "").lower()
    if empresa not in EMPRESAS:
        print("Escolha a empresa: claude, openai ou gemini. Exemplo: python apis/probar_api.py claude \"Olá\"")
        return 1
    env = leer_env()
    datos = EMPRESAS[empresa]
    clave = env.get(datos["clave"], "")
    modelo = env.get(datos["modelo"]) or datos["por_defecto"]
    if ver:
        print(f"Empresa: {empresa} · Chave {datos['clave']} no .env: {'sim' if clave else 'não'} · Modelo: {modelo}")
        print("Não enviei nada: com --ver não se gasta nada.")
        return 0 if clave else 1
    if not clave:
        print(f"Não encontrei {datos['clave']} no seu .env. Rode: python apis/probar_api.py --configurar {empresa}")
        return 1
    texto = " ".join(args[1:]).strip() or "Me diga numa frase o que é uma API."
    cod, salida, entrada, salida_tok, detalle = preguntar(empresa, clave, modelo, texto,
                                                          env.get("ANTHROPIC_WORKSPACE_ID", ""))
    if cod != 200:
        print("Não funcionou:", explicar(cod, detalle, empresa))
        return 1
    print(salida.strip() or "(A resposta chegou vazia ou cortada: tente um pedido mais curto.)")
    print(f"\n[{empresa} · {modelo} · leu {entrada if entrada is not None else '?'} tokens · escreveu {salida_tok if salida_tok is not None else '?'} tokens]")
    print(f"Confira o gasto em {datos['consola']}.")
    return 0


if __name__ == "__main__":
    try:  # O Windows imprime em cp1252 e trava nas letras com acento: forçamos UTF-8.
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
