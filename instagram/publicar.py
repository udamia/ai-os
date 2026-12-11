"""写真、カルーセル、リールをあなたのInstagramに公開します。必ず、どう見えるかを確認してからです。実行するのはアシスタントです。

使い方（Macではpythonの代わりにpython3と入力します）:
    python instagram/publicar.py --revisar                 アカウントがつながっているか、次のステップはどれかを伝えます
    python instagram/publicar.py --abrir-llave             キーを貼り付けるウィンドウを開きます（貼り付けても表示されません）
    python instagram/publicar.py preparar foto.jpg --texto texto.txt          プレビューを作って開きます
    python instagram/publicar.py preparar 1.jpg 2.jpg 3.jpg --texto texto.txt     カルーセル（2〜20枚）
    python instagram/publicar.py preparar video.mp4 --texto texto.txt         リール
    python instagram/publicar.py ensayar <フォルダ>         すべてをInstagramに送り、公開の手前で止まります
    python instagram/publicar.py publicar <フォルダ> --ok <プレビューのコード>

prepararのオプション: 画像や動画をAIで作ったときは--ia（Instagramに表示されます）。
キーは、GitHubにアップロードされない.envにあります。このプログラムがキーを表示することはありません。
Instagramが写真を受け取れるように、その数分間だけ、あなたのパソコンがランダムなアドレスで写真を共有し、終わると閉じます。
Pythonに入っているものだけを使います（加えてCloudflareの無料の小さなプログラム。初回に自動でダウンロードされます）。
"""
import csv
import getpass
import hashlib
import html
import json
import platform
import re
import secrets
import shutil
import subprocess
import sys
import tarfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from datetime import date, datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

try:  # Windowsはcp1252で出力するため、UTF-8にします。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "telegram"))
import avisar  # noqa: E402  （.envを読み書きします）
import conectar  # noqa: E402  （キーを貼り付けるウィンドウを開きます）

API = "https://graph.instagram.com"
VERSION = "v27.0"
TRABAJOS = RAIZ / "trabajos" / "instagram"
PROGRAMAS = Path.home() / ".mi-cerebro"
FOTOS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".heic", ".webp", ".tif", ".tiff"}
VIDEOS = {".mp4", ".mov"}
ESPERA = 5  # 確認と確認の間の秒数


class Aviso(Exception):
    """本人が解決できること。そのまま、わかりやすい言葉で表示します。"""


