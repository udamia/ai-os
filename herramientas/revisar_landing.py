"""Controlla una pagina di vendita prima di pubblicarla. Legge e basta: non cambia niente.

Uso (su Mac, python3):
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

Controlla (e dice OK o NON VA):
- Che non resti nessun campo {{campo}} del modello e nessuna [parentesi quadra] da compilare.
- Che non restino note di lavoro (TODO, DA FARE, «va qui», «da confermare»).
- Che ogni pulsante e ogni link porti da qualche parte (niente href="#" vuoti).
- Che il link di WhatsApp abbia la forma https://wa.me/<numero con prefisso internazionale, solo cifre>.
- Che non ci siano contatori inventati, posti limitati o urgenza («ne restano solo 3», «ultimi posti», «l'offerta termina»).
- Che ci sia un solo testo per i pulsanti (la stessa chiamata all'azione ripetuta, non cinque diverse).
- Che il <title> e l'<h1> esistano e non siano quelli del modello.
- Se si passa --ficha: che ogni importo scritto nella pagina compaia nella scheda dell'attività (prezzi solo dalla scheda).
Avvisa (senza fermarti): se manca la sezione delle domande frequenti, se ci sono più di 3 testimonianze, se la pagina supera i 300 KB.
"""
import re
import sys
from pathlib import Path

try:  # Windows stampa in cp1252 e si blocca su accenti ed emoji: forziamo UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["ne restano solo", "ne restano 3", "rimangono solo", "ultimi posti", "posti limitati", "l'offerta termina",
            "offerta termina", "solo per oggi", "solo oggi", "persone stanno guardando", "persone che stanno guardando",
            "persone stanno comprando", "conto alla rovescia", "termina tra", "scade tra",
            "quedan 3", "quedan solo", "últimos lugares", "oferta termina", "solo por hoy", "personas viendo",
            "only 3 left", "only a few left", "last spots", "offer ends", "today only", "people viewing", "countdown", "ends in"]
ANDAMIAJE = ["TODO", "DA FARE", "PENDIENTE", "PENDING", "HUECO", "va qui", "qui va", "da confermare", "goes here",
             "to confirm", "lorem ipsum", "[IMMAGINE]", "[IMAGEN]", "[IMAGE]", "segnaposto", "placeholder"]


def montos(texto):
    patron = re.compile(r"(?:€|EUR|\$|USD|US\$|£|GBP|CHF)\s?\d[\d.,]*"
                        r"|\d[\d.,]*\s?(?:€|EUR\b|euro\b|dollari|dollars|sterline|pounds|franchi)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda", "aiuto"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"Non ho trovato {args[0]}")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"Restano {len(campos)} campi del modello da compilare: " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append(f"Ci sono ancora [parentesi quadre] nel testo: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"C'è un testo di lavoro che non va in una pagina pubblicata: «{palabra}»")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("Ci sono commenti HTML oltre alle etichette B1…B9: toglili prima di pubblicare")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"{len(vacios)} pulsanti o link senza destinazione (href vuoto o #)")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("Manca il pulsante di WhatsApp (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"Link di WhatsApp scritto male: {h} (deve essere come https://wa.me/393331234567, con prefisso internazionale e solo cifre)")

    for frase in URGENCIA:
        if frase in visible.lower():
            frena.append(f"Urgenza o scarsità inventata: «{frase}». Se non è vera e verificabile, toglila (in Italia è anche pratica commerciale scorretta)")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"Ci sono {len(textos_boton)} testi diversi nei pulsanti; meglio uno solo (e la sua versione corta): {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("Non ho trovato pulsanti con class=\"boton\"")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("Manca il <title> o c'è ancora quello del modello")
    if not h1:
        frena.append("Manca l'<h1> (la promessa in alto)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = set(re.findall(r"\d[\d.,]*", en_ficha))
            for m in montos(visible):
                n = re.search(r"\d[\d.,]*", m).group(0)
                if n not in numeros_ficha:
                    frena.append(f"L'importo «{m}» non è nella scheda dell'attività: i prezzi vengono solo da lì")
        else:
            avisa.append(f"Non ho trovato la scheda {ficha.name}: non ho potuto confrontare i prezzi")

    if ("Domande frequenti" not in visible and "domande" not in visible.lower()
            and "faq" not in visible.lower()):
        avisa.append("Manca la sezione delle domande frequenti: le 5 della scheda ti risparmiano messaggi ripetuti")
    if visible.count("“") > 3:
        avisa.append("Più di 3 testimonianze: ne bastano 3 buone")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"La pagina pesa {peso:.0f} KB: sul telefono si carica lenta; togli le immagini pesanti")

    print(f"Ho controllato {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} KB · {len(botones)} pulsanti")
    if frena:
        print("\nNON VA. Da sistemare prima di pubblicare:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nDa guardare (non ti ferma):")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nOK: nessun campo vuoto, pulsanti con destinazione, WhatsApp scritto bene e niente urgenza inventata.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
