"""Kiteszi az Instagramodra a fotót, a körhintát vagy a reelt, de mindig csak azután, hogy megnézted, hogyan fog kinézni. Az asszisztensed futtatja.

Használat (Macen a python helyett python3-at írj):
    python instagram/publicar.py --revisar                 megmondja, hogy be van-e kötve a fiókod, és mi a következő lépés
    python instagram/publicar.py --abrir-llave             megnyit egy ablakot, ahová beillesztheted a kulcsot (beillesztéskor nem látszik)
    python instagram/publicar.py preparar foto.jpg --texto texto.txt          elkészíti az előnézetet és megnyitja neked
    python instagram/publicar.py preparar 1.jpg 2.jpg 3.jpg --texto texto.txt     körhinta (2–20 fotó)
    python instagram/publicar.py preparar video.mp4 --texto texto.txt         reel
    python instagram/publicar.py ensayar <mappa>         mindent elküld az Instagramnak, és a közzététel előtt megáll
    python instagram/publicar.py publicar <mappa> --ok <az előnézet kódja>

A preparar beállítása: --ia, ha a kép vagy a videó mesterséges intelligenciával készült (az Instagram ezt jelzi).
A kulcs a .env fájlodban van, ami nem kerül fel a GitHubra. Ez a program soha nem mutatja meg.
Hogy az Instagram megkapja a fotót, a géped néhány percre megosztja egy véletlenszerű címen, utána bezárja.
Csak azt használja, ami a Pythonban eleve benne van (meg a Cloudflare egy ingyenes kis programját, amit első alkalommal magától letölt).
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

try:  # Windowson cp1252 a kiírás: UTF-8-at kényszerítünk.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "telegram"))
import avisar  # noqa: E402  (olvassa és menti a .env fájlt)
import conectar  # noqa: E402  (megnyitja az ablakot a kulcs beillesztéséhez)

API = "https://graph.instagram.com"
VERSION = "v27.0"
TRABAJOS = RAIZ / "trabajos" / "instagram"
PROGRAMAS = Path.home() / ".mi-cerebro"
FOTOS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".heic", ".webp", ".tif", ".tiff"}
VIDEOS = {".mp4", ".mov"}
ESPERA = 5  # ennyi másodperc telik el két ellenőrzés között


class Aviso(Exception):
    """Olyasmi, amit a felhasználó maga is meg tud oldani: szó szerint, közérthetően jelenik meg."""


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
        detalle = error.get("error_user_msg") or error.get("message") or f"hiba {e.code}"
        if codigo == 190:
            raise Aviso("Az Instagram-kulcsod lejárt vagy megváltozott. Készíts egy újat a Meta-alkalmazásodban, és mentsd el ezzel: "
                        "python instagram/publicar.py --abrir-llave")
        if codigo in (10, 200):
            raise Aviso(f"A kulcsból hiányzik egy engedély. A Meta-alkalmazásodban meg kell adni a közzétételi engedélyeket. Az Instagram ezt írta: {detalle}")
        if codigo in (4, 9, 17, 32, 613):
            raise Aviso("Az Instagram szünetet kér: túl sok kérés ment egymás után. Próbáld újra egy óra múlva.")
        raise Aviso(f"Az Instagram ezt válaszolta: {detalle}")
    except (urllib.error.URLError, TimeoutError) as e:
        raise Aviso(f"Nem tudtam kapcsolódni az Instagramhoz ({e}). Nézd meg az internetet, és próbáld újra.")


def cuenta():
    env = avisar.leer_env()
    if not env.get("INSTAGRAM_TOKEN") or not env.get("INSTAGRAM_ID"):
        raise Aviso("Az Instagramod még nincs bekötve. A következő lépés: python instagram/publicar.py --abrir-llave")
    return renovar(env)


def renovar(env, hoy=None):
    """A kulcs 60 napig érvényes. Ha már 30-nál kevesebb nap van hátra, magától megújul."""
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
        if quedan > 0:  # még jó: maradunk a mostaninál
            return env
        raise
    nuevos = {"INSTAGRAM_TOKEN": r["access_token"], "INSTAGRAM_VENCE": (hoy + timedelta(seconds=int(r.get("expires_in", 5184000)))).isoformat()}
    avisar.guardar_env(nuevos)
    return {**env, **nuevos}


def guardar_llave():
    print("Illeszd be ide a kulcsot, amit a Meta-alkalmazásod adott (az Instagram **Generate token** gombja), és nyomj Entert.")
    print("Beillesztés közben nem látszik: ez szándékos, a kulcs csak a tiéd.\n")
    llave = getpass.getpass("Instagram-kulcs: ").strip()
    if len(llave) < 50 or " " in llave:
        print("\nEz nem tűnik a teljes kulcsnak. Másold ki újra a másolás gombbal, és próbáld meg még egyszer.")
        return 1
    yo = llamar("GET", f"{VERSION}/me", llave, fields="user_id,username,account_type")
    yo = yo["data"][0] if isinstance(yo.get("data"), list) and yo["data"] else yo
    avisar.guardar_env({"INSTAGRAM_TOKEN": llave, "INSTAGRAM_ID": str(yo["user_id"]), "INSTAGRAM_USUARIO": yo.get("username", ""),
                        "INSTAGRAM_VENCE": (date.today() + timedelta(days=60)).isoformat()})
    print(f"\nKész! A @{yo.get('username', '?')} fiókod be van kötve.")
    print("Menj vissza a csevegéshez, és írd az asszisztensednek: „beillesztettem a kulcsot”.")
    return 0


def revisar():
    env = avisar.leer_env()
    if not env.get("INSTAGRAM_TOKEN"):
        print("⬜ Az Instagram-fiókod\n\nA következő lépés: python instagram/publicar.py --abrir-llave")
        return 1
    env = cuenta()
    yo = llamar("GET", f"{VERSION}/me", env["INSTAGRAM_TOKEN"], fields="username,account_type")
    yo = yo["data"][0] if isinstance(yo.get("data"), list) and yo["data"] else yo
    print(f"✅ Bekötve: @{yo.get('username', '?')}\n✅ A kulcs érvényes (minden közzétételnél magától megújul)")
    return 0


# ------------------------------------------------------------------ preparar
def medidas(foto):
    """Egy JPG szélessége és magassága, külön program nélkül."""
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
    raise Aviso(f"Nem tudtam kiolvasni a(z) {foto.name} méreteit. Mentsd el újra JPG-ként, és próbáld újra.")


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
    """Az Instagram legfeljebb 1440 széles JPG-t fogad: ilyenre alakítja, az eredetihez nem nyúl."""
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
        raise Aviso(f"Nem tudtam JPG-vé alakítani ezt: {origen.name}. Nyisd meg, mentsd el JPG-ként, és próbáld újra.")


def codigo_de(carpeta):
    """Megváltozik, ha egyetlen betű vagy fotó is változik: így az OK csak arra érvényes, amit láttál."""
    h = hashlib.sha256()
    for f in sorted(carpeta.iterdir()):
        if f.name[0].isdigit() or f.name in ("texto.txt", "pieza.json"):
            h.update(f.name.encode() + f.read_bytes())
    return h.hexdigest()[:6].upper()


def preparar(archivos, texto, con_ia=False, abrir=True):
    archivos = [Path(a) for a in archivos]
    for a in archivos:
        if not a.exists():
            raise Aviso(f"Nem találom ezt a fájlt: {a}.")
    if not archivos:
        raise Aviso("Mondd meg, melyik fotót vagy videót szeretnéd kitenni.")
    tipos = {"video" if a.suffix.lower() in VIDEOS else "foto" if a.suffix.lower() in FOTOS else a.suffix for a in archivos}
    if tipos - {"foto", "video"}:
        raise Aviso(f"Az Instagram fotót és MP4 vagy MOV videót fogad. Ez valami más: {', '.join(sorted(tipos - {'foto', 'video'}))}")
    if tipos == {"video"} and len(archivos) == 1:
        tipo = "reel"
    elif tipos == {"foto"}:
        tipo = "foto" if len(archivos) == 1 else "carrusel"
    else:
        raise Aviso("Ki tudok tenni egy fotót, egy fotós körhintát vagy egy reelt (egyetlen videót).")
    if len(archivos) > 20:
        raise Aviso("Egy körhintában legfeljebb 20 fotó lehet.")
    if len(texto) > 2200:
        raise Aviso(f"A szöveg {len(texto)} karakter, az Instagram legfeljebb 2200-at fogad. Rövidítsd egy kicsit.")
    if texto.count("#") > 30:
        raise Aviso("Az Instagram legfeljebb 30 hashtaget fogad. 3–5 jól megválasztott is elég.")
    carpeta = TRABAJOS / datetime.now().strftime("%Y-%m-%d-%H%M%S")
    carpeta.mkdir(parents=True)
    for n, a in enumerate(archivos, 1):
        if tipo == "reel":
            if a.stat().st_size > 300 * 1024 * 1024:
                raise Aviso("A videó nagyobb 300 MB-nál. Mentsd ki kisebb méretben, és próbáld újra.")
            shutil.copy2(a, carpeta / f"{n:02d}{a.suffix.lower()}")
            continue
        destino = carpeta / f"{n:02d}.jpg"
        a_jpg(a, destino)
        ancho, alto = medidas(destino)
        if not 0.79 <= ancho / alto <= 1.92:
            shutil.rmtree(carpeta, ignore_errors=True)
            raise Aviso(f"A(z) {a.name} túl {'magas' if ancho < alto else 'széles'} az Instagram-hírfolyamhoz. "
                        "Vágd méretre 1080 × 1350-re (álló) vagy 1080 × 1080-ra (négyzet), és próbáld újra.")
    (carpeta / "texto.txt").write_text(texto, encoding="utf-8")
    (carpeta / "pieza.json").write_text(json.dumps({"tipo": tipo, "con_ia": con_ia}), encoding="utf-8")
    codigo = codigo_de(carpeta)
    vista = carpeta / "vista-previa.html"
    vista.write_text(armar_vista(carpeta, tipo, texto, con_ia, codigo), encoding="utf-8")
    print(f"✅ Kész az előnézet: {vista}\n   Ez {'egy reel' if tipo == 'reel' else 'egy ' + str(len(archivos)) + ' fotós körhinta' if tipo == 'carrusel' else 'egy fotó'}."
          f"\n   Ennek a változatnak a kódja: {codigo}\n   Ha a felhasználó igent mond: python instagram/publicar.py publicar \"{carpeta}\" --ok {codigo}")
    if abrir:
        webbrowser.open(vista.as_uri())
    return carpeta, codigo


def armar_vista(carpeta, tipo, texto, con_ia, codigo):
    usuario = html.escape(avisar.leer_env().get("INSTAGRAM_USUARIO") or "a_fiokod")
    piezas = "".join(f'<video src="{f.name}" controls></video>' if f.suffix in VIDEOS else f'<img src="{f.name}" alt="">'
                     for f in sorted(carpeta.iterdir()) if f.name[0].isdigit())
    return (f'<!doctype html><html lang="hu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            "<title>Így fog kinézni a bejegyzésed</title><style>body{margin:0;background:#f6f4ef;color:#1f2328;font:20px/1.5 system-ui,'Segoe UI',Arial,sans-serif}"
            "main{max-width:520px;margin:0 auto;padding:28px 16px}h1{font-size:28px;margin:0 0 16px}.tarjeta{background:#fff;border:1px solid #e3dfd6;border-radius:16px;overflow:hidden}"
            ".cab,.txt{padding:14px 18px}.cab{font-weight:700}.fotos{display:flex;overflow-x:auto;scroll-snap-type:x mandatory}.fotos>*{flex:0 0 100%;width:100%;max-height:72vh;object-fit:contain;background:#111;scroll-snap-align:start}"
            ".txt{white-space:pre-wrap;overflow-wrap:anywhere;font-size:18px}.ia{color:#5b6470;font-size:16px}.pie{color:#5b6470;font-size:18px;margin-top:18px}</style></head><body><main>"
            f"<h1>Így fog kinézni a bejegyzésed</h1><div class='tarjeta'><div class='cab'>@{usuario}{'<div class=ia>MI-vel készült</div>' if con_ia else ''}</div>"
            f"<div class='fotos'>{piezas}</div><div class='txt'>{html.escape(texto)}</div></div>"
            f"<p class='pie'>{'Lapozz oldalra, hogy az összes fotót lásd. ' if tipo == 'carrusel' else ''}Ha tetszik, menj vissza a csevegéshez, és írd az asszisztensednek: „mehet”. "
            f"Ha valamit változtatnál, mondd el neki.<br>Változat: {codigo}</p></main></body></html>\n")


# ------------------------------------------------------------------ a fotó megosztása néhány percre
def servidor(carpeta):
    """Csak ennek a bejegyzésnek a fotóit osztja meg, egy véletlenszerű címen."""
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
    """A Cloudflare hivatalos kis programja, ami megnyitja az ideiglenes címet. Csak egyszer kell letölteni."""
    if shutil.which("cloudflared"):
        return shutil.which("cloudflared")
    nombre = "cloudflared.exe" if sys.platform == "win32" else "cloudflared"
    destino = PROGRAMAS / nombre
    if destino.exists():
        return str(destino)
    arm = platform.machine().lower() in ("arm64", "aarch64")
    archivo = {"win32": "cloudflared-windows-amd64.exe", "darwin": f"cloudflared-darwin-{'arm64' if arm else 'amd64'}.tgz"}.get(
        sys.platform, f"cloudflared-linux-{'arm64' if arm else 'amd64'}")
    print("Letöltöm a kis programot, ami megosztja a fotót (csak első alkalommal)...")
    PROGRAMAS.mkdir(exist_ok=True)
    bajado = PROGRAMAS / archivo
    try:
        urllib.request.urlretrieve(f"https://github.com/cloudflare/cloudflared/releases/latest/download/{archivo}", bajado)
    except (urllib.error.URLError, OSError) as e:
        raise Aviso(f"Nem tudtam letölteni a Cloudflare programját ({e}). Nézd meg az internetet, és próbáld újra.")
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

    def leer():  # a végéig olvas: különben a program megakad
        for linea in p.stderr:
            m = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", linea)
            if m and not hallada:
                hallada.append(m.group(0))
            if "Registered tunnel connection" in linea:
                lista.set()

    threading.Thread(target=leer, daemon=True).start()
    if not lista.wait(150) or not hallada:
        p.terminate()
        raise Aviso("Nem tudtam megnyitni az ideiglenes címet a fotóhoz. Próbáld újra egy perc múlva.")
    return p, hallada[0]


def esperar_direccion(url):
    time.sleep(6)  # frissen nyílt: ha túl korán keressük, a gép megjegyzi, hogy „nem létezik”
    for _ in range(20):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=15) as r:
                if r.status == 200:
                    return
        except (urllib.error.URLError, TimeoutError, OSError):
            pass
        time.sleep(2)
    raise Aviso("A fotó ideiglenes címe nem válaszolt. Próbáld újra egy perc múlva.")


# ------------------------------------------------------------------ publicar
def esperar_lista(pieza, llave):
    for _ in range(int(600 / max(ESPERA, 0.01)) if ESPERA else 50):
        r = llamar("GET", f"{VERSION}/{pieza}", llave, fields="status_code,status")
        if r.get("status_code") == "FINISHED":
            return
        if r.get("status_code") in ("ERROR", "EXPIRED"):
            raise Aviso(f"Az Instagram nem tudta beolvasni a fájlt: {r.get('status', 'nincs részlet')}")
        time.sleep(ESPERA)
    raise Aviso("Az Instagram még dolgozik a fájlon. Próbáld újra egy kicsit később.")


def mandar(carpeta, env, base):
    """Átadja az Instagramnak a fotót, a körhintát vagy a reelt. Még semmi nem kerül ki."""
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
        raise Aviso("Ebben a mappában nincs előkészített bejegyzés. Először: python instagram/publicar.py preparar ...")
    if (carpeta / "publicada.json").exists():
        raise Aviso("Ez a bejegyzés már kint van: " + json.loads((carpeta / "publicada.json").read_text(encoding="utf-8")).get("link", ""))
    if publicar_de_verdad and codigo != codigo_de(carpeta):
        raise Aviso("Ez a kód nem ehhez a változathoz tartozik: valami megváltozott az előnézet után. Nézd meg újra, és azt a kódot használd, amit mutat.")
    env = cuenta()
    s, secreto = servidor(carpeta)
    tunel = None
    try:
        primero = next(f for f in sorted(carpeta.iterdir()) if f.name[0].isdigit())
        for vuelta in (1, 2, 3):  # ha egy cím nem nyílik meg, megpróbálunk egy másikat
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
            print("✅ A próba sikerült: az Instagram mindent megkapott, és készen áll. Semmi nem került ki.")
            return 0
        publicado = llamar("POST", f"{VERSION}/{env['INSTAGRAM_ID']}/media_publish", env["INSTAGRAM_TOKEN"], creation_id=pieza)["id"]
        (carpeta / "publicada.json").write_text(json.dumps({"id": publicado}), encoding="utf-8")  # ez az első: nehogy kétszer kikerüljön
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
    print(f"🎉 Kint van! {link}")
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
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} instagram/publicar.py --llave", "Az Instagram-kulcs")
    if orden == "preparar":
        texto, archivos, i = "", [], 0
        while i < len(resto):
            if resto[i] == "--texto" and i + 1 < len(resto):
                ruta = Path(resto[i + 1])
                if not ruta.exists():
                    raise Aviso(f"Nem találom a szöveget: {ruta}")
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
            raise Aviso("Hiányzik az OK: nézd meg az előnézetet, és add hozzá a --ok-t a kóddal, amit mutat.")
        return subir(resto[0], codigo, orden == "publicar")
    print(__doc__)
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Aviso as a:
        print(a)
        sys.exit(1)
