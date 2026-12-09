"""Claude, OpenAI ya da Gemini API anahtarınızı çok küçük bir istekle dener.

Kullanım (Mac'te python yerine python3 yazın):
    python apis/probar_api.py --configurar claude      anahtarınızı .env içine kaydeder (yapıştırırken gizlenir)
    python apis/probar_api.py --ver claude             harcamadan, anahtarı bulup bulmadığını ve hangi modeli kullandığını söyler
    python apis/probar_api.py claude "API'nin ne olduğunu bana tek cümleyle anlat"
    (claude yerine: openai ya da gemini)

Anahtarı ana klasördeki .env dosyasından (ANTHROPIC_API_KEY, OPENAI_API_KEY ya da
GEMINI_API_KEY), modeli de MODELO_CLAUDE, MODELO_OPENAI ya da MODELO_GEMINI satırından okur (.env.ejemplo dosyasına bakın).
Claude: anahtarı bir workspace içinde oluşturun. Workspace'i olmayan bir anahtarsa
ANTHROPIC_WORKSPACE_ID alanını doldurun (Console'daki Workspaces sayfasından wrkspc_... kimliği).
.env GitHub'a yüklenmez (.gitignore içindedir). Bu program anahtarı ASLA göstermez.
Her istek API hesabınızdaki krediden harcar: önce bir limit koyun (kitabın 17. bölümü).
Yalnızca Python ile gelenleri kullanır: hiçbir şey kurmanız gerekmez.
"""
import getpass
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENV = RAIZ / ".env"
# Her cevabın yazabileceği sınır. Bugünün modelleri cevap vermeden önce «düşünür»
# ve bu düşünme bu sınırın içinde sayılır: daha azıyla cevap yarım gelebilir.
MAX_TOKENS = 4000

EMPRESAS = {
    "claude": {"clave": "ANTHROPIC_API_KEY", "modelo": "MODELO_CLAUDE", "por_defecto": "claude-haiku-5-5",
               "consola": "platform.claude.com (API keys, Billing ve Spend limits)"},
    "openai": {"clave": "OPENAI_API_KEY", "modelo": "MODELO_OPENAI", "por_defecto": "gpt-6-luna",
               "consola": "platform.openai.com (API keys, Billing ve Limits)"},
    "gemini": {"clave": "GEMINI_API_KEY", "modelo": "MODELO_GEMINI", "por_defecto": "gemini-4-hydrogen",
               "consola": "aistudio.google.com (API keys, Billing ve Spend)"},
}


def leer_env():
    """Yalnızca bu klasördeki .env dosyasını okur (bilgisayarın değişkenlerini bilerek okumaz:
    böylece Claude Code bir API anahtarını değil, aboneliğinizi kullanmaya devam eder)."""
    valores = {}
    if ENV.exists():
        for linea in ENV.read_text(encoding="utf-8-sig").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                valores[k.strip()] = v.strip().strip('"').strip("'")
    return valores


def guardar_env(nuevos):
    """.env içindeki o satırları yazar ya da değiştirir, diğerlerine dokunmaz."""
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
        return 0, {"error": {"message": f"Bağlanamadım ({e}). İnternetinizi kontrol edin."}}


def preguntar(empresa, clave, modelo, texto, espacio=""):
    """(kod, metin olarak cevap, okunan token, yazılan token, hata mesajı) döndürür.
    espacio: Claude workspace kimliği (wrkspc_...), yalnızca anahtarınızın bir workspace'i yoksa."""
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
            # Cevap «steps» ile gelir: metin «model_output» türündeki adımlardadır.
            pasos = [p for p in r.get("steps") or [] if isinstance(p, dict) and p.get("type") == "model_output"]
            salida = r.get("output_text") or texto_de(pasos) or texto_de(r.get("outputs") or [])
            u = r.get("usage", {}) or {}
            return cod, salida, u.get("total_input_tokens") or u.get("input_tokens"), \
                u.get("total_output_tokens") or u.get("output_tokens"), ""
    error = r.get("error")
    if isinstance(error, dict):
        # Mesaj ve varsa şirketin kodu (örneğin project_spend_limit_exceeded).
        codigos = [str(error.get("code") or ""), str((error.get("details") or {}).get("error_code") or "")
                   if isinstance(error.get("details"), dict) else ""]
        detalle = " ".join([str(error.get("message") or "")] + [c for c in codigos if c]).strip()
    else:
        detalle = str(error or "")
    return cod, "", None, None, detalle


