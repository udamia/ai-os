"""Testet Ihren API-Schlüssel von Claude, OpenAI oder Gemini mit einer winzigen Anfrage.

Aufruf (auf dem Mac python3 statt python tippen):
    python apis/api_testen.py --einrichten claude      speichert Ihren Schlüssel in der .env (er bleibt beim Einfügen verborgen)
    python apis/api_testen.py --zeigen claude             sagt, ob es den Schlüssel gefunden hat und welches Modell es nutzt, ohne etwas auszugeben
    python apis/api_testen.py claude "Erkläre mir in einem Satz, was eine API ist"
    (statt claude: openai oder gemini)

Liest den Schlüssel aus der Datei .env im Hauptordner (ANTHROPIC_API_KEY, OPENAI_API_KEY oder
GEMINI_API_KEY) und das Modell aus MODELL_CLAUDE, MODELL_OPENAI oder MODELL_GEMINI (siehe .env.beispiel).
Claude: Erstellen Sie den Schlüssel in einem Workspace. Wenn es ein Schlüssel ohne Workspace ist, füllen Sie
ANTHROPIC_WORKSPACE_ID aus (die ID wrkspc_... von der Seite Workspaces der Console).
Die .env wird nicht zu GitHub hochgeladen (sie steht in .gitignore). Dieses Programm zeigt den Schlüssel NIE an.
Jede Anfrage verbraucht Guthaben Ihres API-Kontos: Setzen Sie zuerst ein Limit (Kapitel 17 des Buches).
Es nutzt nur, was bei Python dabei ist: Sie müssen nichts installieren.
"""
import getpass
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
# Grenze dafür, wie viel jede Antwort schreiben darf. Heutige Modelle «denken» vor dem Antworten,
# und dieses Denken zählt in diese Grenze: Mit weniger kann die Antwort abgeschnitten ankommen.
MAX_TOKENS = 4000

EMPRESAS = {
    "claude": {"clave": "ANTHROPIC_API_KEY", "modelo": "MODELL_CLAUDE", "por_defecto": "claude-haiku-5-5",
               "consola": "platform.claude.com (API keys, Billing und Spend limits)"},
    "openai": {"clave": "OPENAI_API_KEY", "modelo": "MODELL_OPENAI", "por_defecto": "gpt-6-luna",
               "consola": "platform.openai.com (API keys, Billing und Limits)"},
    "gemini": {"clave": "GEMINI_API_KEY", "modelo": "MODELL_GEMINI", "por_defecto": "gemini-4-hydrogen",
               "consola": "aistudio.google.com (API keys, Billing und Spend)"},
}


def leer_env():
    """Liest nur die .env in diesem Ordner (absichtlich nicht die Variablen des Computers:
    so nutzt Claude Code weiter Ihr Abo und keinen API-Schlüssel)."""
    valores = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                valores[k.strip()] = v.strip().strip('"').strip("'")
    return valores


def guardar_env(nuevos):
    """Schreibt oder ersetzt diese Zeilen in der .env, ohne die anderen anzufassen."""
    lineas = ENV.read_text(encoding="utf-8-sig").splitlines() if ENV.exists() else []
    offenes = dict(nuevos)
    ausgabedatei = []
    for linea in lineas:
        sin_numeral = linea.strip().lstrip("#").strip()
        clave = sin_numeral.split("=", 1)[0].strip() if "=" in sin_numeral else None
        if clave in offenes:
            ausgabedatei.append(f"{clave}={offenes.pop(clave)}")
        else:
            ausgabedatei.append(linea)
    ausgabedatei += [f"{k}={v}" for k, v in offenes.items()]
    ENV.write_text("\n".join(ausgabedatei) + "\n", encoding="utf-8")


