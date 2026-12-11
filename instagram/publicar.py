"""Publie sur votre Instagram une photo, un carrousel ou un reel, toujours après que vous avez vu le résultat. C'est votre assistant qui le lance.

Utilisation (sur Mac, tapez python3 au lieu de python) :
    python instagram/publicar.py --revisar                 dit si votre compte est connecté et quelle est la prochaine étape
    python instagram/publicar.py --abrir-llave             ouvre une fenêtre pour coller la clé (elle ne s'affiche pas quand vous la collez)
    python instagram/publicar.py preparar foto.jpg --texto texto.txt          prépare l'aperçu et vous l'ouvre
    python instagram/publicar.py preparar 1.jpg 2.jpg 3.jpg --texto texto.txt     un carrousel (de 2 à 20)
    python instagram/publicar.py preparar video.mp4 --texto texto.txt         un reel
    python instagram/publicar.py ensayar <dossier>         envoie tout à Instagram et s'arrête avant de publier
    python instagram/publicar.py publicar <dossier> --ok <code de l'aperçu>

Options de preparar : --ia si l'image ou la vidéo a été faite avec l'intelligence artificielle (Instagram l'indique).
La clé est dans votre .env, qui n'est pas envoyé sur GitHub. Ce programme ne la montre jamais.
Pour qu'Instagram reçoive la photo, votre ordinateur la partage à une adresse au hasard pendant ces quelques minutes, puis la ferme.
N'utilise que ce que Python contient déjà (et un petit programme gratuit de Cloudflare, qui se télécharge tout seul la première fois).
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

try:  # Windows affiche en cp1252 : on force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "telegram"))
import avisar  # noqa: E402  (lit et enregistre le .env)
import conectar  # noqa: E402  (ouvre la fenêtre pour coller la clé)

API = "https://graph.instagram.com"
VERSION = "v27.0"
TRABAJOS = RAIZ / "trabajos" / "instagram"
PROGRAMAS = Path.home() / ".mi-cerebro"
FOTOS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".heic", ".webp", ".tif", ".tiff"}
VIDEOS = {".mp4", ".mov"}
ESPERA = 5  # secondes entre deux vérifications


class Aviso(Exception):
    """Quelque chose que la personne peut résoudre : affiché tel quel, avec des mots simples."""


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
        detalle = error.get("error_user_msg") or error.get("message") or f"erreur {e.code}"
        if codigo == 190:
            raise Aviso("Votre clé Instagram a expiré ou a changé. Générez-en une autre dans votre application Meta et enregistrez-la avec : "
                        "python instagram/publicar.py --abrir-llave")
        if codigo in (10, 200):
            raise Aviso(f"Il manque une autorisation à la clé. Votre application Meta doit inclure les autorisations de publication. Instagram a dit : {detalle}")
        if codigo in (4, 9, 17, 32, 613):
            raise Aviso("Instagram demande une pause : il y a eu beaucoup de demandes à la suite. Réessayez dans une heure.")
        raise Aviso(f"Instagram a répondu : {detalle}")
    except (urllib.error.URLError, TimeoutError) as e:
        raise Aviso(f"Je n'ai pas pu me connecter à Instagram ({e}). Vérifiez la connexion et réessayez.")


def cuenta():
    env = avisar.leer_env()
    if not env.get("INSTAGRAM_TOKEN") or not env.get("INSTAGRAM_ID"):
        raise Aviso("Votre Instagram n'est pas encore connecté. La prochaine étape : python instagram/publicar.py --abrir-llave")
    return renovar(env)


def renovar(env, hoy=None):
    """La clé dure 60 jours. Quand il lui en reste moins de 30, elle se renouvelle toute seule."""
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
        if quedan > 0:  # elle marche encore : on continue avec celle qu'on a
            return env
        raise
    nuevos = {"INSTAGRAM_TOKEN": r["access_token"], "INSTAGRAM_VENCE": (hoy + timedelta(seconds=int(r.get("expires_in", 5184000)))).isoformat()}
    avisar.guardar_env(nuevos)
    return {**env, **nuevos}


def guardar_llave():
    print("Collez ici la clé que vous a donnée votre application Meta (le bouton « Generate token » d'Instagram) et appuyez sur Entrée.")
    print("Elle ne s'affiche pas quand vous la collez : c'est voulu, elle n'est qu'à vous.\n")
    llave = getpass.getpass("Clé Instagram : ").strip()
    if len(llave) < 50 or " " in llave:
        print("\nCela ne ressemble pas à la clé entière. Copiez-la à nouveau avec le bouton de copie et réessayez.")
        return 1
    yo = llamar("GET", f"{VERSION}/me", llave, fields="user_id,username,account_type")
    yo = yo["data"][0] if isinstance(yo.get("data"), list) and yo["data"] else yo
    avisar.guardar_env({"INSTAGRAM_TOKEN": llave, "INSTAGRAM_ID": str(yo["user_id"]), "INSTAGRAM_USUARIO": yo.get("username", ""),
                        "INSTAGRAM_VENCE": (date.today() + timedelta(days=60)).isoformat()})
    print(f"\nC'est fait ! Votre compte @{yo.get('username', '?')} est connecté.")
    print("Revenez à la conversation avec votre assistant et dites-lui : « j'ai collé la clé ».")
    return 0


def revisar():
    env = avisar.leer_env()
    if not env.get("INSTAGRAM_TOKEN"):
        print("⬜ Votre compte Instagram\n\nLa prochaine étape : python instagram/publicar.py --abrir-llave")
        return 1
    env = cuenta()
    yo = llamar("GET", f"{VERSION}/me", env["INSTAGRAM_TOKEN"], fields="username,account_type")
    yo = yo["data"][0] if isinstance(yo.get("data"), list) and yo["data"] else yo
    print(f"✅ Connecté : @{yo.get('username', '?')}\n✅ La clé est à jour (elle se renouvelle toute seule à chaque publication)")
    return 0


# ------------------------------------------------------------------ preparar
def medidas(foto):
    """Largeur et hauteur d'un JPG, sans programme supplémentaire."""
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
    raise Aviso(f"Je n'ai pas pu lire les dimensions de {foto.name}. Enregistrez-la de nouveau en JPG et réessayez.")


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
    """Instagram accepte les JPG jusqu'à 1440 de large : il la met ainsi, sans toucher à l'original."""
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
        raise Aviso(f"Je n'ai pas pu convertir {origen.name} en JPG. Ouvrez-la, enregistrez-la en JPG et réessayez.")