# ------------------------------------------------------------------ Instagram
def llamar(metodo, ruta, llave, **datos):
    url = f"{API}/{ruta}"
    cuerpo = None
    if metodo == "GET":
        if datos:
            url += "?" + urllib.parse.urlencode(datos)
    else:
        cuerpo = urllib.parse.urlencode(datos).encode()
    pedido = urllib.request.Request(url, data=cuerpo, method=metodo, headers={"Authorization": f"Bearer {llave}"})
    try:
        with urllib.request.urlopen(pedido, timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            error = json.loads(e.read().decode()).get("error", {})
        except ValueError:
            error = {}
        codigo = error.get("code")
        detalle = error.get("error_user_msg") or error.get("message") or f"エラー {e.code}"
        if codigo == 190:
            raise Aviso("Instagramのキーの期限が切れたか、変わりました。Metaのアプリで新しいキーを作り、次のコマンドで保存してください: "
                        "python instagram/publicar.py --abrir-llave")
        if codigo in (10, 200):
            raise Aviso(f"キーに権限がひとつ足りません。Metaのアプリに、公開の権限が必要です。Instagramの返答: {detalle}")
        if codigo in (4, 9, 17, 32, 613):
            raise Aviso("Instagramがひと休みを求めています。リクエストが続きました。1時間後にもう一度試してください。")
        raise Aviso(f"Instagramの返答: {detalle}")
    except (urllib.error.URLError, TimeoutError) as e:
        raise Aviso(f"Instagramに接続できませんでした（{e}）。インターネットを確認して、もう一度試してください。")


def cuenta():
    env = avisar.leer_env()
    if not env.get("INSTAGRAM_TOKEN") or not env.get("INSTAGRAM_ID"):
        raise Aviso("Instagramはまだつながっていません。次のステップ: python instagram/publicar.py --abrir-llave")
    return renovar(env)


def renovar(env, hoy=None):
    """キーの有効期間は60日です。残りが30日を切ると、自動で更新されます。"""
    hoy = hoy or date.today()
    vence = env.get("INSTAGRAM_VENCE", "")
    try:
        quedan = (date.fromisoformat(vence) - hoy).days
    except ValueError:
        quedan = 0
    if quedan > 30:
        return env
    try:
        r = llamar("GET", "refresh_access_token", env["INSTAGRAM_TOKEN"], grant_type="ig_refresh_token", access_token=env["INSTAGRAM_TOKEN"])
    except Aviso:
        if quedan > 0:  # まだ使えます。今のキーで続けます
            return env
        raise
    nuevos = {"INSTAGRAM_TOKEN": r["access_token"], "INSTAGRAM_VENCE": (hoy + timedelta(seconds=int(r.get("expires_in", 5184000)))).isoformat()}
    avisar.guardar_env(nuevos)
    return {**env, **nuevos}


def guardar_llave():
    print("Metaのアプリで受け取ったキー（Instagramの「Generate token」ボタン）をここに貼り付けて、Enterキーを押してください。")
    print("貼り付けても表示されません。あなただけのものなので、わざとそうしています。\n")
    llave = getpass.getpass("Instagramのキー: ").strip()
    if len(llave) < 50 or " " in llave:
        print("\nキーの全体ではないようです。コピーのボタンでもう一度コピーして、試してください。")
        return 1
    yo = llamar("GET", f"{VERSION}/me", llave, fields="user_id,username,account_type")
    yo = yo["data"][0] if isinstance(yo.get("data"), list) and yo["data"] else yo
    avisar.guardar_env({"INSTAGRAM_TOKEN": llave, "INSTAGRAM_ID": str(yo["user_id"]), "INSTAGRAM_USUARIO": yo.get("username", ""),
                        "INSTAGRAM_VENCE": (date.today() + timedelta(days=60)).isoformat()})
    print(f"\nできました！あなたのアカウント@{yo.get('username', '?')}がつながりました。")
    print("アシスタントとのチャットに戻って、「キーを貼り付けました」と伝えてください。")
    return 0


def revisar():
    env = avisar.leer_env()
    if not env.get("INSTAGRAM_TOKEN"):
        print("⬜ Instagramのアカウント\n\n次のステップ: python instagram/publicar.py --abrir-llave")
        return 1
    env = cuenta()
    yo = llamar("GET", f"{VERSION}/me", env["INSTAGRAM_TOKEN"], fields="username,account_type")
    yo = yo["data"][0] if isinstance(yo.get("data"), list) and yo["data"] else yo
    print(f"✅ 接続済み: @{yo.get('username', '?')}\n✅ キーは有効です（公開するたびに自動で更新されます）")
    return 0


# ------------------------------------------------------------------ preparar
def medidas(foto):
    """JPGの幅と高さ。追加のプログラムは使いません。"""
    d = foto.read_bytes()
    i = 2
    while i < len(d) - 9:
        if d[i] != 0xFF:
            i += 1
            continue
        marca = d[i + 1]
        if 0xC0 <= marca <= 0xCF and marca not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(d[i + 7:i + 9], "big"), int.from_bytes(d[i + 5:i + 7], "big")
        i += 2 + int.from_bytes(d[i + 2:i + 4], "big") if marca not in (0xD8, 0x01, 0xFF) else (1 if marca == 0xFF else 2)
    raise Aviso(f"{foto.name}のサイズを読み取れませんでした。もう一度JPGで保存して、試してください。")


GUION_WINDOWS = r"""
Add-Type -AssemblyName System.Drawing
$o=[System.Drawing.Image]::FromFile($args[0])
foreach($p in $o.PropertyItems){if($p.Id -eq 274){switch($p.Value[0]){3{$o.RotateFlip('Rotate180FlipNone')}6{$o.RotateFlip('Rotate90FlipNone')}8{$o.RotateFlip('Rotate270FlipNone')}}}}
$e=[Math]::Min([double]1,[double]1440/$o.Width);$w=[int]($o.Width*$e);$h=[int]($o.Height*$e)
$b=New-Object System.Drawing.Bitmap $w,$h
$g=[System.Drawing.Graphics]::FromImage($b);$g.Clear([System.Drawing.Color]::White);$g.InterpolationMode='HighQualityBicubic';$g.DrawImage($o,0,0,$w,$h)
$c=[System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders()|Where-Object{$_.MimeType -eq 'image/jpeg'}
$q=New-Object System.Drawing.Imaging.EncoderParameters 1;$q.Param[0]=New-Object System.Drawing.Imaging.EncoderParameter([System.Drawing.Imaging.Encoder]::Quality, [long]92)
$b.Save($args[1],$c,$q);$g.Dispose();$b.Dispose();$o.Dispose()
"""


def a_jpg(origen, destino):
    """Instagramが受け取れるのは幅1440までのJPGです。元の写真には触れずに、その形にします。"""
    if sys.platform == "win32":
        guion = destino.with_suffix(".ps1")
        guion.write_text(GUION_WINDOWS, encoding="utf-8-sig")
        subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(guion), str(origen), str(destino)],
                       capture_output=True)
        guion.unlink(missing_ok=True)
    elif sys.platform == "darwin":
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "92", str(origen), "--out", str(destino)], capture_output=True)
        if destino.exists() and medidas(destino)[0] > 1440:
            subprocess.run(["sips", "--resampleWidth", "1440", str(destino)], capture_output=True)
    if destino.exists() and destino.stat().st_size == 0:
        destino.unlink()
    if not destino.exists() and origen.suffix.lower() in (".jpg", ".jpeg"):
        shutil.copy2(origen, destino)
    if not destino.exists():
        raise Aviso(f"{origen.name}をJPGに変換できませんでした。開いてJPGで保存し、もう一度試してください。")


