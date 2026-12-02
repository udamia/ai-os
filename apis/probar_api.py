"""Tests your Claude, OpenAI or Gemini API key with a tiny request.

Usage (on Mac, type python3 instead of python):
    python apis/probar_api.py --configurar claude      saves your key in the .env (it is hidden while you paste it)
    python apis/probar_api.py --ver claude             says whether it found the key and which model it uses, without spending
    python apis/probar_api.py claude "Tell me in one sentence what an API is"
    (instead of claude: openai or gemini)

Reads the key from the .env file in the main folder (ANTHROPIC_API_KEY, OPENAI_API_KEY or
GEMINI_API_KEY) and the model from MODELO_CLAUDE, MODELO_OPENAI or MODELO_GEMINI (see .env.ejemplo).
Claude: create the key inside a workspace. If it is a key without a workspace, fill in
ANTHROPIC_WORKSPACE_ID (the wrkspc_... ID from the Workspaces page of the Console).
The .env is not uploaded to GitHub (it is in .gitignore). This program NEVER shows the key.
Each request uses credit from your API account: set a limit first (chapter 17 of the book).
It only uses what comes with Python: you don't need to install anything.
"""
import getpass
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
# Limit on what each answer can write. Today's models «think» before answering
# and that thinking counts inside this limit: with less, the answer may arrive cut off.
MAX_TOKENS = 4000

EMPRESAS = {
    "claude": {"clave": "ANTHROPIC_API_KEY", "modelo": "MODELO_CLAUDE", "por_defecto": "claude-haiku-5-5",
               "consola": "platform.claude.com (API keys, Billing and Spend limits)"},
    "openai": {"clave": "OPENAI_API_KEY", "modelo": "MODELO_OPENAI", "por_defecto": "gpt-6-luna",
               "consola": "platform.openai.com (API keys, Billing and Limits)"},
    "gemini": {"clave": "GEMINI_API_KEY", "modelo": "MODELO_GEMINI", "por_defecto": "gemini-4-hydrogen",
               "consola": "aistudio.google.com (API keys, Billing and Spend)"},
}


def leer_env():
    """Reads only the .env in this folder (not the computer's variables, on purpose:
    that way Claude Code keeps using your plan and not an API key)."""
    valores = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                valores[k.strip()] = v.strip().strip('"').strip("'")
    return valores


def guardar_env(nuevos):
    """Writes or replaces those lines in the .env, without touching the others."""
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
        return 0, {"error": {"message": f"I couldn't connect ({e}). Check your internet."}}


def preguntar(empresa, clave, modelo, texto, espacio=""):
    """Returns (code, answer as text, tokens read, tokens written, error message).
    espacio: the ID of the Claude workspace (wrkspc_...), only if your key doesn't have one."""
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
            # The answer comes with «steps»: the text is in the steps of type «model_output».
            pasos = [p for p in r.get("steps") or [] if isinstance(p, dict) and p.get("type") == "model_output"]
            salida = r.get("output_text") or texto_de(pasos) or texto_de(r.get("outputs") or [])
            u = r.get("usage", {}) or {}
            return cod, salida, u.get("total_input_tokens") or u.get("input_tokens"), \
                u.get("total_output_tokens") or u.get("output_tokens"), ""
    error = r.get("error")
    if isinstance(error, dict):
        # The message and, if present, the company's code (for example, project_spend_limit_exceeded).
        codigos = [str(error.get("code") or ""), str((error.get("details") or {}).get("error_code") or "")
                   if isinstance(error.get("details"), dict) else ""]
        detalle = " ".join([str(error.get("message") or "")] + [c for c in codigos if c]).strip()
    else:
        detalle = str(error or "")
    return cod, "", None, None, detalle


def texto_de(partes):
    """Joins the text of an answer, whatever shape it comes in (list of parts with 'text')."""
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
        return f"The key is not valid, it expired or you deleted it ({cod}). Create another one in {consola} and save it with --configurar."
    if "workspace" in bajo and "limit" not in bajo:
        return ("Your Claude key has no workspace. The easiest fix: create another key and, when you create it, "
                "choose the workspace (Default or your program's). See apis/LEEME.md.")
    if cod == 402 or "credit" in bajo or "billing" in bajo:
        return f"There is no credit or billing is missing. Check Billing in {consola}."
    if "spend" in bajo or "usage limit" in bajo:
        return f"You reached a spending limit (yours or your account's). Check the spending limits in {consola}."
    if cod == 404 or "model" in bajo:
        return ("The model does not exist or was renamed. Check the company's list of models and change "
                f"the line {EMPRESAS[empresa]['modelo']} in your .env.")
    if cod == 429:
        return "Too many requests or quota reached (429). Wait a minute and try again."
    if cod == 0:
        return detalle
    return f"Error {cod}: {detalle[:300]}"


def main(args):
    if not args or args[0] in ("-h", "--ayuda"):
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        empresa = (args[1] if len(args) > 1 else "").lower()
        if empresa not in EMPRESAS:
            print("Tell me which one: --configurar claude, --configurar openai or --configurar gemini")
            return 1
        nombre = EMPRESAS[empresa]["clave"]
        clave = getpass.getpass(f"Paste your {empresa} key (it is hidden while you paste it) and press Enter: ").strip()
        if not clave:
            print("You didn't paste anything. Run it again when you have the key.")
            return 1
        guardar_env({nombre: clave})
        print(f"Done: I saved {nombre} in your .env (it is not uploaded to GitHub). Test it with: python apis/probar_api.py {empresa} \"Hello\"")
        return 0
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
    empresa = (args[0] if args else "").lower()
    if empresa not in EMPRESAS:
        print("Choose the company: claude, openai or gemini. Example: python apis/probar_api.py claude \"Hello\"")
        return 1
    env = leer_env()
    datos = EMPRESAS[empresa]
    clave = env.get(datos["clave"], "")
    modelo = env.get(datos["modelo"]) or datos["por_defecto"]
    if ver:
        print(f"Company: {empresa} · Key {datos['clave']} in the .env: {'yes' if clave else 'no'} · Model: {modelo}")
        print("I didn't send anything: with --ver nothing is spent.")
        return 0 if clave else 1
    if not clave:
        print(f"I didn't find {datos['clave']} in your .env. Run: python apis/probar_api.py --configurar {empresa}")
        return 1
    texto = " ".join(args[1:]).strip() or "Tell me in one sentence what an API is."
    cod, salida, entrada, salida_tok, detalle = preguntar(empresa, clave, modelo, texto,
                                                          env.get("ANTHROPIC_WORKSPACE_ID", ""))
    if cod != 200:
        print("It didn't work:", explicar(cod, detalle, empresa))
        return 1
    print(salida.strip() or "(The answer arrived empty or cut off: try a shorter request.)")
    print(f"\n[{empresa} · {modelo} · read {entrada if entrada is not None else '?'} tokens · wrote {salida_tok if salida_tok is not None else '?'} tokens]")
    print(f"Check the spending in {datos['consola']}.")
    return 0


if __name__ == "__main__":
    try:  # on Windows, so that an odd character in the answer doesn't stop the program
        sys.stdout.reconfigure(errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
