"""Публикува във вашия Instagram снимка, въртележка или рийл, винаги след като видите как изглежда. Изпълнява го асистентът ви.

Употреба (на Mac пишете python3 вместо python):
    python instagram/publicar.py --revisar                 казва дали профилът ви е свързан и коя е следващата стъпка
    python instagram/publicar.py --abrir-llave             отваря прозорец за поставяне на ключа (не се вижда, докато го поставяте)
    python instagram/publicar.py preparar foto.jpg --texto texto.txt          подготвя прегледа и ви го отваря
    python instagram/publicar.py preparar 1.jpg 2.jpg 3.jpg --texto texto.txt     въртележка (от 2 до 20)
    python instagram/publicar.py preparar video.mp4 --texto texto.txt         рийл
    python instagram/publicar.py ensayar <папка>         праща всичко на Instagram и спира преди публикуването
    python instagram/publicar.py publicar <папка> --ok <код от прегледа>

Опции на preparar: --ia, ако изображението или видеото е направено с изкуствен интелект (Instagram го показва).
Ключът е във вашия .env, който не се качва в GitHub. Тази програма никога не го показва.
За да получи Instagram снимката, компютърът ви я споделя на случаен адрес за тези няколко минути и после го затваря.
Ползва само това, което идва с Python (и малка безплатна програма от Cloudflare, която се изтегля сама първия път).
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

try:  # Windows пише в cp1252: налагаме UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "telegram"))
import avisar  # noqa: E402  (чете и записва .env)
import conectar  # noqa: E402  (отваря прозореца за поставяне на ключа)

API = "https://graph.instagram.com"
VERSION = "v27.0"
TRABAJOS = RAIZ / "trabajos" / "instagram"
PROGRAMAS = Path.home() / ".mi-cerebro"
FOTOS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".heic", ".webp", ".tif", ".tiff"}
VIDEOS = {".mp4", ".mov"}
ESPERA = 5  # секунди между една проверка и следващата


class Aviso(Exception):
    """Нещо, което човекът може да оправи сам: показва се както е, с прости думи."""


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
        detalle = error.get("error_user_msg") or error.get("message") or f"грешка {e.code}"
        if codigo == 190:
            raise Aviso("Ключът ви за Instagram е изтекъл или е сменен. Създайте нов в приложението си на Meta и го запазете с: "
                        "python instagram/publicar.py --abrir-llave")
        if codigo in (10, 200):
            raise Aviso(f"На ключа му липсва разрешение. Приложението ви на Meta трябва да има разрешенията за публикуване. Instagram каза: {detalle}")
        if codigo in (4, 9, 17, 32, 613):
            raise Aviso("Instagram иска почивка: имаше много заявки една след друга. Пробвайте пак след час.")
        raise Aviso(f"Instagram отговори: {detalle}")
    except (urllib.error.URLError, TimeoutError) as e:
        raise Aviso(f"Не успях да се свържа с Instagram ({e}). Проверете интернета и пробвайте пак.")


def cuenta():
    env = avisar.leer_env()
    if not env.get("INSTAGRAM_TOKEN") or not env.get("INSTAGRAM_ID"):
        raise Aviso("Вашият Instagram още не е свързан. Следващата стъпка: python instagram/publicar.py --abrir-llave")
    return renovar(env)


def renovar(env, hoy=None):
    """Ключът важи 60 дни. Когато му остават по-малко от 30, се подновява сам."""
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
        if quedan > 0:  # още важи: продължаваме с този, който имаме
            return env
        raise
    nuevos = {"INSTAGRAM_TOKEN": r["access_token"], "INSTAGRAM_VENCE": (hoy + timedelta(seconds=int(r.get("expires_in", 5184000)))).isoformat()}
    avisar.guardar_env(nuevos)
    return {**env, **nuevos}


def guardar_llave():
    print("Поставете тук ключа, който ви даде приложението ви на Meta (бутонът „Generate token“ на Instagram), и натиснете Enter.")
    print("Не се вижда, докато го поставяте: нарочно е така, той е само ваш.\n")
    llave = getpass.getpass("Ключ за Instagram: ").strip()
    if len(llave) < 50 or " " in llave:
        print("\nТова не прилича на целия ключ. Копирайте го пак с бутона за копиране и пробвайте отново.")
        return 1
    yo = llamar("GET", f"{VERSION}/me", llave, fields="user_id,username,account_type")
    yo = yo["data"][0] if isinstance(yo.get("data"), list) and yo["data"] else yo
    avisar.guardar_env({"INSTAGRAM_TOKEN": llave, "INSTAGRAM_ID": str(yo["user_id"]), "INSTAGRAM_USUARIO": yo.get("username", ""),
                        "INSTAGRAM_VENCE": (date.today() + timedelta(days=60)).isoformat()})
    print(f"\nГотово! Профилът ви @{yo.get('username', '?')} е свързан.")
    print("Върнете се в чата с асистента си и му кажете: „поставих ключа“.")
    return 0


def revisar():
    env = avisar.leer_env()
    if not env.get("INSTAGRAM_TOKEN"):
        print("⬜ Вашият профил в Instagram\n\nСледващата стъпка: python instagram/publicar.py --abrir-llave")
        return 1
    env = cuenta()
    yo = llamar("GET", f"{VERSION}/me", env["INSTAGRAM_TOKEN"], fields="username,account_type")
    yo = yo["data"][0] if isinstance(yo.get("data"), list) and yo["data"] else yo
    print(f"✅ Свързан: @{yo.get('username', '?')}\n✅ Ключът е актуален (подновява се сам при всяко публикуване)")
    return 0


# ------------------------------------------------------------------ preparar
def medidas(foto):
    """Ширина и височина на JPG, без допълнителни програми."""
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
    raise Aviso(f"Не успях да прочета размерите на {foto.name}. Запазете я пак като JPG и пробвайте отново.")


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
    """Instagram приема JPG до 1440 ширина: оставя я така, без да пипа оригинала."""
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
        raise Aviso(f"Не успях да превърна {origen.name} в JPG. Отворете я, запазете я като JPG и пробвайте отново.")


def codigo_de(carpeta):
    """Сменя се, ако се смени буква или снимка: така ОК важи само за това, което сте видели."""
    h = hashlib.sha256()
    for f in sorted(carpeta.iterdir()):
        if f.name[0].isdigit() or f.name in ("texto.txt", "pieza.json"):
            h.update(f.name.encode() + f.read_bytes())
    return h.hexdigest()[:6].upper()


def preparar(archivos, texto, con_ia=False, abrir=True):
    archivos = [Path(a) for a in archivos]
    for a in archivos:
        if not a.exists():
            raise Aviso(f"Не намирам файла {a}.")
    if not archivos:
        raise Aviso("Кажете ми коя снимка или кое видео искате да публикувате.")
    tipos = {"video" if a.suffix.lower() in VIDEOS else "foto" if a.suffix.lower() in FOTOS else a.suffix for a in archivos}
    if tipos - {"foto", "video"}:
        raise Aviso(f"Instagram приема снимки и видеа MP4 или MOV. Това е нещо друго: {', '.join(sorted(tipos - {'foto', 'video'}))}")
    if tipos == {"video"} and len(archivos) == 1:
        tipo = "reel"
    elif tipos == {"foto"}:
        tipo = "foto" if len(archivos) == 1 else "carrusel"
    else:
        raise Aviso("Мога да публикувам снимка, въртележка от снимки или рийл (едно-единствено видео).")
    if len(archivos) > 20:
        raise Aviso("Във въртележката влизат до 20 снимки.")
    if len(texto) > 2200:
        raise Aviso(f"Текстът е {len(texto)} знака, а Instagram приема до 2200. Съкратете го малко.")
    if texto.count("#") > 30:
        raise Aviso("Instagram приема до 30 хаштага. Стигат 3 до 5 добре избрани.")
    carpeta = TRABAJOS / datetime.now().strftime("%Y-%m-%d-%H%M%S")
    carpeta.mkdir(parents=True)
    for n, a in enumerate(archivos, 1):
        if tipo == "reel":
            if a.stat().st_size > 300 * 1024 * 1024:
                raise Aviso("Видеото е над 300 MB. Експортирайте го по-леко и пробвайте отново.")
            shutil.copy2(a, carpeta / f"{n:02d}{a.suffix.lower()}")
            continue
        destino = carpeta / f"{n:02d}.jpg"
        a_jpg(a, destino)
        ancho, alto = medidas(destino)
        if not 0.79 <= ancho / alto <= 1.92:
            shutil.rmtree(carpeta, ignore_errors=True)
            raise Aviso(f"{a.name} е твърде {'висока' if ancho < alto else 'широка'} за лентата на Instagram. "
                        "Изрежете я на 1080 × 1350 (вертикално) или на 1080 × 1080 (квадрат) и пробвайте отново.")
    (carpeta / "texto.txt").write_text(texto, encoding="utf-8")
    (carpeta / "pieza.json").write_text(json.dumps({"tipo": tipo, "con_ia": con_ia}), encoding="utf-8")
    codigo = codigo_de(carpeta)
    vista = carpeta / "vista-previa.html"
    vista.write_text(armar_vista(carpeta, tipo, texto, con_ia, codigo), encoding="utf-8")
    print(f"✅ Прегледът е готов: {vista}\n   Това е {'рийл' if tipo == 'reel' else 'въртележка със снимки: ' + str(len(archivos)) if tipo == 'carrusel' else 'една снимка'}."
          f"\n   Код на тази версия: {codigo}\n   Когато човекът каже да: python instagram/publicar.py publicar \"{carpeta}\" --ok {codigo}")
    if abrir:
        webbrowser.open(vista.as_uri())
    return carpeta, codigo


def armar_vista(carpeta, tipo, texto, con_ia, codigo):
    usuario = html.escape(avisar.leer_env().get("INSTAGRAM_USUARIO") or "вашият_профил")
    piezas = "".join(f'<video src="{f.name}" controls></video>' if f.suffix in VIDEOS else f'<img src="{f.name}" alt="">'
                     for f in sorted(carpeta.iterdir()) if f.name[0].isdigit())
    return (f'<!doctype html><html lang="bg"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            "<title>Ето как изглежда публикацията ви</title><style>body{margin:0;background:#f6f4ef;color:#1f2328;font:20px/1.5 system-ui,'Segoe UI',Arial,sans-serif}"
            "main{max-width:520px;margin:0 auto;padding:28px 16px}h1{font-size:28px;margin:0 0 16px}.tarjeta{background:#fff;border:1px solid #e3dfd6;border-radius:16px;overflow:hidden}"
            ".cab,.txt{padding:14px 18px}.cab{font-weight:700}.fotos{display:flex;overflow-x:auto;scroll-snap-type:x mandatory}.fotos>*{flex:0 0 100%;width:100%;max-height:72vh;object-fit:contain;background:#111;scroll-snap-align:start}"
            ".txt{white-space:pre-wrap;overflow-wrap:anywhere;font-size:18px}.ia{color:#5b6470;font-size:16px}.pie{color:#5b6470;font-size:18px;margin-top:18px}</style></head><body><main>"
            f"<h1>Ето как изглежда публикацията ви</h1><div class='tarjeta'><div class='cab'>@{usuario}{'<div class=ia>С информация за ИИ</div>' if con_ia else ''}</div>"
            f"<div class='fotos'>{piezas}</div><div class='txt'>{html.escape(texto)}</div></div>"
            f"<p class='pie'>{'Плъзнете, за да видите всички снимки. ' if tipo == 'carrusel' else ''}Ако ви харесва, върнете се в чата и кажете на асистента си: „публикувай я“. "
            f"Ако искате да промените нещо, просто му го кажете.<br>Версия {codigo}</p></main></body></html>\n")


# ------------------------------------------------------------------ споделяне на снимката за няколко минути
def servidor(carpeta):
    """Дава само снимките от тази публикация, на случаен адрес."""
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
    """Малката официална програма на Cloudflare, която отваря временния адрес. Изтегля се само веднъж."""
    if shutil.which("cloudflared"):
        return shutil.which("cloudflared")
    nombre = "cloudflared.exe" if sys.platform == "win32" else "cloudflared"
    destino = PROGRAMAS / nombre
    if destino.exists():
        return str(destino)
    arm = platform.machine().lower() in ("arm64", "aarch64")
    archivo = {"win32": "cloudflared-windows-amd64.exe", "darwin": f"cloudflared-darwin-{'arm64' if arm else 'amd64'}.tgz"}.get(
        sys.platform, f"cloudflared-linux-{'arm64' if arm else 'amd64'}")
    print("Изтеглям малката програма, която споделя снимката (само първия път)...")
    PROGRAMAS.mkdir(exist_ok=True)
    bajado = PROGRAMAS / archivo
    try:
        urllib.request.urlretrieve(f"https://github.com/cloudflare/cloudflared/releases/latest/download/{archivo}", bajado)
    except (urllib.error.URLError, OSError) as e:
        raise Aviso(f"Не успях да изтегля програмата на Cloudflare ({e}). Проверете интернета и пробвайте пак.")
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

    def leer():  # продължава да чете до края: иначе програмата спира
        for linea in p.stderr:
            m = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", linea)
            if m and not hallada:
                hallada.append(m.group(0))
            if "Registered tunnel connection" in linea:
                lista.set()

    threading.Thread(target=leer, daemon=True).start()
    if not lista.wait(150) or not hallada:
        p.terminate()
        raise Aviso("Не успях да отворя временния адрес за снимката. Пробвайте пак след минута.")
    return p, hallada[0]


def esperar_direccion(url):
    time.sleep(6)  # току-що отворен: ако се потърси твърде рано, компютърът запомня, че „не съществува“
    for _ in range(20):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=15) as r:
                if r.status == 200:
                    return
        except (urllib.error.URLError, TimeoutError, OSError):
            pass
        time.sleep(2)
    raise Aviso("Временният адрес на снимката не отговори. Пробвайте пак след минута.")


# ------------------------------------------------------------------ publicar
def esperar_lista(pieza, llave):
    for _ in range(int(600 / max(ESPERA, 0.01)) if ESPERA else 50):
        r = llamar("GET", f"{VERSION}/{pieza}", llave, fields="status_code,status")
        if r.get("status_code") == "FINISHED":
            return
        if r.get("status_code") in ("ERROR", "EXPIRED"):
            raise Aviso(f"Instagram не успя да прочете файла: {r.get('status', 'без подробности')}")
        time.sleep(ESPERA)
    raise Aviso("Instagram още обработва файла. Пробвайте пак след малко.")


def mandar(carpeta, env, base):
    """Дава на Instagram снимката, въртележката или рийла. Още нищо не се публикува."""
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
        raise Aviso("В тази папка няма подготвена публикация. Първо: python instagram/publicar.py preparar ...")
    if (carpeta / "publicada.json").exists():
        raise Aviso("Тази публикация вече е излязла: " + json.loads((carpeta / "publicada.json").read_text(encoding="utf-8")).get("link", ""))
    if publicar_de_verdad and codigo != codigo_de(carpeta):
        raise Aviso("Кодът не е на тази версия: нещо се е променило след прегледа. Погледнете го пак и ползвайте кода, който показва.")
    env = cuenta()
    s, secreto = servidor(carpeta)
    tunel = None
    try:
        primero = next(f for f in sorted(carpeta.iterdir()) if f.name[0].isdigit())
        for vuelta in (1, 2, 3):  # ако един адрес не се отвори, пробва се друг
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
            print("✅ Пробата е завършена: Instagram получи всичко и е готов. Нищо не е публикувано.")
            return 0
        publicado = llamar("POST", f"{VERSION}/{env['INSTAGRAM_ID']}/media_publish", env["INSTAGRAM_TOKEN"], creation_id=pieza)["id"]
        (carpeta / "publicada.json").write_text(json.dumps({"id": publicado}), encoding="utf-8")  # преди всичко: да не излезе два пъти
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
    print(f"🎉 Публикувано! {link}")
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
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} instagram/publicar.py --llave", "Ключът за Instagram")
    if orden == "preparar":
        texto, archivos, i = "", [], 0
        while i < len(resto):
            if resto[i] == "--texto" and i + 1 < len(resto):
                ruta = Path(resto[i + 1])
                if not ruta.exists():
                    raise Aviso(f"Не намирам текста: {ruta}")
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
            raise Aviso("Липсва ОК: погледнете прегледа и добавете --ok с кода, който показва.")
        return subir(resto[0], codigo, orden == "publicar")
    print(__doc__)
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Aviso as a:
        print(a)
        sys.exit(1)
