"""Megmutatja, mi mindennel bővítheted az AI Második Agyadat, és ✅ jelet tesz arra, amit már használsz.

Használat (Macen python helyett python3-at írj):
    python herramientas/opciones.py            a kártyák, a képernyőn
    python herramientas/opciones.py --html     újra elkészíti az opciones.html fájlt (ezt dupla kattintással nyitod meg)

Csak azt nézi meg, hogy az egyes dolgok be vannak-e állítva. Kulcsokat és ügyféladatokat soha nem mutat.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Windowson a kiírás cp1252-ben megy: UTF-8-ra állítjuk.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# emoji, név, mire jó, példa, mennyi idő, szint, amit be kell írni
FICHAS = [
    ("🏠", "Értékesítési oldal", "Egy saját oldal arról, mivel foglalkozol, az áraiddal és egy gombbal, ami megnyitja a WhatsAppodat.",
     "Valaki érdeklődik: elég egyetlen linket elküldened neki.", "Egy délután", "Könnyű", "/configurar-pagina"),
    ("💬", "WhatsApp", "A WhatsAppod a saját szavaiddal válaszol az árakra, a nyitvatartásra és arra, amit mindig kérdeznek.",
     "Este megkérdezik, mennyibe kerül, és a válasz már el is ment.", "Egy kis idő", "Könnyű", "/configurar-whatsapp"),
    ("📱", "Telegram", "A telefonodról írhatsz az asszisztensednek, bárhol is vagy.",
     "Útközben: „ki tartozik nekem?”", "Egy kis idő", "Közepes", "/configurar-telegram"),
    ("📸", "Instagram", "Elkészíti a bejegyzést, megmutatja neked, és ha rábólintasz, fel is teszi.",
     "A mai munka fotója a szöveggel együtt, már kint is van.", "Egy kis idő", "Közepes", "/configurar-instagram"),
    ("⏰", "Emlékeztetők", "Időben szól a fizetésekről, a hívásokról és a határidőkről.",
     "„Emlékeztess 10-én a bérleti díjra.”", "Pár perc", "Könnyű", "/configurar-recordatorios"),
    ("📧", "E-mail és naptár", "Átnézi a leveleidet és a naptáradat, és minden reggel megmondja, kinek kell válaszolni és kivel találkozol.",
     "„Ma 10-kor jön Kovács Mária, és van egy megválaszolatlan e-mailed.”", "Pár perc", "Könnyű", "/configurar-correo"),
    ("🤖", "Ügynökök", "Maguktól elvégeznek egy feladatot a kiválasztott napon, és jóváhagyásra előkészítve hagyják neked a munkát.",
     "Minden hétfőn a lista azokról az árajánlatokról, amelyekre senki nem válaszolt.", "Egy kis idő", "Közepes", "/configurar-agentes"),
    ("🧑‍💼", "Asszisztensek", "Minden témára egy segítő: levelek, eladás, ügyintézés, heti menü, utazás.",
     "Továbbítod neki a bank furcsa üzenetét, és segít eldönteni, nem csalás-e.", "Pár perc", "Könnyű", "/configurar-asistentes"),
    ("🤳", "A telefonod", "A Claude alkalmazásból követheted, mit csinál az asszisztensed a számítógépen.",
     "Elküldöd neki egy számla fotóját, és rögzíti.", "Pár perc", "Könnyű", "/configurar-celular"),
    ("💾", "Biztonsági mentés", "A mappádat egy privát helyre menti, ami csak a tiéd.",
     "Gépet cserélsz, és az asszisztensed továbbra is ismer.", "Egy kis idő", "Közepes", "/configurar-copia"),
    ("📘", "Digitális termék eladása", "Az ötletedtől az eladható könyvig vagy útmutatóig: tartalom, borító, oldal és indulás.",
     "Amit nap mint nap elmagyarázol, rendezett, eladható útmutatóba szedve.", "Több délután", "Haladó", "/configurar-producto"),
    ("🔑", "Meta-alkalmazás", "Összeköti a WhatsAppodat és az Instagramodat az asszisztenseddel. Egyszer kell elkészíteni, és mindkettőhöz jó.",
     "Ezzel a WhatsAppod magától válaszol, éjjel-nappal.", "Egy délután", "Haladó", "/configurar-meta"),
    ("🖥️", "Szakértő mód", "Ugyanaz a mappád a VS Code-ban: egy képernyő, ahol egyszerre több munkát is vihetsz.",
     "Amíg egy árajánlatot készít, egy másik fülön az oldaladat írja.", "Egy kis idő", "Haladó", "/configurar-experto"),
]

# Ami a 4 lépés után rögtön működik: mi az, és mit kell beírni
LISTAS = [
    ("Mi a dolgom ma", "/manana"), ("Egy árajánlat", "/presupuesto-rapido"), ("Kassza és beérkező fizetések", "/profit-y-caja"),
    ("A heti terv", "/resumen-semanal"), ("A hónap lezárása", "/cierre-del-mes"), ("Vélemények és hozzászólások", "/comentarios-y-dms"),
    ("Panaszok", "/reclamos-y-devoluciones"), ("Bejegyzések", "/contenido-organico"), ("A mai nap elmentése", "/ordenar"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Megmondja, hogy ezeknek a kulcsoknak van-e értéke a .env fájlban. Maga az érték innen nem kerül ki."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """Azoknak a kártyáknak a parancsai, amelyek már működnek."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("contexto/mis-opciones.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/mis-respuestas.md")
    if (RAIZ / "trabajos" / "landing" / "index.html").exists():
        marcadas.add("/configurar-pagina")
    if respuestas and "[cégnév]" not in respuestas:
        marcadas.add("/configurar-whatsapp")
    if telegram_listo():
        marcadas.add("/configurar-telegram")
    if tiene_en_env("INSTAGRAM_TOKEN"):
        marcadas.add("/configurar-instagram")
    if (RAIZ / "clientes-privado" / "recordatorios.csv").exists():
        marcadas.add("/configurar-recordatorios")
    return marcadas


