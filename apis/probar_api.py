"""Claude、OpenAI、GeminiのAPIキーを、ごく小さな依頼でテストします。

使い方（Macではpythonの代わりにpython3と入力します）:
    python apis/probar_api.py --configurar claude      キーを.envに保存します（貼り付けている間は表示されません）
    python apis/probar_api.py --ver claude             キーが見つかったか、どのモデルを使うかを、お金を使わずに表示します
    python apis/probar_api.py claude "APIとは何か、ひとことで教えてください"
    （claudeの代わりに: openaiかgemini）

キーはメインのフォルダの.envから読みます（ANTHROPIC_API_KEY、OPENAI_API_KEY、
GEMINI_API_KEY）。モデルはMODELO_CLAUDE、MODELO_OPENAI、MODELO_GEMINIから読みます（.env.ejemplo参照）。
Claude: キーはワークスペースの中で作ってください。ワークスペースなしのキーなら、
ANTHROPIC_WORKSPACE_ID（ConsoleのWorkspacesのページにあるwrkspc_...のID）を記入します。
.envはGitHubにアップロードされません（.gitignoreに入っています）。このプログラムがキーを表示することは絶対にありません。
依頼のたびにAPIアカウントのクレジットを使います。先に上限を設定してください（本の第17章）。
Pythonに最初から入っているものだけを使うので、何もインストールする必要はありません。
"""
import getpass
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
# 1回の答えで書ける量の上限。今のモデルは答える前に「考え」、
# その考えもこの上限に含まれます。少なすぎると、答えが途中で切れることがあります。
MAX_TOKENS = 4000

EMPRESAS = {
    "claude": {"clave": "ANTHROPIC_API_KEY", "modelo": "MODELO_CLAUDE", "por_defecto": "claude-haiku-5-5",
               "consola": "platform.claude.com（API keys、Billing、Spend limits）"},
    "openai": {"clave": "OPENAI_API_KEY", "modelo": "MODELO_OPENAI", "por_defecto": "gpt-6-luna",
               "consola": "platform.openai.com（API keys、Billing、Limits）"},
    "gemini": {"clave": "GEMINI_API_KEY", "modelo": "MODELO_GEMINI", "por_defecto": "gemini-4-hydrogen",
               "consola": "aistudio.google.com（API keys、Billing、Spend）"},
}


def leer_env():
    """このフォルダの.envだけを読みます（パソコンの環境変数はわざと読みません。
    そうすればClaude CodeはAPIキーではなく、今のプランを使い続けます）。"""
    valores = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                valores[k.strip()] = v.strip().strip('"').strip("'")
    return valores


def guardar_env(nuevos):
    """.envのその行を書くか置き換えます。ほかの行にはさわりません。"""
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
        return 0, {"error": {"message": f"接続できませんでした（{e}）。インターネットを確認してください。"}}


def preguntar(empresa, clave, modelo, texto, espacio=""):
    """（コード、答えの文章、読んだトークン数、書いたトークン数、エラーメッセージ）を返します。
    espacio: Claudeのワークスペースのid（wrkspc_...）。キーにワークスペースがないときだけ。"""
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
            # 答えは「steps」に分かれて届きます。文章は「model_output」という種類のstepにあります。
            pasos = [p for p in r.get("steps") or [] if isinstance(p, dict) and p.get("type") == "model_output"]
            salida = r.get("output_text") or texto_de(pasos) or texto_de(r.get("outputs") or [])
            u = r.get("usage", {}) or {}
            return cod, salida, u.get("total_input_tokens") or u.get("input_tokens"), \
                u.get("total_output_tokens") or u.get("output_tokens"), ""
    error = r.get("error")
    if isinstance(error, dict):
        # メッセージと、あれば会社のエラーコード（たとえばproject_spend_limit_exceeded）。
        codigos = [str(error.get("code") or ""), str((error.get("details") or {}).get("error_code") or "")
                   if isinstance(error.get("details"), dict) else ""]
        detalle = " ".join([str(error.get("message") or "")] + [c for c in codigos if c]).strip()
    else:
        detalle = str(error or "")
    return cod, "", None, None, detalle