def pedido_http(url, cabeceras, cuerpo):
    daten = json.dumps(cuerpo).encode("utf-8")
    req = urllib.request.Request(url, data=daten, headers={"content-type": "application/json", **cabeceras})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return 200, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode("utf-8"))
        except ValueError:
            return e.code, {}
    except (urllib.error.URLError, TimeoutError) as e:
        return 0, {"error": {"message": f"Ich konnte keine Verbindung herstellen ({e}). Prüfen Sie Ihr Internet."}}


def preguntar(empresa, clave, modelo, text, espacio=""):
    """Gibt zurück (Code, Antwort als Text, gelesene Tokens, geschriebene Tokens, Fehlermeldung).
    espacio: die ID des Claude-Workspace (wrkspc_...), nur wenn Ihr Schlüssel keinen hat."""
    if empresa == "claude":
        cabeceras = {"x-api-key": clave, "anthropic-version": "2026-10-21"}
        if espacio:
            cabeceras["anthropic-workspace-id"] = espacio
        cod, r = pedido_http("https://api.anthropic.com/v1/messages", cabeceras,
                             {"model": modelo, "max_tokens": MAX_TOKENS,
                              "messages": [{"role": "user", "content": text}]})
        if cod == 200:
            ausgabedatei = "".join(b.get("text", "") for b in r.get("content", []) if b.get("type") == "text")
            u = r.get("usage", {})
            return cod, ausgabedatei, u.get("input_tokens"), u.get("output_tokens"), ""
    elif empresa == "openai":
        cod, r = pedido_http("https://api.openai.com/v1/responses",
                             {"Authorization": f"Bearer {clave}"},
                             {"model": modelo, "input": text, "max_output_tokens": MAX_TOKENS})
        if cod == 200:
            ausgabedatei = r.get("output_text") or "".join(
                c.get("text", "") for o in r.get("output", []) for c in o.get("content", []) or []
                if c.get("type") == "output_text")
            u = r.get("usage", {})
            return cod, ausgabedatei, u.get("input_tokens"), u.get("output_tokens"), ""
    else:
        cod, r = pedido_http("https://generativelanguage.googleapis.com/v1beta/interactions",
                             {"x-goog-api-key": clave, "Api-Revision": "2026-05-20"},
                             {"model": modelo, "input": text})
        if cod == 200:
            # Die Antwort kommt mit «steps»: Der Text steht in den Schritten vom Typ «model_output».
            schritte = [p for p in r.get("steps") or [] if isinstance(p, dict) and p.get("type") == "model_output"]
            ausgabedatei = r.get("output_text") or texto_de(schritte) or texto_de(r.get("outputs") or [])
            u = r.get("usage", {}) or {}
            return cod, ausgabedatei, u.get("total_input_tokens") or u.get("input_tokens"), \
                u.get("total_output_tokens") or u.get("output_tokens"), ""
    error = r.get("error")
    if isinstance(error, dict):
        # Die Meldung und, falls vorhanden, der Code der Firma (zum Beispiel project_spend_limit_exceeded).
        codigos = [str(error.get("code") or ""), str((error.get("details") or {}).get("error_code") or "")
                   if isinstance(error.get("details"), dict) else ""]
        detalle = " ".join([str(error.get("message") or "")] + [c for c in codigos if c]).strip()
    else:
        detalle = str(error or "")
    return cod, "", None, None, detalle


