"""Пробва API ключа ви за Claude, OpenAI или Gemini с много малка заявка.

Употреба (на Mac пишете python3 вместо python):
    python apis/probar_api.py --configurar claude      записва ключа ви в .env (не се вижда, докато го поставяте)
    python apis/probar_api.py --ver claude             казва дали е намерил ключа и какъв модел ползва, без разход
    python apis/probar_api.py claude "Кажи ми с едно изречение какво е API"
    (вместо claude: openai или gemini)

Чете ключа от файла .env в главната папка (ANTHROPIC_API_KEY, OPENAI_API_KEY или
GEMINI_API_KEY) и модела от MODELO_CLAUDE, MODELO_OPENAI или MODELO_GEMINI (вижте .env.ejemplo).
Claude: създайте ключа в работно пространство. Ако ключът е без пространство, попълнете
ANTHROPIC_WORKSPACE_ID (ID-то wrkspc_... от страницата Workspaces в конзолата).
.env не се качва в GitHub (в .gitignore е). Тази програма НИКОГА не показва ключа.
Всяка заявка харчи кредит от API акаунта ви: сложете таван предварително (глава 17 от книгата).
Ползва само това, което идва с Python: не е нужно да инсталирате нищо.
"""
import getpass
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
# Таван за това, което може да напише всеки отговор. Днешните модели „мислят“, преди да отговорят,
# и това мислене се брои в тавана: с по-малко отговорът може да дойде отрязан.
MAX_TOKENS = 4000

EMPRESAS = {
    "claude": {"clave": "ANTHROPIC_API_KEY", "modelo": "MODELO_CLAUDE", "por_defecto": "claude-haiku-5-5",
               "consola": "platform.claude.com (API keys, Billing и Spend limits)"},
    "openai": {"clave": "OPENAI_API_KEY", "modelo": "MODELO_OPENAI", "por_defecto": "gpt-6-luna",
               "consola": "platform.openai.com (API keys, Billing и Limits)"},
    "gemini": {"clave": "GEMINI_API_KEY", "modelo": "MODELO_GEMINI", "por_defecto": "gemini-4-hydrogen",
               "consola": "aistudio.google.com (API keys, Billing и Spend)"},
}


def leer_env():
    """Чете само .env от тази папка (не променливите на компютъра, нарочно:
    така Claude Code продължава да ползва абонамента ви, а не API ключ)."""
    valores = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                valores[k.strip()] = v.strip().strip('"').strip("'")
    return valores


def guardar_env(nuevos):
    """Записва или заменя тези редове от .env, без да пипа останалите."""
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
        return 0, {"error": {"message": f"не успях да се свържа ({e}). Проверете интернета."}}


def preguntar(empresa, clave, modelo, texto, espacio=""):
    """Връща (код, отговор като текст, прочетени токени, написани токени, съобщение за грешка).
    espacio: ID-то на работното пространство в Claude (wrkspc_...), само ако ключът ви няма такова."""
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
            # Отговорът идва със „steps“: текстът е в стъпките от вида „model_output“.
            pasos = [p for p in r.get("steps") or [] if isinstance(p, dict) and p.get("type") == "model_output"]
            salida = r.get("output_text") or texto_de(pasos) or texto_de(r.get("outputs") or [])
            u = r.get("usage", {}) or {}
            return cod, salida, u.get("total_input_tokens") or u.get("input_tokens"), \
                u.get("total_output_tokens") or u.get("output_tokens"), ""
    error = r.get("error")
    if isinstance(error, dict):
        # Съобщението и, ако го има, кодът на фирмата (например project_spend_limit_exceeded).
        codigos = [str(error.get("code") or ""), str((error.get("details") or {}).get("error_code") or "")
                   if isinstance(error.get("details"), dict) else ""]
        detalle = " ".join([str(error.get("message") or "")] + [c for c in codigos if c]).strip()
    else:
        detalle = str(error or "")
    return cod, "", None, None, detalle


