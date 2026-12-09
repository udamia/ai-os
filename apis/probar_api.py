"""Teste votre clé d'API Claude, OpenAI ou Gemini avec une toute petite demande.

Utilisation (sur Mac, tapez python3 au lieu de python) :
    python apis/probar_api.py --configurar claude      enregistre votre clé dans le .env (elle reste cachée pendant que vous la collez)
    python apis/probar_api.py --ver claude             dit s'il a trouvé la clé et quel modèle il utilise, sans rien dépenser
    python apis/probar_api.py claude "Dis-moi en une phrase ce qu'est une API"
    (au lieu de claude : openai ou gemini)

Lit la clé dans le fichier .env du dossier principal (ANTHROPIC_API_KEY, OPENAI_API_KEY ou
GEMINI_API_KEY) et le modèle dans MODELO_CLAUDE, MODELO_OPENAI ou MODELO_GEMINI (voir .env.ejemplo).
Claude : créez la clé dans un espace de travail. Si c'est une clé sans espace de travail, remplissez
ANTHROPIC_WORKSPACE_ID (l'identifiant wrkspc_... de la page Workspaces de la Console).
Le .env n'est pas envoyé sur GitHub (il est dans .gitignore). Ce programme n'affiche JAMAIS la clé.
Chaque demande consomme du crédit de votre compte API : fixez d'abord une limite (chapitre 17 du livre).
Il n'utilise que ce qui est fourni avec Python : rien à installer.
"""
import getpass
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
# Limite de ce que chaque réponse peut écrire. Les modèles actuels « réfléchissent » avant de répondre
# et cette réflexion compte dans cette limite : avec moins, la réponse peut arriver coupée.
MAX_TOKENS = 4000

EMPRESAS = {
    "claude": {"clave": "ANTHROPIC_API_KEY", "modelo": "MODELO_CLAUDE", "por_defecto": "claude-haiku-5-5",
               "consola": "platform.claude.com (API keys, Billing et Spend limits)"},
    "openai": {"clave": "OPENAI_API_KEY", "modelo": "MODELO_OPENAI", "por_defecto": "gpt-6-luna",
               "consola": "platform.openai.com (API keys, Billing et Limits)"},
    "gemini": {"clave": "GEMINI_API_KEY", "modelo": "MODELO_GEMINI", "por_defecto": "gemini-4-hydrogen",
               "consola": "aistudio.google.com (API keys, Billing et Spend)"},
}


def leer_env():
    """Ne lit que le .env de ce dossier (pas les variables de l'ordinateur, exprès :
    ainsi, Claude Code continue d'utiliser votre abonnement et pas une clé d'API)."""
    valores = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                valores[k.strip()] = v.strip().strip('"').strip("'")
    return valores


def guardar_env(nuevos):
    """Écrit ou remplace ces lignes dans le .env, sans toucher aux autres."""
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
        return 0, {"error": {"message": f"Je n'ai pas pu me connecter ({e}). Vérifiez votre connexion internet."}}


def preguntar(empresa, clave, modelo, texto, espacio=""):
    """Renvoie (code, réponse en texte, jetons lus, jetons écrits, message d'erreur).
    espacio : l'identifiant de l'espace de travail Claude (wrkspc_...), seulement si votre clé n'en a pas."""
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
            # La réponse arrive avec des « steps » : le texte est dans les étapes de type « model_output ».
            pasos = [p for p in r.get("steps") or [] if isinstance(p, dict) and p.get("type") == "model_output"]
            salida = r.get("output_text") or texto_de(pasos) or texto_de(r.get("outputs") or [])
            u = r.get("usage", {}) or {}
            return cod, salida, u.get("total_input_tokens") or u.get("input_tokens"), \
                u.get("total_output_tokens") or u.get("output_tokens"), ""
    error = r.get("error")
    if isinstance(error, dict):
        # Le message et, s'il existe, le code de l'entreprise (par exemple, project_spend_limit_exceeded).
        codigos = [str(error.get("code") or ""), str((error.get("details") or {}).get("error_code") or "")
                   if isinstance(error.get("details"), dict) else ""]
        detalle = " ".join([str(error.get("message") or "")] + [c for c in codigos if c]).strip()
    else:
        detalle = str(error or "")
    return cod, "", None, None, detalle


