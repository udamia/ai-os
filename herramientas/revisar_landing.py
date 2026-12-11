"""Ellenőrzi az értékesítési oldalt, mielőtt kiteszed. Csak olvas: semmit nem módosít.

Használat (Macen python3):
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

Ezeket nézi meg (és kiírja: RENDBEN vagy NINCS RENDBEN):
- Hogy nem maradt kitöltetlen sablonmező {{mező}}, sem [szögletes zárójel].
- Hogy nem maradtak munkajegyzetek (TODO, DODĚLAT, „ide jön”, „ellenőrizni”).
- Hogy minden gomb és link vezet valahova (nincs üres href="#").
- Hogy a WhatsApp-link így néz ki: https://wa.me/<szám országkóddal, csak számjegyek>.
- Hogy nincsenek kitalált számlálók, korlátozott helyek vagy sürgetés („már csak 3 maradt”, „utolsó helyek”, „az ajánlat lejár”).
- Hogy a gombokon egyféle szöveg van (ugyanaz a felhívás ismételve, nem öt különböző).
- Hogy a <title> és a <h1> megvan, és nem ugyanaz, mint a sablonban.
- Ha megadod a --ficha részt: hogy minden összeg az oldalon szerepel a vállalkozásod adatlapján is (árak csak az adatlapról).
Figyelmeztet (de nem állít meg): ha hiányzik a gyakori kérdések rész, ha 3-nál több vélemény van, ha az oldal 300 KB-nál nagyobb.
"""
import re
import sys
from pathlib import Path

try:  # Windowson a kiírás elakadhat az ékezeteken és az emojikon: UTF-8-at kényszerítünk.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["zbývají poslední", "zbývají jen", "zbývá jen", "poslední místa", "posledních pár míst", "poslední kusy",
            "omezený počet míst", "nabídka končí", "akce končí", "jen dnes", "pouze dnes", "jen do půlnoci",
            "lidí se právě dívá", "lidí si to právě prohlíží", "lidí právě nakupuje", "odpočet", "končí za",
            "quedan 3", "quedan solo", "últimos lugares", "oferta termina", "solo por hoy", "personas viendo",
            "only 3 left", "only a few left", "last spots", "offer ends", "today only", "people viewing", "countdown", "ends in"]
ANDAMIAJE = ["TODO", "DODĚLAT", "DOPLNIT", "PENDIENTE", "PENDING", "HUECO", "sem přijde", "sem patří", "ověřit",
             "goes here", "to confirm", "lorem ipsum", "[OBRÁZEK]", "[IMAGEN]", "[IMAGE]", "zástupný text", "placeholder"]
# Szám akkor is, ha szóköz választja el az ezreseket, ahogy írni szokás: 1 490 vagy 12 000.
CISLO = r"\d(?:[\d.,]|[   ](?=\d{3}\b))*"


def bez_mezer(n):
    return re.sub(r"[   ]", "", n)


def montos(texto):
    patron = re.compile(r"(?:€|EUR|CZK|Kč|\$|USD|US\$)\s?" + CISLO +
                        r"|" + CISLO + r"\s?(?:Kč|CZK\b|,-|€|EUR\b|eur\b|korun|dolarů|dollars)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda", "napoveda", "nápověda"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"Nem találom ezt: {args[0]}")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"Kitöltetlen sablonmezők ({len(campos)}): " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append(f"A szövegben még vannak [szögletes zárójelek]: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"Munkaszöveg maradt benne, ami nem való a kész oldalra: „{palabra}”")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("A B1…B9 címkéken kívül más HTML-megjegyzések is vannak: kitétel előtt töröld őket")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"Gombok vagy linkek, amik sehova nem vezetnek (üres href vagy #): {len(vacios)}")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("Hiányzik a WhatsApp-gomb (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"Rosszul megadott WhatsApp-link: {h} (így kell kinéznie: https://wa.me/420601123456, országkóddal és csak számjegyekkel, magyar számnál 36-tal kezdve)")

    for frase in URGENCIA:
        if frase in visible.lower():
            frena.append(f"Kitalált sürgetés vagy hiány: „{frase}”. Ha nem igaz és nem ellenőrizhető, töröld (ez megtévesztő kereskedelmi gyakorlat is)")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"A gombokon {len(textos_boton)} különböző szöveg van; jobb egy (és annak rövid változata): {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("Nem találtam class=\"boton\" gombokat")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("Hiányzik a <title>, vagy még a sablonból maradt ott")
    if not h1:
        frena.append("Hiányzik a <h1> (a fő ígéret felül)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = {bez_mezer(n) for n in re.findall(CISLO, en_ficha)}
            for m in montos(visible):
                n = bez_mezer(re.search(CISLO, m).group(0))
                if n not in numeros_ficha:
                    frena.append(f"A(z) „{m}” összeg nincs rajta a vállalkozásod adatlapján: az árakat csak onnan vesszük")
        else:
            avisa.append(f"Nem találtam az adatlapot ({ficha.name}): az árakat nem tudtam összevetni")

    if ("Časté dotazy" not in visible and "dotaz" not in visible.lower()
            and "otázky" not in visible.lower() and "faq" not in visible.lower()):
        avisa.append("Hiányzik a gyakori kérdések rész: az adatlapon lévő 5 kérdés sok ismétlődő üzenettől megkímél")
    if visible.count("„") > 3:
        avisa.append("3-nál több vélemény van: 3 jó bőven elég")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"Az oldal {peso:.0f} KB: telefonon lassan tölt be; vedd ki a nagy képeket")

    print(f"Átnéztem: {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} KB · gombok: {len(botones)}")
    if frena:
        print("\nNINCS RENDBEN. Javítsd ki, mielőtt kiteszed:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nÉrdemes megnézni (nem állít meg):")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nRENDBEN: nincs üres mező, minden gomb vezet valahova, a WhatsApp-link jó, és nincs kitalált sürgetés.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