def texto_de(partes):
    """Fügt den Text einer Antwort zusammen, egal in welcher Form sie kommt (Liste von Teilen mit 'text')."""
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
        return f"Der Schlüssel ist ungültig, abgelaufen oder gelöscht ({cod}). Erstellen Sie einen neuen in {consola} und speichern Sie ihn mit --einrichten."
    if "workspace" in bajo and "limit" not in bajo:
        return ("Ihr Claude-Schlüssel hat keinen Workspace. Am einfachsten: einen neuen Schlüssel erstellen und dabei "
                "den Workspace wählen (Default oder den Ihres Programms). Siehe apis/LIESMICH.md.")
    if cod == 402 or "credit" in bajo or "billing" in bajo:
        return f"Es gibt kein Guthaben oder die Abrechnung fehlt. Prüfen Sie Billing in {consola}."
    if "spend" in bajo or "usage limit" in bajo:
        return f"Sie haben ein Ausgabenlimit erreicht (Ihres oder das Ihres Kontos). Prüfen Sie die Ausgabenlimits in {consola}."
    if cod == 404 or "model" in bajo:
        return ("Das Modell gibt es nicht oder es wurde umbenannt. Prüfen Sie die Modellliste der Firma und ändern Sie "
                f"die Zeile {EMPRESAS[empresa]['modelo']} in Ihrer .env.")
    if cod == 429:
        return "Zu viele Anfragen oder Kontingent erreicht (429). Warten Sie eine Minute und versuchen Sie es noch einmal."
    if cod == 0:
        return detalle
    return f"Fehler {cod}: {detalle[:300]}"


def main(args):
    if not args or args[0] in ("-h", "--ayuda"):
        print(__doc__)
        return 1
    if args[0] == "--einrichten":
        empresa = (args[1] if len(args) > 1 else "").lower()
        if empresa not in EMPRESAS:
            print("Sagen Sie mir, welche: --einrichten claude, --einrichten openai oder --einrichten gemini")
            return 1
        name = EMPRESAS[empresa]["clave"]
        clave = getpass.getpass(f"Fügen Sie Ihren {empresa}-Schlüssel ein (er bleibt beim Einfügen verborgen) und drücken Sie Enter: ").strip()
        if not clave:
            print("Sie haben nichts eingefügt. Starten Sie es noch einmal, wenn Sie den Schlüssel haben.")
            return 1
        guardar_env({name: clave})
        print(f"Fertig: {name} ist in Ihrer .env gespeichert (sie wird nicht zu GitHub hochgeladen). Testen Sie mit: python apis/api_testen.py {empresa} \"Hallo\"")
        return 0
    zeigen = args[0] == "--zeigen"
    if zeigen:
        args = args[1:]
    empresa = (args[0] if args else "").lower()
    if empresa not in EMPRESAS:
        print("Wählen Sie die Firma: claude, openai oder gemini. Beispiel: python apis/api_testen.py claude \"Hallo\"")
        return 1
    env = leer_env()
    daten = EMPRESAS[empresa]
    clave = env.get(daten["clave"], "")
    modelo = env.get(daten["modelo"]) or daten["por_defecto"]
    if zeigen:
        print(f"Firma: {empresa} · Schlüssel {daten['clave']} in der .env: {'ja' if clave else 'nein'} · Modell: {modelo}")
        print("Ich habe nichts gesendet: Mit --zeigen wird nichts ausgegeben.")
        return 0 if clave else 1
    if not clave:
        print(f"Ich habe {daten['clave']} nicht in Ihrer .env gefunden. Führen Sie aus: python apis/api_testen.py --einrichten {empresa}")
        return 1
    text = " ".join(args[1:]).strip() or "Erkläre mir in einem Satz, was eine API ist."
    cod, ausgabedatei, entrada, salida_tok, detalle = preguntar(empresa, clave, modelo, text,
                                                          env.get("ANTHROPIC_WORKSPACE_ID", ""))
    if cod != 200:
        print("Hat nicht geklappt:", explicar(cod, detalle, empresa))
        return 1
    print(ausgabedatei.strip() or "(Die Antwort kam leer oder abgeschnitten an: Versuchen Sie eine kürzere Anfrage.)")
    print(f"\n[{empresa} · {modelo} · {entrada if entrada is not None else '?'} Tokens gelesen · {salida_tok if salida_tok is not None else '?'} Tokens geschrieben]")
    print(f"Prüfen Sie die Ausgaben in {daten['consola']}.")
    return 0


if __name__ == "__main__":
    try:  # unter Windows, damit ein seltenes Zeichen in der Antwort das Programm nicht stoppt
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
