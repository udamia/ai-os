"""Prüft eine Verkaufsseite vor dem Veröffentlichen. Es liest nur: Es ändert nichts.

Aufruf (auf dem Mac python3):
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

Es prüft (und sagt BESTANDEN oder DURCHGEFALLEN):
- Dass kein Vorlagenfeld {{feld}} und keine [Klammern] unausgefüllt geblieben sind.
- Dass keine Arbeitsnotizen übrig sind (TODO, OFFEN, «hier kommt», «zu bestätigen»).
- Dass jeder Knopf und jeder Link irgendwohin führt (kein leeres href="#").
- Dass der WhatsApp-Link die Form https://wa.me/<Nummer mit Ländervorwahl, nur Ziffern> hat.
- Dass es keine erfundenen Zähler, begrenzten Plätze oder Dringlichkeit gibt («nur noch 3», «letzte Plätze», «Angebot endet»).
- Dass es einen einzigen Knopftext gibt (derselbe Handlungsaufruf wiederholt, nicht fünf verschiedene).
- Dass <title> und <h1> da sind und nicht die der Vorlage.
- Mit --ficha: dass jeder Betrag auf der Seite im Geschäftsdatenblatt steht (Preise nur aus dem Datenblatt).
Es warnt (ohne zu stoppen): wenn es keinen Bereich mit häufigen Fragen gibt, wenn es mehr als 3 Kundenstimmen sind, wenn die Seite über 300 KB hat.
"""
import re
import sys
from pathlib import Path

try:  # Windows gibt in cp1252 aus und hängt bei Umlauten und Emojis: Wir erzwingen UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["quedan 3", "quedan solo", "últimos lugares", "ultimos lugares", "últimos cupos", "ultimos cupos", "oferta termina",
            "solo por hoy", "personas viendo", "personas comprando", "cuenta regresiva", "termina en",
            "only 3 left", "only a few left", "last spots", "last few spots", "offer ends", "today only",
            "people viewing", "people are viewing", "people buying", "countdown", "ends in",
            "nur noch 3", "nur noch wenige", "letzte plätze", "angebot endet", "nur heute", "personen sehen",
            "personen kaufen", "endet in", "läuft ab in"]
ANDAMIAJE = ["TODO", "PENDIENTE", "PENDING", "HUECO", "acá va", "aca va", "goes here", "a confirmar", "to confirm",
             "lorem ipsum", "[IMAGEN]", "[IMAGE]", "placeholder", "OFFEN:", "hier kommt", "zu bestätigen", "[BILD]", "Platzhalter"]


def montos(texto):
    patron = re.compile(r"(?:\$|USD|US\$|ARS|MXN|EUR|€|£|GBP|₹|INR|Rs\.?|CLP|COP|PEN|UYU)\s?\d[\d.,]*"
                        r"|\d[\d.,]*\s?(?:€|EUR|Euro|pesos|dólares|dolares|euros|dollars|rupees|pounds)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"Ich habe {args[0]} nicht gefunden")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"{len(campos)} Vorlagenfelder sind noch nicht ausgefüllt: " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append(f"Es sind noch [Klammern] im Text: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"Es gibt Arbeitstext, der nicht auf eine veröffentlichte Seite gehört: «{palabra}»")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("Es gibt HTML-Kommentare außer den Markierungen B1…B9: vor dem Veröffentlichen entfernen")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"{len(vacios)} Knöpfe oder Links ohne Ziel (leeres href oder #)")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("Es gibt keinen WhatsApp-Knopf (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"WhatsApp-Link falsch geschrieben: {h} (er muss so aussehen: https://wa.me/4915123456789, mit Ländervorwahl und nur Ziffern)")

    for frase in URGENCIA:
        if frase in visible.lower():
            frena.append(f"Erfundene Dringlichkeit oder Knappheit: «{frase}». Wenn es nicht echt und überprüfbar ist, raus damit")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"Es gibt {len(textos_boton)} verschiedene Knopftexte; besser nur einer (und seine Kurzform): {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("Ich habe keine Knöpfe mit class=\"boton\" gefunden")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("Der <title> fehlt oder es steht noch der aus der Vorlage da")
    if not h1:
        frena.append("Die <h1> fehlt (das Versprechen ganz oben)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = set(re.findall(r"\d[\d.,]*", en_ficha))
            for m in montos(visible):
                n = re.search(r"\d[\d.,]*", m).group(0)
                if n not in numeros_ficha:
                    frena.append(f"Der Betrag «{m}» steht nicht im Geschäftsdatenblatt: Preise kommen nur von dort")
        else:
            avisa.append(f"Ich habe das Datenblatt {ficha.name} nicht gefunden: Ich konnte die Preise nicht vergleichen")

    if ("Preguntas frecuentes" not in visible and "preguntas" not in visible.lower()
            and "questions" not in visible.lower() and "faq" not in visible.lower()
            and "fragen" not in visible.lower()):
        avisa.append("Es gibt keinen Bereich mit häufigen Fragen: Die 5 aus dem Datenblatt ersparen Ihnen wiederholte Nachrichten")
    if visible.count("“") > 3:
        avisa.append("Mehr als 3 Kundenstimmen: 3 gute reichen")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"Die Seite hat {peso:.0f} KB: Sie lädt auf dem Handy langsam; schwere Bilder entfernen")

    print(f"Geprüft: {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} KB · {len(botones)} Knöpfe")
    if frena:
        print("\nDURCHGEFALLEN. Vor dem Veröffentlichen korrigieren:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nLohnt einen Blick (stoppt Sie nicht):")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nBESTANDEN: keine leeren Felder, Knöpfe mit Ziel, WhatsApp richtig geschrieben und keine erfundene Dringlichkeit.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
