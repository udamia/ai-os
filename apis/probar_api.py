"""Δοκιμάζει το κλειδί API σας για Claude, OpenAI ή Gemini με ένα μικροσκοπικό αίτημα.

Χρήση (σε Mac, γράψτε python3 αντί για python):
    python apis/probar_api.py --configurar claude      αποθηκεύει το κλειδί σας στο .env (κρύβεται όσο το επικολλάτε)
    python apis/probar_api.py --ver claude             λέει αν βρήκε το κλειδί και ποιο μοντέλο χρησιμοποιεί, χωρίς χρέωση
    python apis/probar_api.py claude "Πες μου σε μία πρόταση τι είναι ένα API"
    (αντί για claude: openai ή gemini)

Διαβάζει το κλειδί από το αρχείο .env του κεντρικού φακέλου (ANTHROPIC_API_KEY, OPENAI_API_KEY ή
GEMINI_API_KEY) και το μοντέλο από το MODELO_CLAUDE, MODELO_OPENAI ή MODELO_GEMINI (δείτε .env.ejemplo).
Claude: δημιουργήστε το κλειδί μέσα σε ένα workspace. Αν είναι κλειδί χωρίς workspace, συμπληρώστε το
ANTHROPIC_WORKSPACE_ID (το αναγνωριστικό wrkspc_... από τη σελίδα Workspaces της Console).
Το .env δεν ανεβαίνει στο GitHub (είναι στο .gitignore). Αυτό το πρόγραμμα δεν δείχνει ΠΟΤΕ το κλειδί.
Κάθε αίτημα χρησιμοποιεί πίστωση από τον λογαριασμό API σας: βάλτε πρώτα ένα όριο (κεφάλαιο 17 του βιβλίου).
Χρησιμοποιεί μόνο ό,τι έρχεται με την Python: δεν χρειάζεται να εγκαταστήσετε τίποτα.
"""
import getpass
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
# Όριο για όσα μπορεί να γράψει κάθε απάντηση. Τα σημερινά μοντέλα «σκέφτονται» πριν απαντήσουν
# και αυτή η σκέψη μετράει μέσα σε αυτό το όριο: με λιγότερο, η απάντηση μπορεί να φτάσει κομμένη.
MAX_TOKENS = 4000

EMPRESAS = {
    "claude": {"clave": "ANTHROPIC_API_KEY", "modelo": "MODELO_CLAUDE", "por_defecto": "claude-haiku-5-5",
               "consola": "platform.claude.com (API keys, Billing και Spend limits)"},
    "openai": {"clave": "OPENAI_API_KEY", "modelo": "MODELO_OPENAI", "por_defecto": "gpt-6-luna",
               "consola": "platform.openai.com (API keys, Billing και Limits)"},
    "gemini": {"clave": "GEMINI_API_KEY", "modelo": "MODELO_GEMINI", "por_defecto": "gemini-4-hydrogen",
               "consola": "aistudio.google.com (API keys, Billing και Spend)"},
}


def leer_env():
    """Διαβάζει μόνο το .env αυτού του φακέλου (όχι τις μεταβλητές του υπολογιστή, επίτηδες:
    έτσι το Claude Code συνεχίζει να χρησιμοποιεί τη συνδρομή σας και όχι ένα κλειδί API)."""
    valores = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                valores[k.strip()] = v.strip().strip('"').strip("'")
    return valores


def guardar_env(nuevos):
    """Γράφει ή αντικαθιστά αυτές τις γραμμές στο .env, χωρίς να αγγίζει τις υπόλοιπες."""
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
        return 0, {"error": {"message": f"Δεν μπόρεσα να συνδεθώ ({e}). Ελέγξτε το ίντερνετ."}}


def preguntar(empresa, clave, modelo, texto, espacio=""):
    """Επιστρέφει (κωδικό, απάντηση ως κείμενο, tokens που διάβασε, tokens που έγραψε, μήνυμα σφάλματος).
    espacio: το αναγνωριστικό του workspace του Claude (wrkspc_...), μόνο αν το κλειδί σας δεν έχει."""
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
            # Η απάντηση έρχεται με «steps»: το κείμενο είναι στα steps τύπου «model_output».
            pasos = [p for p in r.get("steps") or [] if isinstance(p, dict) and p.get("type") == "model_output"]
            salida = r.get("output_text") or texto_de(pasos) or texto_de(r.get("outputs") or [])
            u = r.get("usage", {}) or {}
            return cod, salida, u.get("total_input_tokens") or u.get("input_tokens"), \
                u.get("total_output_tokens") or u.get("output_tokens"), ""
    error = r.get("error")
    if isinstance(error, dict):
        # Το μήνυμα και, αν υπάρχει, ο κωδικός της εταιρείας (για παράδειγμα, project_spend_limit_exceeded).
        codigos = [str(error.get("code") or ""), str((error.get("details") or {}).get("error_code") or "")
                   if isinstance(error.get("details"), dict) else ""]
        detalle = " ".join([str(error.get("message") or "")] + [c for c in codigos if c]).strip()
    else:
        detalle = str(error or "")
    return cod, "", None, None, detalle