def texto_de(partes):
    """Bir cevabın metnini, hangi biçimde gelirse gelsin birleştirir ('text' içeren parça listesi)."""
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
        return f"Anahtar geçerli değil, süresi dolmuş ya da silmişsiniz ({cod}). {consola} içinde yenisini oluşturun ve --configurar ile kaydedin."
    if "workspace" in bajo and "limit" not in bajo:
        return ("Claude anahtarınızın bir workspace'i yok. En kolay çözüm: yeni bir anahtar oluşturun ve oluştururken "
                "workspace'i seçin (Default ya da programınızınki). apis/LEEME.md dosyasına bakın.")
    if cod == 402 or "credit" in bajo or "billing" in bajo:
        return f"Kredi yok ya da fatura bilgileri eksik. {consola} içinde Billing bölümünü kontrol edin."
    if "spend" in bajo or "usage limit" in bajo:
        return f"Bir harcama limitine ulaştınız (sizinkine ya da hesabınızınkine). {consola} içinde harcama limitlerini kontrol edin."
    if cod == 404 or "model" in bajo:
        return ("Model yok ya da adı değişmiş. Şirketin model listesine bakın ve .env dosyanızdaki "
                f"{EMPRESAS[empresa]['modelo']} satırını değiştirin.")
    if cod == 429:
        return "Çok fazla istek ya da kota doldu (429). Bir dakika bekleyip yeniden deneyin."
    if cod == 0:
        return detalle
    return f"Hata {cod}: {detalle[:300]}"


def main(args):
    if not args or args[0] in ("-h", "--ayuda"):
        print(__doc__)
        return 1
    if args[0] == "--configurar":
        empresa = (args[1] if len(args) > 1 else "").lower()
        if empresa not in EMPRESAS:
            print("Hangisi olduğunu söyleyin: --configurar claude, --configurar openai ya da --configurar gemini")
            return 1
        nombre = EMPRESAS[empresa]["clave"]
        clave = getpass.getpass(f"{empresa} anahtarınızı yapıştırın (yapıştırırken gizlenir) ve Enter'a basın: ").strip()
        if not clave:
            print("Hiçbir şey yapıştırmadınız. Anahtar elinizdeyken yeniden çalıştırın.")
            return 1
        guardar_env({nombre: clave})
        print(f"Tamam: {nombre} .env dosyanıza kaydedildi (GitHub'a yüklenmez). Şununla deneyin: python apis/probar_api.py {empresa} \"Merhaba\"")
        return 0
    ver = args[0] == "--ver"
    if ver:
        args = args[1:]
    empresa = (args[0] if args else "").lower()
    if empresa not in EMPRESAS:
        print("Şirketi seçin: claude, openai ya da gemini. Örnek: python apis/probar_api.py claude \"Merhaba\"")
        return 1
    env = leer_env()
    datos = EMPRESAS[empresa]
    clave = env.get(datos["clave"], "")
    modelo = env.get(datos["modelo"]) or datos["por_defecto"]
    if ver:
        print(f"Şirket: {empresa} · .env içinde {datos['clave']} anahtarı: {'var' if clave else 'yok'} · Model: {modelo}")
        print("Hiçbir şey göndermedim: --ver ile hiçbir şey harcanmaz.")
        return 0 if clave else 1
    if not clave:
        print(f".env dosyanızda {datos['clave']} bulunamadı. Şunu çalıştırın: python apis/probar_api.py --configurar {empresa}")
        return 1
    texto = " ".join(args[1:]).strip() or "API'nin ne olduğunu bana tek cümleyle anlat."
    cod, salida, entrada, salida_tok, detalle = preguntar(empresa, clave, modelo, texto,
                                                          env.get("ANTHROPIC_WORKSPACE_ID", ""))
    if cod != 200:
        print("Çalışmadı:", explicar(cod, detalle, empresa))
        return 1
    print(salida.strip() or "(Cevap boş ya da yarım geldi: daha kısa bir istek deneyin.)")
    print(f"\n[{empresa} · {modelo} · {entrada if entrada is not None else '?'} token okudu · {salida_tok if salida_tok is not None else '?'} token yazdı]")
    print(f"Harcamayı {datos['consola']} üzerinden kontrol edin.")
    return 0


if __name__ == "__main__":
    try:  # Windows'ta, cevaptaki tuhaf bir karakter programı durdurmasın diye
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
