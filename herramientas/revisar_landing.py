"""Zkontroluje prodejní stránku před zveřejněním. Jen čte: nic nemění.

Použití (na Macu python3):
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

Kontroluje (a napíše PROŠLO nebo NEPROŠLO):
- Že nezůstalo žádné nevyplněné pole šablony {{pole}} ani žádná [hranatá závorka].
- Že nezůstaly pracovní poznámky (TODO, DODĚLAT, „sem přijde“, „ověřit“).
- Že každé tlačítko a odkaz někam vede (žádné prázdné href="#").
- Že odkaz na WhatsApp má tvar https://wa.me/<číslo s předvolbou země, jen číslice>.
- Že tam nejsou vymyšlená počítadla, omezená místa ani naléhavost („zbývají poslední 3“, „poslední místa“, „nabídka končí“).
- Že je na tlačítkách jeden text (stejná výzva k akci opakovaná, ne pět různých).
- Že <title> a <h1> existují a nejsou stejné jako v šabloně.
- Když zadáte --ficha: že každá částka napsaná na stránce je i na kartě firmy (ceny jen z karty).
Upozorní (aniž by vás zastavil): když chybí sekce s častými dotazy, když jsou tam víc než 3 reference, když má stránka přes 300 KB.
"""
import re
import sys
from pathlib import Path

try:  # Windows tiskne v cp1250/cp1252 a zasekne se na háčcích, čárkách a emoji: vynutíme UTF-8.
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
# Číslo i s mezerami mezi tisíci, jak se píše česky: 1 490 nebo 12 000.
CISLO = r"\d(?:[\d.,]|[   ](?=\d{3}\b))*"


def bez_mezer(n):
    return re.sub(r"[   ]", "", n)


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
        print(f"Nenašel jsem {args[0]}")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"Nevyplněná pole šablony ({len(campos)}): " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append(f"V textu jsou ještě [hranaté závorky]: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"Je tam pracovní text, který na zveřejněnou stránku nepatří: „{palabra}“")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("Kromě štítků B1…B9 jsou tam i jiné komentáře HTML: před zveřejněním je smažte")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"Tlačítka nebo odkazy bez cíle (prázdné href nebo #): {len(vacios)}")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("Chybí tlačítko WhatsApp (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"Špatně napsaný odkaz na WhatsApp: {h} (musí vypadat jako https://wa.me/420601123456, s předvolbou země a jen číslicemi)")

    for frase in URGENCIA:
        if frase in visible.lower():
            frena.append(f"Vymyšlená naléhavost nebo nedostatek: „{frase}“. Pokud to není pravda a nedá se to ověřit, smažte to (je to i klamavá obchodní praktika)")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"Na tlačítkách je {len(textos_boton)} různých textů; lepší je jeden (a jeho krátká verze): {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("Nenašel jsem tlačítka s class=\"boton\"")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("Chybí <title>, nebo je tam pořád ten ze šablony")
    if not h1:
        frena.append("Chybí <h1> (slib nahoře)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = {bez_mezer(n) for n in re.findall(CISLO, en_ficha)}
            for m in montos(visible):
                n = bez_mezer(re.search(CISLO, m).group(0))
                if n not in numeros_ficha:
                    frena.append(f"Částka „{m}“ není na kartě firmy: ceny se berou jen odtamtud")
        else:
            avisa.append(f"Nenašel jsem kartu {ficha.name}: ceny jsem nemohl porovnat")

    if ("Časté dotazy" not in visible and "dotaz" not in visible.lower()
            and "otázky" not in visible.lower() and "faq" not in visible.lower()):
        avisa.append("Chybí sekce s častými dotazy: těch 5 z karty vám ušetří opakované zprávy")
    if visible.count("„") > 3:
        avisa.append("Víc než 3 reference: stačí 3 dobré")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"Stránka má {peso:.0f} KB: na mobilu se načítá pomalu; odstraňte těžké obrázky")

    print(f"Zkontroloval jsem {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} KB · tlačítek: {len(botones)}")
    if frena:
        print("\nNEPROŠLO. Opravte před zveřejněním:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nStojí za pohled (nezastavuje vás):")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nPROŠLO: žádná prázdná pole, tlačítka s cílem, WhatsApp napsaný správně a žádná vymyšlená naléhavost.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
