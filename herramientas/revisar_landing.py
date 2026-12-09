"""Ελέγχει μια σελίδα πωλήσεων πριν τη δημοσιεύσετε. Μόνο διαβάζει: δεν αλλάζει τίποτα.

Χρήση (σε Mac, python3):
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

Ελέγχει (και λέει ΕΓΚΡΙΝΕΤΑΙ ή ΔΕΝ ΕΓΚΡΙΝΕΤΑΙ):
- Ότι δεν έμεινε κανένα πεδίο {{πεδίο}} του προτύπου και καμία [αγκύλη] χωρίς συμπλήρωση.
- Ότι δεν έμειναν σημειώσεις εργασίας (TODO, ΕΚΚΡΕΜΕΙ, «εδώ μπαίνει», «προς επιβεβαίωση»).
- Ότι κάθε κουμπί και κάθε σύνδεσμος οδηγεί κάπου (χωρίς κενά href="#").
- Ότι ο σύνδεσμος του WhatsApp έχει τη μορφή https://wa.me/<αριθμός με κωδικό χώρας, μόνο ψηφία>.
- Ότι δεν υπάρχουν επινοημένοι μετρητές, περιορισμένες θέσεις ή πίεση χρόνου («έμειναν μόνο 3», «τελευταίες θέσεις», «η προσφορά λήγει»).
- Ότι υπάρχει ένα μόνο κείμενο για τα κουμπιά (η ίδια πρόσκληση σε δράση επαναλαμβανόμενη, όχι πέντε διαφορετικές).
- Ότι το <title> και το <h1> υπάρχουν και δεν είναι αυτά του προτύπου.
- Αν δοθεί --ficha: ότι κάθε ποσό γραμμένο στη σελίδα εμφανίζεται στην καρτέλα της επιχείρησης (τιμές μόνο από την καρτέλα).
Προειδοποιεί (χωρίς να σας σταματά): αν λείπει η ενότητα με τις συχνές ερωτήσεις, αν υπάρχουν πάνω από 3 μαρτυρίες, αν η σελίδα ξεπερνά τα 300 KB.
"""
import re
import sys
import unicodedata
from pathlib import Path

try:  # Τα Windows τυπώνουν σε cp1252 και κολλάνε στα ελληνικά και στα emoji: επιβάλλουμε UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["έμειναν μόνο", "απομένουν μόνο", "μένουν μόνο", "μόνο 3 θέσεις", "τελευταίες θέσεις", "περιορισμένες θέσεις",
            "η προσφορά λήγει", "λήγει σε", "τελειώνει σε", "μόνο σήμερα", "μόνο για σήμερα", "άτομα βλέπουν",
            "άτομα αγοράζουν", "άτομα το βλέπουν", "αντίστροφη μέτρηση",
            "quedan 3", "quedan solo", "últimos lugares", "oferta termina", "solo por hoy", "personas viendo",
            "only 3 left", "only a few left", "last spots", "offer ends", "today only", "people viewing", "countdown", "ends in"]
ANDAMIAJE = ["TODO", "ΕΚΚΡΕΜΕΙ", "PENDIENTE", "PENDING", "HUECO", "εδώ μπαίνει", "μπαίνει εδώ", "προς επιβεβαίωση",
             "goes here", "to confirm", "lorem ipsum", "[ΕΙΚΟΝΑ]", "[IMAGEN]", "[IMAGE]", "placeholder"]


def sin_tonos(texto):
    """Πεζά και χωρίς τόνους, ώστε το «ΜΟΝΟ ΣΗΜΕΡΑ» να πιάνεται όπως το «μόνο σήμερα»."""
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(ch for ch in texto if not unicodedata.combining(ch)).replace("ς", "σ")


def montos(texto):
    patron = re.compile(r"(?:€|EUR|\$|USD|US\$|£|GBP)\s?\d[\d.,]*"
                        r"|\d[\d.,]*\s?(?:€|EUR\b|ευρώ|euro\b|δολάρια|dollars|λίρες|pounds)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda", "βοήθεια"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"Δεν βρήκα το {args[0]}")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    visible_llano = sin_tonos(visible)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"Έμειναν {len(campos)} πεδία του προτύπου χωρίς συμπλήρωση: " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append("Υπάρχουν ακόμη [αγκύλες] στο κείμενο: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if sin_tonos(palabra) in visible_llano:
            frena.append(f"Υπάρχει κείμενο εργασίας που δεν ταιριάζει σε δημοσιευμένη σελίδα: «{palabra}»")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("Υπάρχουν σχόλια HTML εκτός από τις ετικέτες B1…B9: αφαιρέστε τα πριν τη δημοσίευση")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"{len(vacios)} κουμπιά ή σύνδεσμοι χωρίς προορισμό (κενό href ή #)")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("Δεν υπάρχει κουμπί WhatsApp (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"Ο σύνδεσμος του WhatsApp είναι λάθος γραμμένος: {h} (πρέπει να είναι όπως https://wa.me/306912345678, με κωδικό χώρας και μόνο ψηφία)")

    for frase in URGENCIA:
        if sin_tonos(frase) in visible_llano:
            frena.append(f"Επινοημένη πίεση χρόνου ή έλλειψη: «{frase}». Αν δεν είναι αληθινό και επαληθεύσιμο, αφαιρέστε το")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"Υπάρχουν {len(textos_boton)} διαφορετικά κείμενα κουμπιών· καλύτερα ένα μόνο (και η σύντομη εκδοχή του): {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("Δεν βρήκα κουμπιά με class=\"boton\"")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("Λείπει το <title> ή είναι ακόμη αυτό του προτύπου")
    if not h1:
        frena.append("Λείπει το <h1> (η υπόσχεση στην κορυφή)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = set(re.findall(r"\d[\d.,]*", en_ficha))
            for m in montos(visible):
                n = re.search(r"\d[\d.,]*", m).group(0)
                if n not in numeros_ficha:
                    frena.append(f"Το ποσό «{m}» δεν είναι στην καρτέλα της επιχείρησης: οι τιμές βγαίνουν μόνο από εκεί")
        else:
            avisa.append(f"Δεν βρήκα την καρτέλα {ficha.name}: δεν μπόρεσα να συγκρίνω τις τιμές")

    if ("συχνεσ ερωτησεισ" not in visible_llano and "ερωτησεισ" not in visible_llano
            and "questions" not in visible_llano and "faq" not in visible_llano):
        avisa.append("Δεν υπάρχει ενότητα με συχνές ερωτήσεις: οι 5 της καρτέλας σάς γλιτώνουν επαναλαμβανόμενα μηνύματα")
    if html.count('class="testimonio"') > 3 or visible.count("“") > 3:
        avisa.append("Πάνω από 3 μαρτυρίες: 3 καλές αρκούν")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"Η σελίδα ζυγίζει {peso:.0f} KB: φορτώνει αργά στα κινητά· αφαιρέστε βαριές εικόνες")

    print(f"Έλεγξα το {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} KB · {len(botones)} κουμπιά")
    if frena:
        print("\nΔΕΝ ΕΓΚΡΙΝΕΤΑΙ. Διορθώστε πριν τη δημοσίευση:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nΑξίζει μια ματιά (δεν σας σταματά):")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nΕΓΚΡΙΝΕΤΑΙ: κανένα κενό πεδίο, κουμπιά με προορισμό, σωστό WhatsApp και καμία επινοημένη πίεση χρόνου.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