def codigo_de(carpeta):
    """Change si une lettre ou une photo change : ainsi, l'OK ne vaut que pour ce que vous avez vu."""
    h = hashlib.sha256()
    for f in sorted(carpeta.iterdir()):
        if f.name[0].isdigit() or f.name in ("texto.txt", "pieza.json"):
            h.update(f.name.encode() + f.read_bytes())
    return h.hexdigest()[:6].upper()


def preparar(archivos, texto, con_ia=False, abrir=True):
    archivos = [Path(a) for a in archivos]
    for a in archivos:
        if not a.exists():
            raise Aviso(f"Je ne trouve pas le fichier {a}.")
    if not archivos:
        raise Aviso("Dites-moi quelle photo ou quelle vidéo vous voulez publier.")
    tipos = {"video" if a.suffix.lower() in VIDEOS else "foto" if a.suffix.lower() in FOTOS else a.suffix for a in archivos}
    if tipos - {"foto", "video"}:
        raise Aviso(f"Instagram accepte les photos et les vidéos MP4 ou MOV. Ceci est autre chose : {', '.join(sorted(tipos - {'foto', 'video'}))}")
    if tipos == {"video"} and len(archivos) == 1:
        tipo = "reel"
    elif tipos == {"foto"}:
        tipo = "foto" if len(archivos) == 1 else "carrusel"
    else:
        raise Aviso("Je peux publier une photo, un carrousel de photos ou un reel (une seule vidéo).")
    if len(archivos) > 20:
        raise Aviso("Un carrousel contient jusqu'à 20 photos.")
    if len(texto) > 2200:
        raise Aviso(f"Le texte fait {len(texto)} caractères et Instagram en accepte jusqu'à 2 200. Raccourcissez-le un peu.")
    if texto.count("#") > 30:
        raise Aviso("Instagram accepte jusqu'à 30 hashtags. 3 à 5 bien choisis suffisent.")
    carpeta = TRABAJOS / datetime.now().strftime("%Y-%m-%d-%H%M%S")
    carpeta.mkdir(parents=True)
    for n, a in enumerate(archivos, 1):
        if tipo == "reel":
            if a.stat().st_size > 300 * 1024 * 1024:
                raise Aviso("La vidéo pèse plus de 300 Mo. Exportez-la en plus léger et réessayez.")
            shutil.copy2(a, carpeta / f"{n:02d}{a.suffix.lower()}")
            continue
        destino = carpeta / f"{n:02d}.jpg"
        a_jpg(a, destino)
        ancho, alto = medidas(destino)
        if not 0.79 <= ancho / alto <= 1.92:
            shutil.rmtree(carpeta, ignore_errors=True)
            raise Aviso(f"{a.name} est trop {'haute' if ancho < alto else 'large'} pour le fil d'Instagram. "
                        "Recadrez-la en 1080 × 1350 (verticale) ou en 1080 × 1080 (carrée) et réessayez.")
    (carpeta / "texto.txt").write_text(texto, encoding="utf-8")
    (carpeta / "pieza.json").write_text(json.dumps({"tipo": tipo, "con_ia": con_ia}), encoding="utf-8")
    codigo = codigo_de(carpeta)
    vista = carpeta / "vista-previa.html"
    vista.write_text(armar_vista(carpeta, tipo, texto, con_ia, codigo), encoding="utf-8")
    print(f"✅ Aperçu prêt : {vista}\n   C'est {'un reel' if tipo == 'reel' else 'un carrousel de ' + str(len(archivos)) + ' photos' if tipo == 'carrusel' else 'une photo'}."
          f"\n   Code de cette version : {codigo}\n   Quand la personne dit oui : python instagram/publicar.py publicar \"{carpeta}\" --ok {codigo}")
    if abrir:
        webbrowser.open(vista.as_uri())
    return carpeta, codigo


