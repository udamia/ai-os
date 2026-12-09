"""Vyzkouší váš API klíč pro Claude, OpenAI nebo Gemini malinkým dotazem.

Použití (na Macu pište python3 místo python):
    python apis/probar_api.py --configurar claude      uloží váš klíč do .env (při vkládání je skrytý)
    python apis/probar_api.py --ver claude             řekne, jestli klíč našel a jaký model používá, bez útraty
    python apis/probar_api.py claude "Vysvětli mi jednou větou, co je API"
    (místo claude: openai nebo gemini)

Klíč čte ze souboru .env v hlavní složce (ANTHROPIC_API_KEY, OPENAI_API_KEY nebo
GEMINI_API_KEY) a model z MODELO_CLAUDE, MODELO_OPENAI nebo MODELO_GEMINI (viz .env.ejemplo).
Claude: klíč vytvořte uvnitř workspace. Pokud je to klíč bez workspace, vyplňte
ANTHROPIC_WORKSPACE_ID (ID wrkspc_... ze stránky Workspaces v konzoli).
Soubor .env se nenahrává na GitHub (je v .gitignore). Tento program klíč NIKDY neukazuje.
Každý dotaz spotřebuje kredit z vašeho API účtu: nejdřív si nastavte limit (kapitola 17 knihy).
Používá jen to, co je součástí Pythonu: nemusíte nic instalovat.
"""
import getpass
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
# Limit toho, kolik může každá odpověď napsat. Dnešní modely před odpovědí „přemýšlejí“
# a to přemýšlení se počítá do tohoto limitu: s menším číslem může odpověď přijít useknutá.
MAX_TOKENS = 4000

EMPRESAS = {
    "claude": {"clave": "ANTHROPIC_API_KEY", "modelo": "MODELO_CLAUDE", "por_defecto": "claude-haiku-5-5",
               "consola": "platform.claude.com (API keys, Billing a Spend limits)"},
    "openai": {"clave": "OPENAI_API_KEY", "modelo": "MODELO_OPENAI", "por_defecto": "gpt-6-luna",
               "consola": "platform.openai.com (API keys, Billing a Limits)"},
    "gemini": {"clave": "GEMINI_API_KEY", "modelo": "MODELO_GEMINI", "por_defecto": "gemini-4-hydrogen",
               "consola": "aistudio.google.com (API keys, Billing a Spend)"},
}


def leer_env():
    """Čte jen .env v této složce (záměrně ne proměnné počítače:
    tak Claude Code dál používá váš tarif, a ne API klíč)."""
    valores = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                valores[k.strip()] = v.strip().strip('"').strip("'")
    return valores


def guardar_env(nuevos):
    """Zapíše nebo nahradí tyto řádky v .env, ostatních se nedotkne."""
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
        return 0, {"error": {"message": f"Nepodařilo se připojit ({e}). Zkontrolujte internet."}}


def preguntar(empresa, clave, modelo, texto, espacio=""):
    """Vrátí (kód, odpověď jako text, přečtené tokeny, napsané tokeny, chybová zpráva).
    espacio: ID workspace v Claude (wrkspc_...), jen pokud ho váš klíč nemá."""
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
            # Odpověď přichází po „krocích“ (steps): text je v krocích typu „model_output“.
            pasos = [p for p in r.get("steps") or [] if isinstance(p, dict) and p.get("type") == "model_output"]
            salida = r.get("output_text") or texto_de(pasos) or texto_de(r.get("outputs") or [])
            u = r.get("usage", {}) or {}
            return cod, salida, u.get("total_input_tokens") or u.get("input_tokens"), \
                u.get("total_output_tokens") or u.get("output_tokens"), ""
    error = r.get("error")
    if isinstance(error, dict):
        # Zpráva a pokud je, i kód firmy (například project_spend_limit_exceeded).
        codigos = [str(error.get("code") or ""), str((error.get("details") or {}).get("error_code") or "")
                   if isinstance(error.get("details"), dict) else ""]
        detalle = " ".join([str(error.get("message") or "")] + [c for c in codigos if c]).strip()
    else:
        detalle = str(error or "")
    return cod, "", None, None, detalle


