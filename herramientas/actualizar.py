"""フォルダの最新版を取り込みます。あなたのものには触れません。実行するのはアシスタントです（Skill actualizar-mi-cerebro）。

使い方（Macではpythonの代わりにpython3と入力します）:
    python herramientas/actualizar.py            何が届くかを表示します。何も変えません
    python herramientas/actualizar.py --hacer    取り込みます。置き換えるものはすべて控えを残します
    python herramientas/actualizar.py --volver   前回の更新の前の状態に戻します

あなたの情報（コンテキスト、お客様、決定、記憶、仕事、WhatsAppの返信文、キー）には決して触れません。
あなたが変えたファイルはそのまま残り、新しいフォルダのものは見比べられるように別に保管します。
Pythonに入っているものだけを使います。何もインストールする必要はありません。
"""
import hashlib
import io
import json
import shutil
import sys
import urllib.error
import urllib.request
import zipfile
from datetime import datetime
from pathlib import Path

try:  # Windowsはcp1252で出力するため、UTF-8にします。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
RAMA = "ja"
ORIGEN = f"https://codeload.github.com/udamia/ai-os/zip/refs/heads/{RAMA}"
VERSIONES = "herramientas/versiones.json"
COPIAS = RAIZ / "archivo" / "copias-de-la-carpeta"
# あなたのもの: 空であっても、ここには決して書き込みません。
TUYO = ("contexto/", "clientes-privado/", "decisiones/", "memoria/", "trabajos/", "archivo/", "secretos/", ".env",
        "whatsapp/mis-respuestas.md", "whatsapp/para-el-agente-de-meta.md", "whatsapp/flujos/mi-", "whatsapp/flujos/ficha-del-flujo")


def huella(datos):
    """WindowsでもMacでも同じです。改行の違いは数えません。"""
    x = hashlib.sha256(datos.replace(b"\r\n", b"\n")).hexdigest()[:16]
    return "h" + x if x.isdigit() else x


def es_tuyo(ruta):
    return ruta != ".env.ejemplo" and ruta.startswith(TUYO)


def bajar():
    try:
        with urllib.request.urlopen(ORIGEN, timeout=120) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
    except (urllib.error.URLError, TimeoutError, zipfile.BadZipFile) as e:
        print(f"フォルダを取り込めませんでした（{e}）。インターネットを確認して、もう一度試してください。何も変わっていません。")
        return None
    archivos = {}
    for n in z.namelist():
        ruta = n.split("/", 1)[1] if "/" in n else ""
        if ruta and not n.endswith("/") and ".." not in ruta.split("/"):
            archivos[ruta] = z.read(n)
    return archivos


def comparar(archivos):
    """次に分けます: 追加するもの、更新するもの、あなたが変えたもの、あなたが外したもの。"""
    datos = json.loads(archivos[VERSIONES].decode("utf-8")) if VERSIONES in archivos else {"archivos": {}}
    conocidos = datos["archivos"]
    local = RAIZ / VERSIONES
    mia = json.loads(local.read_text(encoding="utf-8")).get("numero", 1) if local.exists() else 1
    plan = {"sumar": [], "renovar": [], "tuyos": [], "sacados": []}
    for ruta, nuevo in sorted(archivos.items()):
        if es_tuyo(ruta):
            continue
        destino = RAIZ / ruta
        info = conocidos.get(ruta, {"desde": mia + 1, "huellas": []})
        if not destino.exists():
            plan["sumar" if info["desde"] > mia else "sacados"].append(ruta)
        elif huella(destino.read_bytes()) != huella(nuevo):
            oficial = ruta == VERSIONES or huella(destino.read_bytes()) in info["huellas"]
            plan["renovar" if oficial else "tuyos"].append(ruta)
    return plan


def mostrar(plan, archivos):
    skills = sorted({r.split("/")[2] for r in plan["sumar"] if r.startswith(".claude/skills/")})
    if not plan["sumar"] and not plan["renovar"]:
        print("✅ あなたのフォルダは最新です。")
    else:
        print(f"追加: {len(plan['sumar'])}ファイル。更新: {len(plan['renovar'])}。")
        if skills:
            print("追加されるコマンド: " + ", ".join("/" + s for s in skills))
    if plan["tuyos"]:
        print("\n次のものはあなたが手を加えたので、そのまま残します:")
        for r in plan["tuyos"]:
            print("  ·", r)
    print("\nあなたの情報（コンテキスト、お客様、決定、記憶、仕事、キー）はそのままです。")


def hacer(plan, archivos):
    copia = COPIAS / datetime.now().strftime("%Y-%m-%d-%H%M%S")
    for ruta in plan["renovar"]:
        (copia / "antes" / ruta).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(RAIZ / ruta, copia / "antes" / ruta)
    for ruta in plan["tuyos"]:
        (copia / "para-mirar" / ruta).parent.mkdir(parents=True, exist_ok=True)
        (copia / "para-mirar" / ruta).write_bytes(archivos[ruta])
    copia.mkdir(parents=True, exist_ok=True)
    (copia / "lista.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    for ruta in plan["sumar"] + plan["renovar"]:
        destino = RAIZ / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(archivos[ruta])
    print(f"\n✅ できました。前の状態の控えはこちらです: {copia.relative_to(RAIZ).as_posix()}")
    print("Claudeを閉じて、このフォルダでもう一度開くと、すべてのコマンドが表示されます。")
    return 0


def volver():
    copias = sorted(c for c in COPIAS.glob("*") if (c / "lista.json").exists()) if COPIAS.exists() else []
    if not copias:
        print("戻せる控えはありません。")
        return 1
    copia = copias[-1]
    plan = json.loads((copia / "lista.json").read_text(encoding="utf-8"))
    for ruta in plan["renovar"]:
        shutil.copy2(copia / "antes" / ruta, RAIZ / ruta)
    for ruta in plan["sumar"]:  # 削除はしません。控えに残します
        if (RAIZ / ruta).exists():
            (copia / "sumados" / ruta).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(RAIZ / ruta), str(copia / "sumados" / ruta))
            carpeta = (RAIZ / ruta).parent
            while carpeta != RAIZ and not any(carpeta.iterdir()):
                carpeta.rmdir()
                carpeta = carpeta.parent
    (copia / "lista.json").rename(copia / "lista-usada.json")
    print("✅ あなたのフォルダは、前の状態に戻りました。")
    return 0


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
        return 0
    if not (RAIZ / "AGENTS.md").exists():
        print("これは、あなたのmi-cerebroフォルダの中で実行します。")
        return 1
    if "--volver" in args:
        return volver()
    archivos = bajar()
    if archivos is None:
        return 1
    plan = comparar(archivos)
    mostrar(plan, archivos)
    if "--hacer" in args and (plan["sumar"] or plan["renovar"]):
        return hacer(plan, archivos)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
