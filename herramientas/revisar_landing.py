"""Checks a sales page before publishing it. It only reads: it changes nothing.

Usage (on Mac, python3):
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

It checks (and says PASS or FAIL):
- That no template {{field}} and no [brackets] are left unfilled.
- That no work notes are left (TODO, PENDING, «goes here», «to confirm»).
- That every button and link leads somewhere (no empty href="#").
- That the WhatsApp link has the form https://wa.me/<number with country code, digits only>.
- That there are no made-up counters, limited spots or urgency («only 3 left», «last spots», «offer ends»).
- That there is a single button text (the same call to action repeated, not five different ones).
- That the <title> and the <h1> exist and are not the same as the template.
- If --ficha is given: that every amount written on the page appears in the business sheet (prices only from the sheet).
It warns (without stopping): if there is no frequent questions section, if there are more than 3 testimonials, if the page is over 300 KB.
"""
import re
import sys
from pathlib import Path

try:  # Windows prints in cp1252 and gets stuck on odd accents and emojis: we force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["quedan 3", "quedan solo", "últimos lugares", "ultimos lugares", "últimos cupos", "ultimos cupos", "oferta termina",
            "solo por hoy", "personas viendo", "personas comprando", "cuenta regresiva", "termina en",
            "only 3 left", "only a few left", "last spots", "last few spots", "offer ends", "today only",
            "people viewing", "people are viewing", "people buying", "countdown", "ends in"]
ANDAMIAJE = ["TODO", "PENDIENTE", "PENDING", "HUECO", "acá va", "aca va", "goes here", "a confirmar", "to confirm",
             "lorem ipsum", "[IMAGEN]", "[IMAGE]", "placeholder"]


def montos(texto):
    patron = re.compile(r"(?:\$|USD|US\$|ARS|MXN|EUR|€|£|GBP|₹|INR|Rs\.?|CLP|COP|PEN|UYU)\s?\d[\d.,]*"
                        r"|\d[\d.,]*\s?(?:pesos|dólares|dolares|euros|dollars|rupees|pounds)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"I didn't find {args[0]}")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"{len(campos)} template fields are still unfilled: " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append(f"There are still [brackets] in the text: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"There is work text that doesn't belong on a published page: «{palabra}»")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("There are HTML comments besides the B1…B9 labels: remove them before publishing")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"{len(vacios)} buttons or links with no destination (empty href or #)")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("There is no WhatsApp button (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"WhatsApp link written wrong: {h} (it must be like https://wa.me/15551234567 with country code and digits only)")

    for frase in URGENCIA:
        if frase in visible.lower():
            frena.append(f"Made-up urgency or scarcity: «{frase}». If it is not real and verifiable, take it out")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"There are {len(textos_boton)} different button texts; better to have just one (and its short version): {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("I didn't find buttons with class=\"boton\"")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("The <title> is missing or the template's one is still there")
    if not h1:
        frena.append("The <h1> is missing (the promise at the top)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = set(re.findall(r"\d[\d.,]*", en_ficha))
            for m in montos(visible):
                n = re.search(r"\d[\d.,]*", m).group(0)
                if n not in numeros_ficha:
                    frena.append(f"The amount «{m}» is not in the business sheet: prices come only from there")
        else:
            avisa.append(f"I didn't find the sheet {ficha.name}: I couldn't compare the prices")

    if ("Preguntas frecuentes" not in visible and "preguntas" not in visible.lower()
            and "questions" not in visible.lower() and "faq" not in visible.lower()):
        avisa.append("There is no frequent questions section: the 5 from the sheet save you repeated messages")
    if visible.count("“") > 3:
        avisa.append("More than 3 testimonials: 3 good ones are enough")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"The page weighs {peso:.0f} KB: it loads slowly on phones; remove heavy images")

    print(f"I checked {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} KB · {len(botones)} buttons")
    if frena:
        print("\nFAIL. Fix before publishing:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nWorth a look (does not stop you):")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nPASS: no empty fields, buttons with a destination, WhatsApp written correctly and no made-up urgency.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