def texto_de(partes):
    """答えがどんな形で届いても、文章をつなげます（'text'を持つ部分のリスト）。"""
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
        return f"キーが無効か、期限切れか、削除されています（{cod}）。{consola}で新しいキーを作り、--configurarで保存してください。"
    if "workspace" in bajo and "limit" not in bajo:
        return ("Claudeのキーにワークスペースがありません。いちばん簡単な直し方: 新しいキーを作り、作るときに"
                "ワークスペース（Defaultかプログラム用のもの）を選びます。apis/LEEME.mdを見てください。")
    if cod == 402 or "credit" in bajo or "billing" in bajo:
        return f"クレジットがないか、支払いの設定がありません。{consola}のBillingを確認してください。"
    if "spend" in bajo or "usage limit" in bajo:
        return f"利用上限（あなたの設定か、アカウントの上限）に達しました。{consola}で利用上限を確認してください。"
    if cod == 404 or "model" in bajo:
        return ("モデルが存在しないか、名前が変わりました。その会社のモデル一覧を確認し、"
                f".envの{EMPRESAS[empresa]['modelo']}の行を書き換えてください。")
    if cod == 429:
        return "依頼が多すぎるか、上限に達しました（429）。1分待ってから、もう一度試してください。"
    if cod == 0:
        return detalle
    return f"エラー{cod}: {detalle[:300]}"


def main(args):
    if not args or args[0] in ("-h", "--ayuda"):
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        empresa = (args[1] if len(args) > 1 else "").lower()
        if empresa not in EMPRESAS:
            print("どれかを指定してください: --configurar claude、--configurar openai、--configurar gemini")
            return 1
        nombre = EMPRESAS[empresa]["clave"]
        clave = getpass.getpass(f"{empresa}のキーを貼り付けて（貼り付けている間は表示されません）、Enterを押してください: ").strip()
        if not clave:
            print("何も貼り付けられていません。キーが手元にあるときに、もう一度実行してください。")
            return 1
        guardar_env({nombre: clave})
        print(f"完了: {nombre}を.envに保存しました（GitHubにはアップロードされません）。テスト: python apis/probar_api.py {empresa} \"こんにちは\"")
        return 0
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
    empresa = (args[0] if args else "").lower()
    if empresa not in EMPRESAS:
        print("会社を選んでください: claude、openai、gemini。例: python apis/probar_api.py claude \"こんにちは\"")
        return 1
    env = leer_env()
    datos = EMPRESAS[empresa]
    clave = env.get(datos["clave"], "")
    modelo = env.get(datos["modelo"]) or datos["por_defecto"]
    if ver:
        print(f"会社: {empresa} · .envのキー{datos['clave']}: {'あり' if clave else 'なし'} · モデル: {modelo}")
        print("何も送っていません。--verではお金はかかりません。")
        return 0 if clave else 1
    if not clave:
        print(f".envに{datos['clave']}が見つかりません。実行してください: python apis/probar_api.py --configurar {empresa}")
        return 1
    texto = " ".join(args[1:]).strip() or "APIとは何か、ひとことで教えてください。"
    cod, salida, entrada, salida_tok, detalle = preguntar(empresa, clave, modelo, texto,
                                                          env.get("ANTHROPIC_WORKSPACE_ID", ""))
    if cod != 200:
        print("うまくいきませんでした:", explicar(cod, detalle, empresa))
        return 1
    print(salida.strip() or "（答えが空か、途中で切れて届きました。もっと短い依頼で試してください。）")
    print(f"\n[{empresa} · {modelo} · 読んだトークン {entrada if entrada is not None else '?'} · 書いたトークン {salida_tok if salida_tok is not None else '?'}]")
    print(f"利用額は{datos['consola']}で確認してください。")
    return 0


if __name__ == "__main__":
    try:  # Windowsで、答えの中の見慣れない文字でプログラムが止まらないように
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