def texto_de(partes):
    """Spojí text odpovědi, ať přijde v jakékoli podobě (seznam částí s 'text')."""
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
        return f"Klíč není platný, vypršel nebo jste ho smazali ({cod}). Vytvořte jiný v {consola} a uložte ho přes --configurar."
    if "workspace" in bajo and "limit" not in bajo:
        return ("Váš klíč pro Claude nemá workspace. Nejjednodušší řešení: vytvořte jiný klíč a při vytváření "
                "vyberte workspace (Default nebo ten pro váš program). Viz apis/LEEME.md.")
    if cod == 402 or "credit" in bajo or "billing" in bajo:
        return f"Chybí kredit nebo není nastavená fakturace. Zkontrolujte Billing v {consola}."
    if "spend" in bajo or "usage limit" in bajo:
        return f"Narazili jste na limit útraty (svůj nebo limit účtu). Zkontrolujte limity útraty v {consola}."
    if cod == 404 or "model" in bajo:
        return ("Model neexistuje nebo byl přejmenován. Podívejte se do seznamu modelů dané firmy a změňte "
                f"řádek {EMPRESAS[empresa]['modelo']} ve vašem .env.")
    if cod == 429:
        return "Příliš mnoho dotazů nebo vyčerpaná kvóta (429). Počkejte minutu a zkuste to znovu."
    if cod == 0:
        return detalle
    return f"Chyba {cod}: {detalle[:300]}"


def main(args):
    if not args or args[0] in ("-h", "--ayuda"):
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        empresa = (args[1] if len(args) > 1 else "").lower()
        if empresa not in EMPRESAS:
            print("Řekněte mi, kterou: --configurar claude, --configurar openai nebo --configurar gemini")
            return 1
        nombre = EMPRESAS[empresa]["clave"]
        clave = getpass.getpass(f"Vložte svůj klíč pro {empresa} (při vkládání je skrytý) a stiskněte Enter: ").strip()
        if not clave:
            print("Nic jste nevložili. Spusťte to znovu, až budete mít klíč.")
            return 1
        guardar_env({nombre: clave})
        print(f"Hotovo: uložil jsem {nombre} do vašeho .env (nenahrává se na GitHub). Vyzkoušejte ho: python apis/probar_api.py {empresa} \"Ahoj\"")
        return 0
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
    empresa = (args[0] if args else "").lower()
    if empresa not in EMPRESAS:
        print("Vyberte firmu: claude, openai nebo gemini. Příklad: python apis/probar_api.py claude \"Ahoj\"")
        return 1
    env = leer_env()
    datos = EMPRESAS[empresa]
    clave = env.get(datos["clave"], "")
    modelo = env.get(datos["modelo"]) or datos["por_defecto"]
    if ver:
        print(f"Firma: {empresa} · Klíč {datos['clave']} v .env: {'ano' if clave else 'ne'} · Model: {modelo}")
        print("Nic jsem neposlal: s --ver se nic neutratí.")
        return 0 if clave else 1
    if not clave:
        print(f"Ve vašem .env jsem nenašel {datos['clave']}. Spusťte: python apis/probar_api.py --configurar {empresa}")
        return 1
    texto = " ".join(args[1:]).strip() or "Vysvětli mi jednou větou, co je API."
    cod, salida, entrada, salida_tok, detalle = preguntar(empresa, clave, modelo, texto,
                                                          env.get("ANTHROPIC_WORKSPACE_ID", ""))
    if cod != 200:
        print("Nefungovalo to:", explicar(cod, detalle, empresa))
        return 1
    print(salida.strip() or "(Odpověď přišla prázdná nebo useknutá: zkuste kratší dotaz.)")
    print(f"\n[{empresa} · {modelo} · přečteno tokenů: {entrada if entrada is not None else '?'} · napsáno tokenů: {salida_tok if salida_tok is not None else '?'}]")
    print(f"Útratu zkontrolujte v {datos['consola']}.")
    return 0


if __name__ == "__main__":
    try:  # Windows tiskne v cp1250/cp1252 a zasekne se na českých písmenech: vynutíme UTF-8.
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