def en_pantalla():
    ya = usadas()
    print("AI Második Agyad: minden, ami a kezed ügyében van\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ már használod' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   Például: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   A beállításhoz írd be: {comando}\n")
    print("Ezek pedig már használatra készek:")
    for que, comando in LISTAS:
        print(f"   {que}: {comando}")


ESTILO = """
:root{--fondo:#f6f4ef;--ficha:#fff;--tinta:#1f2328;--suave:#5b6470;--linea:#e3dfd6;--verde:#0f7a5a;--verdef:#e4f3ed}
*{box-sizing:border-box}body{margin:0;background:var(--fondo);color:var(--tinta);font:20px/1.5 "Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif}
main{max-width:1180px;margin:0 auto;padding:40px 20px 60px}h1{font-size:38px;line-height:1.15;margin:0 0 10px}
.guia{font-size:22px;color:var(--suave);margin:0 0 30px;max-width:44em}
.fichas{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr))}
.ficha{background:var(--ficha);border:1px solid var(--linea);border-radius:18px;padding:24px;display:flex;flex-direction:column}
.ficha h2{font-size:26px;line-height:1.2;margin:0 0 10px}.ficha h2 span{margin-right:8px}.ficha p{margin:0 0 12px}
.ej{color:var(--suave);font-size:18px}.datos{margin-top:auto!important;color:var(--suave);font-size:17px}
.escribi{background:var(--verdef);border-radius:12px;padding:12px 16px;margin:0!important;font-size:17px}
.escribi b{display:block;color:var(--verde);font-size:21px;overflow-wrap:anywhere}
h2.sub{font-size:28px;margin:44px 0 16px}.listas{display:grid;gap:12px 20px;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));margin:0;padding:0;list-style:none}
.listas li{background:var(--ficha);border:1px solid var(--linea);border-radius:12px;padding:12px 18px}.listas b{display:block;color:var(--verde)}.pie{margin-top:32px;color:var(--suave)}
"""


def armar_html():
    partes = []
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        e = html.escape
        partes.append(f'<section class="ficha"><h2><span>{emoji}</span>{e(nombre)}</h2><p>{e(para_que)}</p>'
                      f'<p class="ej">Például: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">A beállításhoz írd be:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="hu"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>AI Második Agyad · Lehetőségek</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>AI Második Agyad</h1>\n"
              '<p class="guia">Mindez a rendelkezésedre áll. Nyisd meg a Claude-ot a <b>mi-cerebro</b> mappádban, '
              "másold be, ami a kártyán áll, az elején a perjellel együtt, és az asszisztensed lépésről lépésre végigcsinálja veled.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">Már használatra kész</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">Ha a csevegőből szeretnéd látni ezt a listát, írd be: <b>/ver-opciones</b></p>\n</main></body></html>\n')
    (RAIZ / "opciones.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("Kész: opciones.html (dupla kattintással megnyílik).")


def main(args):
    if any(a in ("--help", "-h", "--ayuda") for a in args):
        print(__doc__)
    elif "--html" in args:
        armar_html()
    else:
        en_pantalla()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
