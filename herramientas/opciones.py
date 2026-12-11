"""İkinci Beyninize ekleyebileceğiniz her şeyi gösterir; kullandıklarınızın yanında ✅ vardır.

Kullanım (Mac'te python yerine python3 yazın):
    python herramientas/opciones.py            kartlar, ekranda
    python herramientas/opciones.py --html     opciones.html dosyasını yeniden hazırlar (çift tıkla açılan)

Yalnızca her şeyin ayarlı olup olmadığına bakar. Anahtarları ya da müşteri bilgilerini asla göstermez.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Windows cp1252 ile yazar: UTF-8'i zorunlu kılıyoruz.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# emoji, ad, ne işe yarar, örnek, ne kadar sürer, seviye, ne yazılır
FICHAS = [
    ("🏠", "Satış sayfası", "Yaptıklarınız, fiyatlarınız ve WhatsApp'ınızı açan bir düğmeyle size ait bir sayfa.",
     "Biri bilgi ister: tek bir bağlantı gönderirsiniz.", "Bir öğleden sonra", "Kolay", "/configurar-pagina"),
    ("💬", "WhatsApp", "WhatsApp'ınız fiyatları, saatleri ve size hep sorulanları sizin sözlerinizle cevaplar.",
     "Gece ne kadar olduğunu sorarlar, cevap çoktan gitmiştir.", "Yarım saat ya da biraz fazlası", "Kolay", "/configurar-whatsapp"),
    ("📱", "Telegram", "Nerede olursanız olun, asistanınıza telefondan yazarsınız.",
     "Yoldayken: “Bana kimin borcu var?”.", "Yarım saat ya da biraz fazlası", "Orta", "/configurar-telegram"),
    ("📸", "Instagram", "Gönderiyi hazırlar, size gösterir ve evet dediğinizde yayınlar.",
     "Bugünkü işin fotoğrafı, metniyle birlikte, çoktan yayında.", "Yarım saat ya da biraz fazlası", "Orta", "/configurar-instagram"),
    ("⏰", "Hatırlatmalar", "Ödemeleri, telefon görüşmelerini ve son tarihleri size zamanında bildirir.",
     "“Ayın 10'unda kirayı ödemeyi hatırlat”.", "Birkaç dakika", "Kolay", "/configurar-recordatorios"),
    ("📧", "E-posta ve takvim", "E-postanıza ve takviminize bakar; her sabah neye cevap vereceğinizi ve kiminle görüşeceğinizi söyler.",
     "“Bugün saat 10'da Merve ile randevunuz ve cevaplanmamış bir e-postanız var”.", "Birkaç dakika", "Kolay", "/configurar-correo"),
    ("🤖", "Ajanlar", "Seçtiğiniz günde bir işi kendi başlarına yapar ve onaylamanız için hazır bırakırlar.",
     "Her pazartesi, kimsenin cevap vermediği tekliflerin listesi.", "Yarım saat ya da biraz fazlası", "Orta", "/configurar-agentes"),
    ("🧑‍💼", "Asistanlar", "Her konu için bir yardımcı: e-postalar, satış, resmî işler, haftanın menüsü, seyahatler.",
     "Bankadan gelen tuhaf bir mesajı gösterirsiniz, dolandırıcılık olup olmadığını anlamanıza yardım eder.", "Birkaç dakika", "Kolay", "/configurar-asistentes"),
    ("🤳", "Telefonunuz", "Asistanınızın bilgisayarda yaptıklarını Claude uygulamasından izlersiniz.",
     "Bir faturanın fotoğrafını gönderirsiniz, o da kaydeder.", "Birkaç dakika", "Kolay", "/configurar-celular"),
    ("💾", "Yedek kopya", "Klasörünüzü yalnızca size ait, özel bir yerde saklar.",
     "Bilgisayar değiştirirsiniz, asistanınız sizi tanımaya devam eder.", "Yarım saat ya da biraz fazlası", "Orta", "/configurar-copia"),
    ("📘", "Dijital ürün satmak", "Fikrinizden satıştaki bir kitaba ya da rehbere: içerik, kapak, sayfa ve lansman.",
     "Her gün anlattıklarınız, satılacak bir rehberde derli toplu.", "Birkaç öğleden sonra", "İleri", "/configurar-producto"),
    ("🔑", "Meta uygulaması", "WhatsApp'ınızı ve Instagram'ınızı asistanınıza bağlar. Bir kez kurarsınız, ikisinde de işe yarar.",
     "Bununla WhatsApp'ınız gece gündüz kendi kendine cevap verir.", "Bir öğleden sonra", "İleri", "/configurar-meta"),
    ("🖥️", "Uzman modu", "Aynı klasörünüz VS Code'da: birden çok işi aynı anda yürütmek için tek ekran.",
     "Bir teklif hazırlarken başka bir sekmede sayfanızı yazar.", "Yarım saat ya da biraz fazlası", "İleri", "/configurar-experto"),
]

# 4 adımı bitirir bitirmez çalışanlar: ne olduğu ve ne yazılacağı
LISTAS = [
    ("Bugün ne yapmam gerekiyor", "/manana"), ("Bir teklif", "/presupuesto-rapido"), ("Kasa ve tahsilat", "/profit-y-caja"),
    ("Haftanın planı", "/resumen-semanal"), ("Ay sonu kapanışı", "/cierre-del-mes"), ("Değerlendirmeler ve yorumlar", "/comentarios-y-dms"),
    ("Şikâyetler", "/reclamos-y-devoluciones"), ("Gönderiler", "/contenido-organico"), ("Bugünün işini kaydetmek", "/ordenar"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Bu anahtarların .env içinde bir değeri olup olmadığını söyler. Değer buradan dışarı çıkmaz."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """Çalışmaya başlamış kartların komutları."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("contexto/mis-opciones.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/mis-respuestas.md")
    if (RAIZ / "trabajos" / "landing" / "index.html").exists():
        marcadas.add("/configurar-pagina")
    if respuestas and "[işletmenin adı]" not in respuestas:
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
    print("İkinci Beyniniz: elinizin altındaki her şey\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ kullanıyorsunuz' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   Örneğin: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   Ayarlamak için şunu yazın: {comando}\n")
    print("Bunlar da kullanıma hazır:")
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
                      f'<p class="ej">Örneğin: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">Ayarlamak için şunu yazın:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="tr"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>İkinci Beyniniz · Seçenekler</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>İkinci Beyniniz</h1>\n"
              '<p class="guia">Bunların hepsi elinizin altında. Claude’u <b>mi-cerebro</b> klasörünüzde açın, '
              "kartta yazanı başındaki eğik çizgiyle birlikte kopyalayın; asistanınız bunu sizinle adım adım yapar.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">Kullanıma hazır</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">Bu listeyi sohbetten görmek için şunu yazın: <b>/ver-opciones</b></p>\n</main></body></html>\n')
    (RAIZ / "opciones.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("Hazır: opciones.html (çift tıkla açılır).")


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
