"""Kipróbálja a Claude, az OpenAI vagy a Gemini API-kulcsodat egy egészen kicsi kéréssel.

Használat (Macen python helyett python3-at írj):
    python apis/probar_api.py --configurar claude      elmenti a kulcsodat a .env fájlba (beillesztéskor nem látszik)
    python apis/probar_api.py --ver claude             megmondja, megvan-e a kulcs és melyik modellt használja, költség nélkül
    python apis/probar_api.py claude "Mondd el egy mondatban, mi az az API"
    (claude helyett: openai vagy gemini)

A kulcsot a fő mappában lévő .env fájlból olvassa (ANTHROPIC_API_KEY, OPENAI_API_KEY vagy
GEMINI_API_KEY), a modellt pedig a MODELO_CLAUDE, MODELO_OPENAI vagy MODELO_GEMINI sorból (lásd .env.ejemplo).
Claude: a kulcsot egy munkaterületen (workspace) belül hozd létre. Ha a kulcsodhoz nem tartozik munkaterület,
töltsd ki az ANTHROPIC_WORKSPACE_ID sort (a wrkspc_... azonosító a Konzol Workspaces oldaláról).
A .env nem kerül fel a GitHubra (benne van a .gitignore-ban). Ez a program SOHA nem mutatja meg a kulcsot.
Minden kérés az API-fiókod egyenlegéből fogy: előtte állíts be költségkeretet (a könyv 17. fejezete).
Csak azt használja, ami a Pythonban eleve benne van: semmit nem kell telepíteni.
"""
import getpass
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
# Ennyit írhat legfeljebb egy válasz. A mai modellek „gondolkodnak” válasz előtt,
# és ez a gondolkodás is beleszámít a keretbe: ha kevesebb, a válasz csonkán érkezhet.
MAX_TOKENS = 4000

EMPRESAS = {
    "claude": {"clave": "ANTHROPIC_API_KEY", "modelo": "MODELO_CLAUDE", "por_defecto": "claude-haiku-5-5",
               "consola": "platform.claude.com (API keys, Billing és Spend limits)"},
    "openai": {"clave": "OPENAI_API_KEY", "modelo": "MODELO_OPENAI", "por_defecto": "gpt-6-luna",
               "consola": "platform.openai.com (API keys, Billing és Limits)"},
    "gemini": {"clave": "GEMINI_API_KEY", "modelo": "MODELO_GEMINI", "por_defecto": "gemini-4-hydrogen",
               "consola": "aistudio.google.com (API keys, Billing és Spend)"},
}


def leer_env():
    """Csak ennek a mappának a .env fájlját olvassa (a számítógép változóit szándékosan nem:
    így a Claude Code továbbra is az előfizetésedet használja, nem egy API-kulcsot)."""
    valores = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                valores[k.strip()] = v.strip().strip('"').strip("'")
    return valores


def guardar_env(nuevos):
    """Beírja vagy lecseréli ezeket a sorokat a .env-ben, a többihez nem nyúl."""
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
        return 0, {"error": {"message": f"nem sikerült kapcsolódnom ({e}). Nézd meg az internetet."}}


def preguntar(empresa, clave, modelo, texto, espacio=""):
    """Visszaadja: (kód, a válasz szövege, beolvasott tokenek, megírt tokenek, hibaüzenet).
    espacio: a Claude-munkaterület azonosítója (wrkspc_...), csak ha a kulcsodhoz nem tartozik ilyen."""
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
            # A válaszban „steps” van: a szöveg a „model_output” típusú lépésekben található.
            pasos = [p for p in r.get("steps") or [] if isinstance(p, dict) and p.get("type") == "model_output"]
            salida = r.get("output_text") or texto_de(pasos) or texto_de(r.get("outputs") or [])
            u = r.get("usage", {}) or {}
            return cod, salida, u.get("total_input_tokens") or u.get("input_tokens"), \
                u.get("total_output_tokens") or u.get("output_tokens"), ""
    error = r.get("error")
    if isinstance(error, dict):
        # Az üzenet és, ha van, a cég saját hibakódja (például project_spend_limit_exceeded).
        codigos = [str(error.get("code") or ""), str((error.get("details") or {}).get("error_code") or "")
                   if isinstance(error.get("details"), dict) else ""]
        detalle = " ".join([str(error.get("message") or "")] + [c for c in codigos if c]).strip()
    else:
        detalle = str(error or "")
    return cod, "", None, None, detalle