def codigo_de(carpeta):
    """1文字でも写真1枚でも変わると、これも変わります。だから、OKは確認したものにだけ有効です。"""
    h = hashlib.sha256()
    for f in sorted(carpeta.iterdir()):
        if f.name[0].isdigit() or f.name in ("texto.txt", "pieza.json"):
            h.update(f.name.encode() + f.read_bytes())
    return h.hexdigest()[:6].upper()


def preparar(archivos, texto, con_ia=False, abrir=True):
    archivos = [Path(a) for a in archivos]
    for a in archivos:
        if not a.exists():
            raise Aviso(f"ファイル{a}が見つかりません。")
    if not archivos:
        raise Aviso("どの写真や動画を公開したいか、教えてください。")
    tipos = {"video" if a.suffix.lower() in VIDEOS else "foto" if a.suffix.lower() in FOTOS else a.suffix for a in archivos}
    if tipos - {"foto", "video"}:
        raise Aviso(f"Instagramが受け取れるのは、写真と、MP4またはMOVの動画です。これは別の形式です: {', '.join(sorted(tipos - {'foto', 'video'}))}")
    if tipos == {"video"} and len(archivos) == 1:
        tipo = "reel"
    elif tipos == {"foto"}:
        tipo = "foto" if len(archivos) == 1 else "carrusel"
    else:
        raise Aviso("公開できるのは、写真1枚、写真のカルーセル、またはリール（動画1本）です。")
    if len(archivos) > 20:
        raise Aviso("カルーセルに入る写真は20枚までです。")
    if len(texto) > 2200:
        raise Aviso(f"文章は{len(texto)}文字です。Instagramが受け取れるのは2,200文字までなので、少し短くしてください。")
    if texto.count("#") > 30:
        raise Aviso("Instagramのハッシュタグは30個までです。よく選んだ3〜5個で十分です。")
    carpeta = TRABAJOS / datetime.now().strftime("%Y-%m-%d-%H%M%S")
    carpeta.mkdir(parents=True)
    for n, a in enumerate(archivos, 1):
        if tipo == "reel":
            if a.stat().st_size > 300 * 1024 * 1024:
                raise Aviso("動画が300MBを超えています。軽くして書き出し、もう一度試してください。")
            shutil.copy2(a, carpeta / f"{n:02d}{a.suffix.lower()}")
            continue
        destino = carpeta / f"{n:02d}.jpg"
        a_jpg(a, destino)
        ancho, alto = medidas(destino)
        if not 0.79 <= ancho / alto <= 1.92:
            shutil.rmtree(carpeta, ignore_errors=True)
            raise Aviso(f"{a.name}は、Instagramのフィードには{'縦に長すぎ' if ancho < alto else '横に長すぎ'}ます。"
                        "1080 × 1350（縦長）か1080 × 1080（正方形）に切り抜いて、もう一度試してください。")
    (carpeta / "texto.txt").write_text(texto, encoding="utf-8")
    (carpeta / "pieza.json").write_text(json.dumps({"tipo": tipo, "con_ia": con_ia}), encoding="utf-8")
    codigo = codigo_de(carpeta)
    vista = carpeta / "vista-previa.html"
    vista.write_text(armar_vista(carpeta, tipo, texto, con_ia, codigo), encoding="utf-8")
    print(f"✅ プレビューができました: {vista}\n   種類: {'リール' if tipo == 'reel' else 'カルーセル（写真' + str(len(archivos)) + '枚）' if tipo == 'carrusel' else '写真1枚'}。"
          f"\n   この版のコード: {codigo}\n   本人が「はい」と言ったら: python instagram/publicar.py publicar \"{carpeta}\" --ok {codigo}")
    if abrir:
        webbrowser.open(vista.as_uri())
    return carpeta, codigo