def armar_vista(carpeta, tipo, texto, con_ia, codigo):
    usuario = html.escape(avisar.leer_env().get("INSTAGRAM_USUARIO") or "votre_compte")
    piezas = "".join(f'<video src="{f.name}" controls></video>' if f.suffix in VIDEOS else f'<img src="{f.name}" alt="">'
                     for f in sorted(carpeta.iterdir()) if f.name[0].isdigit())
    return (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            "<title>Voici votre publication</title><style>body{margin:0;background:#f6f4ef;color:#1f2328;font:20px/1.5 system-ui,'Segoe UI',Arial,sans-serif}"
            "main{max-width:520px;margin:0 auto;padding:28px 16px}h1{font-size:28px;margin:0 0 16px}.tarjeta{background:#fff;border:1px solid #e3dfd6;border-radius:16px;overflow:hidden}"
            ".cab,.txt{padding:14px 18px}.cab{font-weight:700}.fotos{display:flex;overflow-x:auto;scroll-snap-type:x mandatory}.fotos>*{flex:0 0 100%;width:100%;max-height:72vh;object-fit:contain;background:#111;scroll-snap-align:start}"
            ".txt{white-space:pre-wrap;overflow-wrap:anywhere;font-size:18px}.ia{color:#5b6470;font-size:16px}.pie{color:#5b6470;font-size:18px;margin-top:18px}</style></head><body><main>"
            f"<h1>Voici votre publication</h1><div class='tarjeta'><div class='cab'>@{usuario}{'<div class=ia>Avec infos IA</div>' if con_ia else ''}</div>"
            f"<div class='fotos'>{piezas}</div><div class='txt'>{html.escape(texto)}</div></div>"
            f"<p class='pie'>{'Faites glisser pour voir toutes les photos. ' if tipo == 'carrusel' else ''}Si elle vous plaît, revenez à la conversation et dites à votre assistant : « publie-la ». "
            f"Si vous voulez changer quelque chose, dites-le-lui.<br>Version {codigo}</p></main></body></html>\n")


