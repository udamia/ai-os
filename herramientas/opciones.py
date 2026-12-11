"""Montre tout ce que vous pouvez ajouter à votre Second Cerveau, avec un ✅ sur ce que vous utilisez déjà.

Utilisation (sur Mac, tapez python3 au lieu de python) :
    python herramientas/opciones.py            les fiches, à l'écran
    python herramientas/opciones.py --html     refait opciones.html (celui qui s'ouvre d'un double-clic)

Regarde seulement si chaque chose est configurée. Ne montre jamais de clés ni de données clients.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Windows affiche en cp1252 : on force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# émoji, nom, à quoi ça sert, exemple, combien de temps, niveau, ce qu'on tape
FICHAS = [
    ("🏠", "Page de vente", "Une page à vous avec ce que vous faites, vos prix et un bouton qui ouvre votre WhatsApp.",
     "Quelqu'un vous demande des informations : vous envoyez un seul lien.", "Un après-midi", "Facile", "/configurar-pagina"),
    ("💬", "WhatsApp", "Votre WhatsApp répond sur les prix, les horaires et tout ce qu'on vous demande toujours, avec vos mots.",
     "On vous demande le soir combien ça coûte, et la réponse est déjà partie.", "Une demi-heure ou un peu plus", "Facile", "/configurar-whatsapp"),
    ("📱", "Telegram", "Vous écrivez à votre assistant depuis votre téléphone, où que vous soyez.",
     "En déplacement : « qui me doit de l'argent ? ».", "Une demi-heure ou un peu plus", "Intermédiaire", "/configurar-telegram"),
    ("📸", "Instagram", "Prépare la publication, vous la montre et, quand vous dites oui, la met en ligne.",
     "La photo du travail du jour, avec son texte, déjà publiée.", "Une demi-heure ou un peu plus", "Intermédiaire", "/configurar-instagram"),
    ("⏰", "Rappels", "Vous prévient à temps des paiements, des appels et des échéances.",
     "« Rappelle-moi le 10 de payer le loyer ».", "Quelques minutes", "Facile", "/configurar-recordatorios"),
    ("📧", "E-mail et agenda", "Regarde vos e-mails et votre agenda, et vous dit chaque matin à quoi répondre et qui vous voyez.",
     "« Aujourd'hui, vous avez Marta à 10 h et un e-mail sans réponse ».", "Quelques minutes", "Facile", "/configurar-correo"),
    ("🤖", "Agents", "Font une tâche tout seuls, le jour de votre choix, et vous laissent le travail prêt à valider.",
     "Chaque lundi, la liste des devis restés sans réponse.", "Une demi-heure ou un peu plus", "Intermédiaire", "/configurar-agentes"),
    ("🧑‍💼", "Assistants", "Une aide pour chaque sujet : e-mails, ventes, démarches, menu de la semaine, voyages.",
     "Vous lui passez un drôle de message de la banque et il vous aide à voir si c'est une arnaque.", "Quelques minutes", "Facile", "/configurar-asistentes"),
    ("🤳", "Votre téléphone", "Vous suivez depuis l'application Claude ce que votre assistant fait sur l'ordinateur.",
     "Vous lui envoyez la photo d'une facture et il l'enregistre.", "Quelques minutes", "Facile", "/configurar-celular"),
    ("💾", "Copie de sauvegarde", "Garde votre dossier dans un endroit privé, rien qu'à vous.",
     "Vous changez d'ordinateur et votre assistant continue de vous connaître.", "Une demi-heure ou un peu plus", "Intermédiaire", "/configurar-copia"),
    ("📘", "Vendre un produit numérique", "De votre idée à un livre ou un guide en vente : contenu, couverture, page et lancement.",
     "Ce que vous expliquez tous les jours, rangé dans un guide à vendre.", "Plusieurs après-midis", "Avancé", "/configurar-producto"),
    ("🔑", "Application Meta", "Relie votre WhatsApp et votre Instagram à votre assistant. Vous la créez une fois et elle sert pour les deux.",
     "Avec elle, votre WhatsApp répond tout seul, de jour comme de nuit.", "Un après-midi", "Avancé", "/configurar-meta"),
    ("🖥️", "Mode expert", "Votre même dossier dans VS Code, un écran pour mener plusieurs travaux à la fois.",
     "Pendant qu'il prépare un devis, il écrit votre page dans un autre onglet.", "Une demi-heure ou un peu plus", "Avancé", "/configurar-experto"),
]

# Ce qui marche dès que vous avez fini les 4 étapes : ce que c'est et ce qu'on tape
LISTAS = [
    ("Ce que j'ai à faire aujourd'hui", "/manana"), ("Un devis", "/presupuesto-rapido"), ("Caisse et encaissements", "/profit-y-caja"),
    ("Le plan de la semaine", "/resumen-semanal"), ("La clôture du mois", "/cierre-del-mes"), ("Avis et commentaires", "/comentarios-y-dms"),
    ("Réclamations", "/reclamos-y-devoluciones"), ("Publications", "/contenido-organico"), ("Enregistrer le travail du jour", "/ordenar"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Dit si ces clés ont quelque chose dans le .env. La valeur ne sort pas d'ici."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """Les commandes des fiches déjà en marche."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("contexto/mis-opciones.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/mis-respuestas.md")
    if (RAIZ / "trabajos" / "landing" / "index.html").exists():
        marcadas.add("/configurar-pagina")
    if respuestas and "[nom de l'activité]" not in respuestas:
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
    print("Votre Second Cerveau : tout ce que vous avez sous la main\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ vous l’utilisez déjà' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   Par exemple : {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   Pour la configurer, tapez : {comando}\n")
    print("Et ceci est déjà prêt à servir :")
    for que, comando in LISTAS:
        print(f"   {que} : {comando}")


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
                      f'<p class="ej">Par exemple : {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">Pour la configurer, tapez :<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="fr"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Votre Second Cerveau · Options</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>Votre Second Cerveau</h1>\n"
              '<p class="guia">Tout cela est à votre disposition. Ouvrez Claude dans votre dossier <b>mi-cerebro</b>, '
              "copiez ce que dit la fiche, avec la barre oblique devant, et votre assistant le fait avec vous, pas à pas.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">Déjà prêt à servir</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">Pour voir cette liste depuis la conversation, tapez : <b>/ver-opciones</b></p>\n</main></body></html>\n')
    (RAIZ / "opciones.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("C'est prêt : opciones.html (s'ouvre d'un double-clic).")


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