def texto_de(partes):
    """Събира текста от отговора, както и да дойде (списък от части с 'text')."""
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
        return f"Ключът не е валиден, изтекъл е или сте го изтрили ({cod}). Създайте друг в {consola} и го запазете с --configurar."
    if "workspace" in bajo and "limit" not in bajo:
        return ("Ключът ви за Claude няма работно пространство. Най-лесно: създайте друг ключ и при създаването "
                "изберете пространството (Default или това на програмата ви). Вижте apis/LEEME.md.")
    if cod == 402 or "credit" in bajo or "billing" in bajo:
        return f"Няма кредит или липсва настройка за плащане. Вижте Billing в {consola}."
    if "spend" in bajo or "usage limit" in bajo:
        return f"Стигнахте таван на разходите (вашия или на акаунта ви). Вижте лимитите на разходите в {consola}."
    if cod == 404 or "model" in bajo:
        return ("Моделът не съществува или си е сменил името. Вижте списъка с модели на фирмата и сменете "
                f"реда {EMPRESAS[empresa]['modelo']} във вашия .env.")
    if cod == 429:
        return "Твърде много заявки или достигнат лимит (429). Изчакайте минута и пробвайте пак."
    if cod == 0:
        return detalle
    return f"Грешка {cod}: {detalle[:300]}"


def main(args):
    if not args or args[0] in ("-h", "--ayuda"):
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        empresa = (args[1] if len(args) > 1 else "").lower()
        if empresa not in EMPRESAS:
            print("Кажете коя: --configurar claude, --configurar openai или --configurar gemini")
            return 1
        nombre = EMPRESAS[empresa]["clave"]
        clave = getpass.getpass(f"Поставете ключа си за {empresa} (не се вижда, докато го поставяте) и натиснете Enter: ").strip()
        if not clave:
            print("Не поставихте нищо. Изпълнете го пак, когато имате ключа.")
            return 1
        guardar_env({nombre: clave})
        print(f"Готово: записах {nombre} във вашия .env (не се качва в GitHub). Пробвайте го с: python apis/probar_api.py {empresa} \"Здравей\"")
        return 0
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
    empresa = (args[0] if args else "").lower()
    if empresa not in EMPRESAS:
        print("Изберете фирмата: claude, openai или gemini. Пример: python apis/probar_api.py claude \"Здравей\"")
        return 1
    env = leer_env()
    datos = EMPRESAS[empresa]
    clave = env.get(datos["clave"], "")
    modelo = env.get(datos["modelo"]) or datos["por_defecto"]
    if ver:
        print(f"Фирма: {empresa} · Ключ {datos['clave']} в .env: {'да' if clave else 'не'} · Модел: {modelo}")
        print("Не пратих нищо: с --ver нищо не се харчи.")
        return 0 if clave else 1
    if not clave:
        print(f"Не намерих {datos['clave']} във вашия .env. Изпълнете: python apis/probar_api.py --configurar {empresa}")
        return 1
    texto = " ".join(args[1:]).strip() or "Кажи ми с едно изречение какво е API."
    cod, salida, entrada, salida_tok, detalle = preguntar(empresa, clave, modelo, texto,
                                                          env.get("ANTHROPIC_WORKSPACE_ID", ""))
    if cod != 200:
        print("Не проработи:", explicar(cod, detalle, empresa))
        return 1
    print(salida.strip() or "(Отговорът дойде празен или отрязан: пробвайте с по-кратка заявка.)")
    print(f"\n[{empresa} · {modelo} · прочете {entrada if entrada is not None else '?'} токена · написа {salida_tok if salida_tok is not None else '?'} токена]")
    print(f"Вижте разхода в {datos['consola']}.")
    return 0


if __name__ == "__main__":
    try:  # в Windows: някоя странна буква в отговора да не спре програмата
        sys.stdout.reconfigure(errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
