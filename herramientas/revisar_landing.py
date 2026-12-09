"""Bir satış sayfasını yayımlamadan önce kontrol eder. Yalnızca okur: hiçbir şeyi değiştirmez.

Kullanım (Mac'te python3):
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

Kontrol ettikleri (sonunda GEÇTİ ya da KALDI der):
- Doldurulmamış şablon {{alanı}} ya da [köşeli parantez] kalmaması.
- Çalışma notu kalmaması (TODO, YAPILACAK, “buraya gelecek”, “onaylanacak”).
- Her düğmenin ve linkin bir yere gitmesi (boş href="#" olmaması).
- WhatsApp linkinin https://wa.me/<ülke koduyla, yalnızca rakamlardan oluşan numara> biçiminde olması.
- Uydurma sayaç, sınırlı kontenjan ya da aciliyet olmaması (“sadece 3 kaldı”, “son kontenjanlar”, “kampanya bitiyor”).
- Tek bir düğme metni olması (aynı çağrı tekrar eder, beş farklı çağrı değil).
- <title> ve <h1> etiketlerinin var olması ve şablondakiyle aynı olmaması.
- --ficha verilirse: sayfada yazan her tutarın işletme kartında geçmesi (fiyatlar yalnızca karttan).
Uyarır (durdurmadan): sık sorulan sorular bölümü yoksa, 3'ten fazla müşteri yorumu varsa, sayfa 300 KB'ı geçiyorsa.
"""
import re
import sys
from pathlib import Path

try:  # Windows cp1252 ile yazdırır, özel harflerde ve emojilerde takılır: UTF-8'e zorluyoruz.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["quedan 3", "quedan solo", "últimos lugares", "ultimos lugares", "últimos cupos", "ultimos cupos", "oferta termina",
            "solo por hoy", "personas viendo", "personas comprando", "cuenta regresiva", "termina en",
            "only 3 left", "only a few left", "last spots", "last few spots", "offer ends", "today only",
            "people viewing", "people are viewing", "people buying", "countdown", "ends in",
            "sadece 3 kaldı", "son 3 kişi", "son kontenjan", "son yerler", "kampanya bitiyor", "teklif bitiyor",
            "sadece bugün", "yalnızca bugün", "kişi inceliyor", "kişi bakıyor", "kişi satın alıyor", "geri sayım", "sona eriyor"]
ANDAMIAJE = ["TODO", "PENDIENTE", "PENDING", "HUECO", "acá va", "aca va", "goes here", "a confirmar", "to confirm",
             "lorem ipsum", "[IMAGEN]", "[IMAGE]", "placeholder", "YAPILACAK", "buraya gelecek", "onaylanacak", "[GÖRSEL]"]


def montos(texto):
    patron = re.compile(r"(?:\$|USD|US\$|ARS|MXN|EUR|€|£|GBP|₹|INR|Rs\.?|CLP|COP|PEN|UYU|₺|TRY)\s?\d[\d.,]*"
                        r"|\d[\d.,]*\s?(?:pesos|dólares|dolares|euros|dollars|rupees|pounds|TL|₺|lira|avro|euro|dolar)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"{args[0]} bulunamadı")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"{len(campos)} şablon alanı hâlâ doldurulmamış: " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append(f"Metinde hâlâ [köşeli parantez] var: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"Yayımlanmış bir sayfaya ait olmayan bir çalışma metni var: “{palabra}”")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("B1…B9 etiketleri dışında HTML yorumları var: yayımlamadan önce silin")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"Hedefi olmayan {len(vacios)} düğme ya da link var (boş href ya da #)")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("WhatsApp düğmesi yok (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"WhatsApp linki yanlış yazılmış: {h} (https://wa.me/905321234567 gibi, ülke koduyla ve yalnızca rakamlarla olmalı)")

    for frase in URGENCIA:
        if frase in visible.lower():
            frena.append(f"Uydurma aciliyet ya da kıtlık: “{frase}”. Gerçek ve doğrulanabilir değilse çıkarın")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"{len(textos_boton)} farklı düğme metni var; tek bir tane (ve kısa hali) daha iyi: {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("class=\"boton\" olan düğme bulunamadı")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("<title> eksik ya da hâlâ şablondaki duruyor")
    if not h1:
        frena.append("<h1> eksik (en üstteki vaat)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = set(re.findall(r"\d[\d.,]*", en_ficha))
            for m in montos(visible):
                n = re.search(r"\d[\d.,]*", m).group(0)
                if n not in numeros_ficha:
                    frena.append(f"“{m}” tutarı işletme kartında yok: fiyatlar yalnızca oradan gelir")
        else:
            avisa.append(f"{ficha.name} kartı bulunamadı: fiyatları karşılaştıramadım")

    if ("Preguntas frecuentes" not in visible and "preguntas" not in visible.lower()
            and "questions" not in visible.lower() and "faq" not in visible.lower()
            and "sorular" not in visible.lower() and "SORULAR" not in visible):
        avisa.append("Sık sorulan sorular bölümü yok: karttaki 5 soru sizi tekrar eden mesajlardan kurtarır")
    if visible.count("“") > 3:
        avisa.append("3'ten fazla müşteri yorumu var: 3 iyi yorum yeter")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"Sayfa {peso:.0f} KB: telefonlarda yavaş açılır; ağır görselleri çıkarın")

    print(f"Kontrol edildi: {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} KB · {len(botones)} düğme")
    if frena:
        print("\nKALDI. Yayımlamadan önce düzeltin:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nBakmaya değer (durdurmaz):")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nGEÇTİ: boş alan yok, düğmelerin hedefi var, WhatsApp doğru yazılmış ve uydurma aciliyet yok.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