def texto_de(partes):
    """Összerakja a válasz szövegét, bármilyen formában jön is (részek listája 'text' mezővel)."""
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
        return f"A kulcs nem érvényes, lejárt vagy törölted ({cod}). Hozz létre egy újat itt: {consola}, és mentsd el a --configurar paranccsal."
    if "workspace" in bajo and "limit" not in bajo:
        return ("A Claude-kulcsodhoz nem tartozik munkaterület. A legegyszerűbb: hozz létre egy új kulcsot, és közben "
                "válaszd ki a munkaterületet (Default vagy a programodé). Lásd: apis/LEEME.md.")
    if cod == 402 or "credit" in bajo or "billing" in bajo:
        return f"Nincs egyenleg, vagy hiányzik a fizetési beállítás. Nézd meg a Billing részt itt: {consola}."
    if "spend" in bajo or "usage limit" in bajo:
        return f"Elérted a költségkeretet (a sajátodat vagy a fiókodét). Nézd meg a költségkereteket itt: {consola}."
    if cod == 404 or "model" in bajo:
        return ("A modell nem létezik, vagy átnevezték. Nézd meg a cég modelljeinek listáját, és írd át "
                f"a {EMPRESAS[empresa]['modelo']} sort a .env fájlodban.")
    if cod == 429:
        return "Túl sok kérés, vagy elfogyott a keret (429). Várj egy percet, és próbáld újra."
    if cod == 0:
        return detalle
    return f"Hiba {cod}: {detalle[:300]}"


def main(args):
    if not args or args[0] in ("-h", "--ayuda"):
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        empresa = (args[1] if len(args) > 1 else "").lower()
        if empresa not in EMPRESAS:
            print("Melyiket? --configurar claude, --configurar openai vagy --configurar gemini")
            return 1
        nombre = EMPRESAS[empresa]["clave"]
        clave = getpass.getpass(f"Illeszd be a(z) {empresa} kulcsodat (beillesztés közben nem látszik), és nyomj Entert: ").strip()
        if not clave:
            print("Nem illesztettél be semmit. Futtasd újra, ha megvan a kulcs.")
            return 1
        guardar_env({nombre: clave})
        print(f"Kész: elmentettem a(z) {nombre} kulcsot a .env fájlodba (nem kerül fel a GitHubra). Próbáld ki így: python apis/probar_api.py {empresa} \"Hola\"")
        return 0
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
    empresa = (args[0] if args else "").lower()
    if empresa not in EMPRESAS:
        print("Válaszd ki a céget: claude, openai vagy gemini. Például: python apis/probar_api.py claude \"Hola\"")
        return 1
    env = leer_env()
    datos = EMPRESAS[empresa]
    clave = env.get(datos["clave"], "")
    modelo = env.get(datos["modelo"]) or datos["por_defecto"]
    if ver:
        print(f"Cég: {empresa} · {datos['clave']} kulcs a .env-ben: {'igen' if clave else 'nem'} · Modell: {modelo}")
        print("Nem küldtem semmit: a --ver nem kerül pénzbe.")
        return 0 if clave else 1
    if not clave:
        print(f"Nem találom a(z) {datos['clave']} kulcsot a .env fájlodban. Futtasd ezt: python apis/probar_api.py --configurar {empresa}")
        return 1
    texto = " ".join(args[1:]).strip() or "Mondd el egy mondatban, mi az az API."
    cod, salida, entrada, salida_tok, detalle = preguntar(empresa, clave, modelo, texto,
                                                          env.get("ANTHROPIC_WORKSPACE_ID", ""))
    if cod != 200:
        print("Nem sikerült:", explicar(cod, detalle, empresa))
        return 1
    print(salida.strip() or "(A válasz üresen vagy csonkán érkezett: próbáld egy rövidebb kéréssel.)")
    print(f"\n[{empresa} · {modelo} · beolvasott {entrada if entrada is not None else '?'} tokent · megírt {salida_tok if salida_tok is not None else '?'} tokent]")
    print(f"A költséget itt nézheted meg: {datos['consola']}.")
    return 0


if __name__ == "__main__":
    try:  # Windowson ne álljon le a program egy furcsa betű miatt a válaszban
        sys.stdout.reconfigure(errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