def armar_vista(carpeta, tipo, texto, con_ia, codigo):
    usuario = html.escape(avisar.leer_env().get("INSTAGRAM_USUARIO") or "あなたのアカウント")
    piezas = "".join(f'<video src="{f.name}" controls></video>' if f.suffix in VIDEOS else f'<img src="{f.name}" alt="">'
                     for f in sorted(carpeta.iterdir()) if f.name[0].isdigit())
    return (f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            "<title>投稿はこう見えます</title><style>body{margin:0;background:#f6f4ef;color:#1f2328;font:20px/1.5 system-ui,'Segoe UI',Arial,sans-serif}"
            "main{max-width:520px;margin:0 auto;padding:28px 16px}h1{font-size:28px;margin:0 0 16px}.tarjeta{background:#fff;border:1px solid #e3dfd6;border-radius:16px;overflow:hidden}"
            ".cab,.txt{padding:14px 18px}.cab{font-weight:700}.fotos{display:flex;overflow-x:auto;scroll-snap-type:x mandatory}.fotos>*{flex:0 0 100%;width:100%;max-height:72vh;object-fit:contain;background:#111;scroll-snap-align:start}"
            ".txt{white-space:pre-wrap;overflow-wrap:anywhere;font-size:18px}.ia{color:#5b6470;font-size:16px}.pie{color:#5b6470;font-size:18px;margin-top:18px}</style></head><body><main>"
            f"<h1>投稿はこう見えます</h1><div class='tarjeta'><div class='cab'>@{usuario}{'<div class=ia>AI情報あり</div>' if con_ia else ''}</div>"
            f"<div class='fotos'>{piezas}</div><div class='txt'>{html.escape(texto)}</div></div>"
            f"<p class='pie'>{'スワイプすると、すべての写真を見られます。 ' if tipo == 'carrusel' else ''}よければ、チャットに戻ってアシスタントに「公開して」と伝えてください。 "
            f"変えたいところがあれば、そのまま伝えてください。<br>版 {codigo}</p></main></body></html>\n")


# ------------------------------------------------------------------ 写真を数分間だけ共有
def servidor(carpeta):
    """この投稿の写真だけを、ランダムなアドレスで渡します。"""
    secreto = secrets.token_urlsafe(16)
    permitidos = {f"/{secreto}/{f.name}": f for f in carpeta.iterdir() if f.name[0].isdigit()}
    tipos = {".jpg": "image/jpeg", ".mp4": "video/mp4", ".mov": "video/quicktime"}

    class Puerta(BaseHTTPRequestHandler):
        def responder(self, con_cuerpo):
            f = permitidos.get(self.path.split("?")[0])
            if f is None:
                self.send_error(404)
                return
            total = f.stat().st_size
            desde, hasta, estado = 0, total - 1, 200
            m = re.match(r"bytes=(\d+)-(\d*)$", self.headers.get("Range", ""))
            if m and int(m.group(1)) < total:
                desde, hasta, estado = int(m.group(1)), min(int(m.group(2) or total - 1), total - 1), 206
            self.send_response(estado)
            self.send_header("Content-Type", tipos[f.suffix])
            self.send_header("Content-Length", str(hasta - desde + 1))
            self.send_header("Accept-Ranges", "bytes")
            if estado == 206:
                self.send_header("Content-Range", f"bytes {desde}-{hasta}/{total}")
            self.end_headers()
            if con_cuerpo:
                with f.open("rb") as abierto:
                    abierto.seek(desde)
                    falta = hasta - desde + 1
                    while falta > 0:
                        parte = abierto.read(min(1 << 18, falta))
                        if not parte:
                            break
                        self.wfile.write(parte)
                        falta -= len(parte)

        def do_GET(self):
            self.responder(True)

        def do_HEAD(self):
            self.responder(False)

        def log_message(self, *_):
            pass

    s = ThreadingHTTPServer(("127.0.0.1", 0), Puerta)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, secreto