# ------------------------------------------------------------------ partager la photo quelques minutes
def servidor(carpeta):
    """Ne sert que les photos de cette publication, à une adresse au hasard."""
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
    """Le petit programme officiel de Cloudflare qui ouvre l'adresse temporaire. Il ne se télécharge qu'une fois."""
    if shutil.which("cloudflared"):
        return shutil.which("cloudflared")
    nombre = "cloudflared.exe" if sys.platform == "win32" else "cloudflared"
    destino = PROGRAMAS / nombre
    if destino.exists():
        return str(destino)
    arm = platform.machine().lower() in ("arm64", "aarch64")
    archivo = {"win32": "cloudflared-windows-amd64.exe", "darwin": f"cloudflared-darwin-{'arm64' if arm else 'amd64'}.tgz"}.get(
        sys.platform, f"cloudflared-linux-{'arm64' if arm else 'amd64'}")
    print("Je télécharge le petit programme qui partage la photo (seulement la première fois)...")
    PROGRAMAS.mkdir(exist_ok=True)
    bajado = PROGRAMAS / archivo
    try:
        urllib.request.urlretrieve(f"https://github.com/cloudflare/cloudflared/releases/latest/download/{archivo}", bajado)
    except (urllib.error.URLError, OSError) as e:
        raise Aviso(f"Je n'ai pas pu télécharger le programme de Cloudflare ({e}). Vérifiez la connexion et réessayez.")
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

    def leer():  # continue de lire jusqu'à la fin : sinon, le programme se bloque
        for linea in p.stderr:
            m = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", linea)
            if m and not hallada:
                hallada.append(m.group(0))
            if "Registered tunnel connection" in linea:
                lista.set()

    threading.Thread(target=leer, daemon=True).start()
    if not lista.wait(150) or not hallada:
        p.terminate()
        raise Aviso("Je n'ai pas pu ouvrir l'adresse temporaire pour la photo. Réessayez dans une minute.")
    return p, hallada[0]


def esperar_direccion(url):
    time.sleep(6)  # tout juste ouverte : si on la cherche trop tôt, l'ordinateur retient qu'elle « n'existe pas »
    for _ in range(20):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=15) as r:
                if r.status == 200:
                    return
        except (urllib.error.URLError, TimeoutError, OSError):
            pass
        time.sleep(2)
    raise Aviso("L'adresse temporaire de la photo n'a pas répondu. Réessayez dans une minute.")


# ------------------------------------------------------------------ publicar
def esperar_lista(pieza, llave):
    for _ in range(int(600 / max(ESPERA, 0.01)) if ESPERA else 50):
        r = llamar("GET", f"{VERSION}/{pieza}", llave, fields="status_code,status")
        if r.get("status_code") == "FINISHED":
            return
        if r.get("status_code") in ("ERROR", "EXPIRED"):
            raise Aviso(f"Instagram n'a pas pu lire le fichier : {r.get('status', 'sans précision')}")
        time.sleep(ESPERA)
    raise Aviso("Instagram traite encore le fichier. Réessayez dans un moment.")


def mandar(carpeta, env, base):
    """Donne à Instagram la photo, le carrousel ou le reel. Rien n'est encore publié."""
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
        raise Aviso("Ce dossier ne contient pas de publication préparée. D'abord : python instagram/publicar.py preparar ...")
    if (carpeta / "publicada.json").exists():
        raise Aviso("Cette publication est déjà sortie : " + json.loads((carpeta / "publicada.json").read_text(encoding="utf-8")).get("link", ""))
    if publicar_de_verdad and codigo != codigo_de(carpeta):
        raise Aviso("Le code n'est pas celui de cette version : quelque chose a changé après l'aperçu. Regardez-le de nouveau et utilisez le code affiché.")
    env = cuenta()
    s, secreto = servidor(carpeta)
    tunel = None
    try:
        primero = next(f for f in sorted(carpeta.iterdir()) if f.name[0].isdigit())
        for vuelta in (1, 2, 3):  # si une adresse ne s'ouvre pas, on en essaie une autre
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
            print("✅ Répétition terminée : Instagram a tout reçu et est prêt. Rien n'a été publié.")
            return 0
        publicado = llamar("POST", f"{VERSION}/{env['INSTAGRAM_ID']}/media_publish", env["INSTAGRAM_TOKEN"], creation_id=pieza)["id"]
        (carpeta / "publicada.json").write_text(json.dumps({"id": publicado}), encoding="utf-8")  # avant tout : pour que ça ne sorte pas deux fois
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
    print(f"🎉 C'est publié ! {link}")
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
        return conectar.abrir_ventana(f"{'python' if sys.platform == 'win32' else 'python3'} instagram/publicar.py --llave", "La clé Instagram")
    if orden == "preparar":
        texto, archivos, i = "", [], 0
        while i < len(resto):
            if resto[i] == "--texto" and i + 1 < len(resto):
                ruta = Path(resto[i + 1])
                if not ruta.exists():
                    raise Aviso(f"Je ne trouve pas le texte : {ruta}")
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
            raise Aviso("Il manque l'OK : regardez l'aperçu et ajoutez --ok avec le code affiché.")
        return subir(resto[0], codigo, orden == "publicar")
    print(__doc__)
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Aviso as a:
        print(a)
        sys.exit(1)