def texto_de(partes):
    """Ενώνει το κείμενο μιας απάντησης, όποια μορφή κι αν έχει (λίστα από κομμάτια με 'text')."""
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
        return f"Το κλειδί δεν είναι έγκυρο, έληξε ή το διαγράψατε ({cod}). Δημιουργήστε άλλο στο {consola} και αποθηκεύστε το με --configurar."
    if "workspace" in bajo and "limit" not in bajo:
        return ("Το κλειδί σας του Claude δεν έχει workspace. Η πιο εύκολη λύση: δημιουργήστε άλλο κλειδί και, όταν το δημιουργείτε, "
                "διαλέξτε το workspace (Default ή αυτό του προγράμματός σας). Δείτε apis/LEEME.md.")
    if cod == 402 or "credit" in bajo or "billing" in bajo:
        return f"Δεν υπάρχει πίστωση ή λείπουν τα στοιχεία χρέωσης. Ελέγξτε το Billing στο {consola}."
    if "spend" in bajo or "usage limit" in bajo:
        return f"Φτάσατε ένα όριο δαπάνης (δικό σας ή του λογαριασμού σας). Ελέγξτε τα όρια δαπάνης στο {consola}."
    if cod == 404 or "model" in bajo:
        return ("Το μοντέλο δεν υπάρχει ή άλλαξε όνομα. Δείτε τη λίστα μοντέλων της εταιρείας και αλλάξτε "
                f"τη γραμμή {EMPRESAS[empresa]['modelo']} στο .env σας.")
    if cod == 429:
        return "Πάρα πολλά αιτήματα ή εξαντλήθηκε το όριο (429). Περιμένετε ένα λεπτό και δοκιμάστε ξανά."
    if cod == 0:
        return detalle
    return f"Σφάλμα {cod}: {detalle[:300]}"


def main(args):
    if not args or args[0] in ("-h", "--ayuda"):
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        empresa = (args[1] if len(args) > 1 else "").lower()
        if empresa not in EMPRESAS:
            print("Πείτε μου ποια: --configurar claude, --configurar openai ή --configurar gemini")
            return 1
        nombre = EMPRESAS[empresa]["clave"]
        clave = getpass.getpass(f"Επικολλήστε το κλειδί σας για {empresa} (κρύβεται όσο το επικολλάτε) και πατήστε Enter: ").strip()
        if not clave:
            print("Δεν επικολλήσατε τίποτα. Τρέξτε το ξανά όταν έχετε το κλειδί.")
            return 1
        guardar_env({nombre: clave})
        print(f"Έτοιμο: αποθήκευσα το {nombre} στο .env σας (δεν ανεβαίνει στο GitHub). Δοκιμάστε το με: python apis/probar_api.py {empresa} \"Γεια\"")
        return 0
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
    empresa = (args[0] if args else "").lower()
    if empresa not in EMPRESAS:
        print("Διαλέξτε την εταιρεία: claude, openai ή gemini. Παράδειγμα: python apis/probar_api.py claude \"Γεια\"")
        return 1
    env = leer_env()
    datos = EMPRESAS[empresa]
    clave = env.get(datos["clave"], "")
    modelo = env.get(datos["modelo"]) or datos["por_defecto"]
    if ver:
        print(f"Εταιρεία: {empresa} · Κλειδί {datos['clave']} στο .env: {'ναι' if clave else 'όχι'} · Μοντέλο: {modelo}")
        print("Δεν έστειλα τίποτα: με το --ver δεν χρεώνεται τίποτα.")
        return 0 if clave else 1
    if not clave:
        print(f"Δεν βρήκα το {datos['clave']} στο .env σας. Τρέξτε: python apis/probar_api.py --configurar {empresa}")
        return 1
    texto = " ".join(args[1:]).strip() or "Πες μου σε μία πρόταση τι είναι ένα API."
    cod, salida, entrada, salida_tok, detalle = preguntar(empresa, clave, modelo, texto,
                                                          env.get("ANTHROPIC_WORKSPACE_ID", ""))
    if cod != 200:
        print("Δεν λειτούργησε:", explicar(cod, detalle, empresa))
        return 1
    print(salida.strip() or "(Η απάντηση ήρθε άδεια ή κομμένη: δοκιμάστε ένα πιο σύντομο αίτημα.)")
    print(f"\n[{empresa} · {modelo} · διάβασε {entrada if entrada is not None else '?'} tokens · έγραψε {salida_tok if salida_tok is not None else '?'} tokens]")
    print(f"Ελέγξτε τη δαπάνη στο {datos['consola']}.")
    return 0


if __name__ == "__main__":
    try:  # στα Windows: UTF-8 για να μη σταματήσει το πρόγραμμα στα ελληνικά γράμματα της απάντησης
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