def cloudflared():
    """一時的なアドレスを開く、Cloudflareの公式の小さなプログラム。ダウンロードは一度だけです。"""
    if shutil.which("cloudflared"):
        return shutil.which("cloudflared")
    nombre = "cloudflared.exe" if sys.platform == "win32" else "cloudflared"
    destino = PROGRAMAS / nombre
    if destino.exists():
        return str(destino)
    arm = platform.machine().lower() in ("arm64", "aarch64")
    archivo = {"win32": "cloudflared-windows-amd64.exe", "darwin": f"cloudflared-darwin-{'arm64' if arm else 'amd64'}.tgz"}.get(
        sys.platform, f"cloudflared-linux-{'arm64' if arm else 'amd64'}")
    print("写真を共有する小さなプログラムをダウンロードしています（初回だけ）...")
    PROGRAMAS.mkdir(exist_ok=True)
    bajado = PROGRAMAS / archivo
    try:
        urllib.request.urlretrieve(f"https://github.com/cloudflare/cloudflared/releases/latest/download/{archivo}", bajado)
    except (urllib.error.URLError, OSError) as e:
        raise Aviso(f"Cloudflareのプログラムをダウンロードできませんでした（{e}）。インターネットを確認して、もう一度試してください。")
    if archivo.endswith(".tgz"):
        with tarfile.open(bajado) as t:
            destino.write_bytes(t.extractfile("cloudflared").read())
        bajado.unlink()
    else:
        bajado.replace(destino)
    destino.chmod(0o755)
    return str(destino)


def abrir_direccion(puerto):
    p = subprocess.Popen([cloudflared(), "tunnel", "--no-autoupdate", "--url", f"http://127.0.0.1:{puerto}"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
                         creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0)
    hallada, lista = [], threading.Event()

    def leer():  # 最後まで読み続けます。そうしないとプログラムが止まります
        for linea in p.stderr:
            m = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", linea)
            if m and not hallada:
                hallada.append(m.group(0))
            if "Registered tunnel connection" in linea:
                lista.set()

    threading.Thread(target=leer, daemon=True).start()
    if not lista.wait(150) or not hallada:
        p.terminate()
        raise Aviso("写真用の一時的なアドレスを開けませんでした。1分後にもう一度試してください。")
    return p, hallada[0]


def esperar_direccion(url):
    time.sleep(6)  # 開いた直後: 早く探しすぎると、パソコンが「存在しない」と覚えてしまいます
    for _ in range(20):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=15) as r:
                if r.status == 200:
                    return
        except (urllib.error.URLError, TimeoutError, OSError):
            pass
        time.sleep(2)
    raise Aviso("写真の一時的なアドレスから返答がありませんでした。1分後にもう一度試してください。")


# ------------------------------------------------------------------ publicar
def esperar_lista(pieza, llave):
    for _ in range(int(600 / max(ESPERA, 0.01)) if ESPERA else 50):
        r = llamar("GET", f"{VERSION}/{pieza}", llave, fields="status_code,status")
        if r.get("status_code") == "FINISHED":
            return
        if r.get("status_code") in ("ERROR", "EXPIRED"):
            raise Aviso(f"Instagramがファイルを読み取れませんでした: {r.get('status', '詳細なし')}")
        time.sleep(ESPERA)
    raise Aviso("Instagramがまだファイルを処理しています。少したってから、もう一度試してください。")


def mandar(carpeta, env, base):
    """写真、カルーセル、リールをInstagramに渡します。まだ何も公開されません。"""
    llave, ig = env["INSTAGRAM_TOKEN"], env["INSTAGRAM_ID"]
    pieza = json.loads((carpeta / "pieza.json").read_text(encoding="utf-8"))
    texto = (carpeta / "texto.txt").read_text(encoding="utf-8")
    ia = {"is_ai_generated": "true"} if pieza.get("con_ia") else {}
    archivos = [f for f in sorted(carpeta.iterdir()) if f.name[0].isdigit()]
    if pieza["tipo"] == "reel":
        final = llamar("POST", f"{VERSION}/{ig}/media", llave, media_type="REELS", video_url=f"{base}/{archivos[0].name}", caption=texto, **ia)["id"]
    elif pieza["tipo"] == "foto":
        final = llamar("POST", f"{VERSION}/{ig}/media", llave, image_url=f"{base}/{archivos[0].name}", caption=texto, **ia)["id"]
    else:
        hijas = [llamar("POST", f"{VERSION}/{ig}/media", llave, image_url=f"{base}/{f.name}", is_carousel_item="true")["id"] for f in archivos]
        for h in hijas:
            esperar_lista(h, llave)
        final = llamar("POST", f"{VERSION}/{ig}/media", llave, media_type="CAROUSEL", children=",".join(hijas), caption=texto, **ia)["id"]
    esperar_lista(final, llave)
    return final


