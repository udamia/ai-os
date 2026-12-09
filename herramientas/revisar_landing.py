"""Vérifie une page de vente avant de la publier. Il ne fait que lire : il ne modifie rien.

Utilisation (sur Mac, python3) :
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

Il vérifie (et répond VALIDÉ ou REFUSÉ) :
- Qu'il ne reste aucun {{champ}} du modèle ni aucun [crochet] non rempli.
- Qu'il ne reste pas de notes de travail (TODO, PENDING, « à compléter », « à confirmer »).
- Que chaque bouton et chaque lien mène quelque part (pas de href="#" vide).
- Que le lien WhatsApp a la forme https://wa.me/<numéro avec indicatif du pays, chiffres seulement>.
- Qu'il n'y a pas de compteurs inventés, de places limitées ni d'urgence (« plus que 3 », « dernières places », « l'offre se termine »).
- Qu'il y a un seul texte de bouton (le même appel à l'action répété, pas cinq différents).
- Que le <title> et le <h1> existent et ne sont pas ceux du modèle.
- Avec --ficha : que chaque montant écrit sur la page figure dans la fiche de l'activité (les prix ne viennent que de la fiche).
Il avertit (sans bloquer) : s'il n'y a pas de questions fréquentes, s'il y a plus de 3 témoignages, si la page dépasse 300 Ko.
"""
import re
import sys
from pathlib import Path

try:  # Windows affiche en cp1252 et bloque sur certains accents et émojis : on force l'UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["quedan 3", "quedan solo", "últimos lugares", "ultimos lugares", "últimos cupos", "ultimos cupos", "oferta termina",
            "solo por hoy", "personas viendo", "personas comprando", "cuenta regresiva", "termina en",
            "only 3 left", "only a few left", "last spots", "last few spots", "offer ends", "today only",
            "people viewing", "people are viewing", "people buying", "countdown", "ends in",
            "plus que 3", "il ne reste que", "il reste seulement", "dernières places", "dernieres places",
            "l'offre se termine", "l’offre se termine", "offre limitée", "aujourd'hui seulement", "aujourd’hui seulement",
            "uniquement aujourd'hui", "uniquement aujourd’hui", "personnes regardent", "personnes consultent",
            "personnes achètent", "compte à rebours", "se termine dans", "fin de l'offre dans", "fin de l’offre dans"]
ANDAMIAJE = ["TODO", "PENDIENTE", "PENDING", "HUECO", "acá va", "aca va", "goes here", "a confirmar", "to confirm",
             "à compléter", "à confirmer", "texte ici", "lorem ipsum", "[IMAGEN]", "[IMAGE]", "placeholder"]


def montos(texto):
    patron = re.compile(r"(?:\$|USD|US\$|ARS|MXN|EUR|€|£|GBP|CHF|₹|INR|Rs\.?|CLP|COP|PEN|UYU)\s?\d[\d.,]*"
                        r"|\d[\d.,]*\s?(?:€|EUR\b|euros?|CHF|pesos|dólares|dolares|dollars|rupees|pounds)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda", "aide"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"Je n'ai pas trouvé {args[0]}")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"{len(campos)} champs du modèle ne sont pas encore remplis : " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append("Il reste des [crochets] dans le texte : " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"Il y a un texte de travail qui n'a rien à faire sur une page publiée : « {palabra} »")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("Il y a des commentaires HTML en plus des repères B1…B9 : retirez-les avant de publier")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"{len(vacios)} boutons ou liens sans destination (href vide ou #)")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("Il n'y a pas de bouton WhatsApp (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"Lien WhatsApp mal écrit : {h} (il doit ressembler à https://wa.me/33612345678, avec l'indicatif du pays et seulement des chiffres)")

    for frase in URGENCIA:
        if frase in visible.lower():
            frena.append(f"Urgence ou rareté inventée : « {frase} ». Si ce n'est pas réel et vérifiable, retirez-le")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"Il y a {len(textos_boton)} textes de bouton différents ; mieux vaut un seul (et sa version courte) : {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("Je n'ai pas trouvé de boutons avec class=\"boton\"")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("Il manque le <title> ou c'est encore celui du modèle")
    if not h1:
        frena.append("Il manque le <h1> (la promesse en haut de page)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = set(re.findall(r"\d[\d.,]*", en_ficha))
            for m in montos(visible):
                n = re.search(r"\d[\d.,]*", m).group(0)
                if n not in numeros_ficha:
                    frena.append(f"Le montant « {m} » n'est pas dans la fiche de l'activité : les prix ne viennent que de là")
        else:
            avisa.append(f"Je n'ai pas trouvé la fiche {ficha.name} : je n'ai pas pu comparer les prix")

    if ("Preguntas frecuentes" not in visible and "preguntas" not in visible.lower()
            and "questions" not in visible.lower() and "faq" not in visible.lower()):
        avisa.append("Il n'y a pas de questions fréquentes : les 5 de la fiche vous évitent des messages répétés")
    if html.count('class="testimonio"') > 3 or visible.count("“") > 3:
        avisa.append("Plus de 3 témoignages : 3 bons suffisent")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"La page pèse {peso:.0f} Ko : elle se charge lentement sur téléphone ; retirez les images lourdes")

    print(f"J'ai vérifié {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} Ko · {len(botones)} boutons")
    if frena:
        print("\nREFUSÉ. À corriger avant de publier :")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nÀ regarder (ne bloque pas) :")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nVALIDÉ : aucun champ vide, des boutons qui mènent quelque part, WhatsApp bien écrit et aucune urgence inventée.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