def texto_de(partes):
    """Assemble le texte d'une réponse, quelle que soit sa forme (liste de parties avec 'text')."""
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
        return f"La clé n'est pas valide, elle a expiré ou vous l'avez supprimée ({cod}). Créez-en une autre dans {consola} et enregistrez-la avec --configurar."
    if "workspace" in bajo and "limit" not in bajo:
        return ("Votre clé Claude n'a pas d'espace de travail. Le plus simple : créez une autre clé et, au moment de la créer, "
                "choisissez l'espace de travail (Default ou celui de votre programme). Voir apis/LEEME.md.")
    if cod == 402 or "credit" in bajo or "billing" in bajo:
        return f"Il n'y a pas de crédit ou la facturation n'est pas configurée. Regardez Billing dans {consola}."
    if "spend" in bajo or "usage limit" in bajo:
        return f"Vous avez atteint une limite de dépense (la vôtre ou celle du compte). Regardez les limites de dépense dans {consola}."
    if cod == 404 or "model" in bajo:
        return ("Le modèle n'existe pas ou a été renommé. Consultez la liste des modèles de l'entreprise et changez "
                f"la ligne {EMPRESAS[empresa]['modelo']} dans votre .env.")
    if cod == 429:
        return "Trop de demandes ou quota atteint (429). Attendez une minute et réessayez."
    if cod == 0:
        return detalle
    return f"Erreur {cod} : {detalle[:300]}"


def main(args):
    if not args or args[0] in ("-h", "--ayuda", "--aide"):
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        empresa = (args[1] if len(args) > 1 else "").lower()
        if empresa not in EMPRESAS:
            print("Dites-moi laquelle : --configurar claude, --configurar openai ou --configurar gemini")
            return 1
        nombre = EMPRESAS[empresa]["clave"]
        clave = getpass.getpass(f"Collez votre clé {empresa} (elle reste cachée pendant que vous la collez) et appuyez sur Entrée : ").strip()
        if not clave:
            print("Vous n'avez rien collé. Relancez quand vous aurez la clé.")
            return 1
        guardar_env({nombre: clave})
        print(f"C'est fait : j'ai enregistré {nombre} dans votre .env (il n'est pas envoyé sur GitHub). Testez-la avec : python apis/probar_api.py {empresa} \"Bonjour\"")
        return 0
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
    empresa = (args[0] if args else "").lower()
    if empresa not in EMPRESAS:
        print("Choisissez l'entreprise : claude, openai ou gemini. Exemple : python apis/probar_api.py claude \"Bonjour\"")
        return 1
    env = leer_env()
    datos = EMPRESAS[empresa]
    clave = env.get(datos["clave"], "")
    modelo = env.get(datos["modelo"]) or datos["por_defecto"]
    if ver:
        print(f"Entreprise : {empresa} · Clé {datos['clave']} dans le .env : {'oui' if clave else 'non'} · Modèle : {modelo}")
        print("Je n'ai rien envoyé : avec --ver, rien n'est dépensé.")
        return 0 if clave else 1
    if not clave:
        print(f"Je n'ai pas trouvé {datos['clave']} dans votre .env. Lancez : python apis/probar_api.py --configurar {empresa}")
        return 1
    texto = " ".join(args[1:]).strip() or "Dis-moi en une phrase ce qu'est une API."
    cod, salida, entrada, salida_tok, detalle = preguntar(empresa, clave, modelo, texto,
                                                          env.get("ANTHROPIC_WORKSPACE_ID", ""))
    if cod != 200:
        print("Ça n'a pas marché :", explicar(cod, detalle, empresa))
        return 1
    print(salida.strip() or "(La réponse est arrivée vide ou coupée : essayez une demande plus courte.)")
    print(f"\n[{empresa} · {modelo} · {entrada if entrada is not None else '?'} jetons lus · {salida_tok if salida_tok is not None else '?'} jetons écrits]")
    print(f"Contrôlez la dépense dans {datos['consola']}.")
    return 0


if __name__ == "__main__":
    try:  # sous Windows, pour qu'un caractère accentué ou bizarre dans la réponse n'arrête pas le programme
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