def subir(carpeta, codigo, publicar_de_verdad=True):
    carpeta = Path(carpeta)
    if not (carpeta / "pieza.json").exists():
        raise Aviso("そのフォルダには、準備した投稿がありません。先に: python instagram/publicar.py preparar ...")
    if (carpeta / "publicada.json").exists():
        raise Aviso("この投稿はもう公開されています: " + json.loads((carpeta / "publicada.json").read_text(encoding="utf-8")).get("link", ""))
    if publicar_de_verdad and codigo != codigo_de(carpeta):
        raise Aviso("この版のコードではありません。プレビューのあとで何かが変わりました。もう一度確認して、表示されるコードを使ってください。")
    env = cuenta()
    s, secreto = servidor(carpeta)
    tunel = None
    try:
        primero = next(f for f in sorted(carpeta.iterdir()) if f.name[0].isdigit())
        for vuelta in (1, 2, 3):  # ひとつのアドレスが開かなければ、別のもので試します
            try:
                tunel, direccion = abrir_direccion(s.server_port)
                base = f"{direccion}/{secreto}"
                esperar_direccion(f"{base}/{primero.name}")
                break
            except Aviso:
                if tunel:
                    tunel.terminate()
                if vuelta == 3:
                    raise
        pieza = mandar(carpeta, env, base)
        if not publicar_de_verdad:
            print("✅ リハーサル完了: Instagramがすべてを受け取り、準備ができました。何も公開されていません。")
            return 0
        publicado = llamar("POST", f"{VERSION}/{env['INSTAGRAM_ID']}/media_publish", env["INSTAGRAM_TOKEN"], creation_id=pieza)["id"]
        (carpeta / "publicada.json").write_text(json.dumps({"id": publicado}), encoding="utf-8")  # 何よりも先に: 二重に公開されないように
    finally:
        if tunel:
            tunel.terminate()
        s.shutdown()
    try:
        link = llamar("GET", f"{VERSION}/{publicado}", env["INSTAGRAM_TOKEN"], fields="permalink").get("permalink", "")
    except Aviso:
        link = ""
    (carpeta / "publicada.json").write_text(json.dumps({"id": publicado, "link": link}), encoding="utf-8")
    registro = TRABAJOS / "registro.csv"
    estrena = not registro.exists()
    with registro.open("a", encoding="utf-8-sig" if estrena else "utf-8", newline="") as f:
        w = csv.writer(f)
        if estrena:
            w.writerow(["fecha", "tipo", "link", "texto"])
        w.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), json.loads((carpeta / "pieza.json").read_text(encoding="utf-8"))["tipo"], link,
                    (carpeta / "texto.txt").read_text(encoding="utf-8")[:80].replace("\n", " ")])
    print(f"🎉 公開しました！{link}")
    return 0


def main(args):
    if not args or args[0] in ("--help", "-h", "--ayuda"):
        print(__doc__)
        return 0
    orden, resto = args[0], args[1:]
    if orden == "--revisar":
        return revisar()
    if orden == "--llave":
        return guardar_llave()
    if orden == "--abrir-llave":
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} instagram/publicar.py --llave", "Instagramのキー")
    if orden == "preparar":
        texto, archivos, i = "", [], 0
        while i < len(resto):
            if resto[i] == "--texto" and i + 1 < len(resto):
                ruta = Path(resto[i + 1])
                if not ruta.exists():
                    raise Aviso(f"文章が見つかりません: {ruta}")
                texto = ruta.read_text(encoding="utf-8-sig").strip()
                i += 2
                continue
            if not resto[i].startswith("--"):
                archivos.append(resto[i])
            i += 1
        preparar(archivos, texto, con_ia="--ia" in resto, abrir="--sin-abrir" not in resto)
        return 0
    if orden in ("publicar", "ensayar") and resto:
        codigo = resto[resto.index("--ok") + 1].upper() if "--ok" in resto and resto.index("--ok") + 1 < len(resto) else ""
        if orden == "publicar" and not codigo:
            raise Aviso("OKがまだです。プレビューを見て、表示されるコードを--okにつけてください。")
        return subir(resto[0], codigo, orden == "publicar")
    print(__doc__)
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Aviso as a:
        print(a)
        sys.exit(1)
