"""Shows everything you can add to your Second Brain, with a ✅ on what you already use.

How to use it (on a Mac, type python3 instead of python):
    python tools/options.py            the cards, on the screen
    python tools/options.py --html     rebuilds options.html (the one that opens with a double click)

It only checks whether each thing is set up. It never shows keys or client data.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Windows prints in cp1252: we force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# emoji, name, what it is for, example, how long it takes, level, what to type
FICHAS = [
    ("🏠", "Sales page", "A page of your own with what you do, your prices and a button that opens your WhatsApp.",
     "Someone asks for information: you send a single link.", "One afternoon", "Easy", "/set-up-page"),
    ("💬", "WhatsApp", "Your WhatsApp answers prices, hours and whatever people always ask you, in your own words.",
     "Someone asks at night how much it is, and the answer has already gone out.", "Half an hour or a bit more", "Easy", "/set-up-whatsapp"),
    ("📱", "Telegram", "You write to your assistant from your phone, wherever you are.",
     "Out and about: «who owes me money?».", "Half an hour or a bit more", "Intermediate", "/set-up-telegram"),
    ("📸", "Instagram", "It prepares the post, shows it to you and, when you say yes, publishes it.",
     "The photo of today's work, with its caption, already published.", "Half an hour or a bit more", "Intermediate", "/set-up-instagram"),
    ("⏰", "Reminders", "It lets you know in time about payments, calls and due dates.",
     "«Remind me to pay the rent on the 10th».", "A few minutes", "Easy", "/set-up-reminders"),
    ("📧", "Email and calendar", "It looks at your email and your calendar, and every morning tells you what to answer and who you are seeing.",
     "«Today you have Marta at 10 and one unanswered email».", "A few minutes", "Easy", "/set-up-email"),
    ("🤖", "Agents", "They do a task on their own, on the day you choose, and leave the work ready for you to approve.",
     "Every Monday, the list of quotes nobody answered.", "Half an hour or a bit more", "Intermediate", "/set-up-agents"),
    ("🧑‍💼", "Assistants", "A helper for each topic: emails, sales, paperwork, the weekly menu, trips.",
     "You show it an odd message from the bank and it helps you see whether it is a scam.", "A few minutes", "Easy", "/set-up-assistants"),
    ("🤳", "Your phone", "You follow from the Claude app what your assistant does on the computer.",
     "You send it the photo of an invoice and it records it.", "A few minutes", "Easy", "/set-up-phone"),
    ("💾", "Backup copy", "It keeps your folder in a private place, only yours.",
     "You change computers and your assistant still knows you.", "Half an hour or a bit more", "Intermediate", "/set-up-backup"),
    ("📘", "Sell a digital product", "From your idea to a book or guide on sale: content, cover, page and launch.",
     "What you explain every day, organized in a guide you can sell.", "Several afternoons", "Advanced", "/set-up-product"),
    ("🔑", "Meta app", "It joins your WhatsApp and your Instagram to your assistant. You build it once and it works for both.",
     "With this, your WhatsApp answers by itself, day and night.", "One afternoon", "Advanced", "/set-up-meta"),
    ("🖥️", "Expert mode", "Your same folder in VS Code, one screen to run several jobs at once.",
     "While it prepares a quote, in another tab it writes your page.", "Half an hour or a bit more", "Advanced", "/set-up-expert"),
]

# What works as soon as you finish the 4 steps: what it is and what to type
LISTAS = [
    ("What I have to do today", "/morning"), ("A quote", "/quick-quote"), ("Cash and payments", "/profit-and-cash"),
    ("The plan for the week", "/weekly-summary"), ("The month-end close", "/month-end-close"), ("Reviews and comments", "/comments-and-dms"),
    ("Complaints", "/complaints-and-refunds"), ("Posts", "/organic-content"), ("Save today's work", "/tidy-up"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Says whether those keys have something in the .env. The value never leaves here."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """The commands of the cards that are already running."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("context/my-options.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/my-replies.md")
    if (RAIZ / "work" / "landing" / "index.html").exists():
        marcadas.add("/set-up-page")
    if respuestas and "[business name]" not in respuestas:
        marcadas.add("/set-up-whatsapp")
    if telegram_listo():
        marcadas.add("/set-up-telegram")
    if tiene_en_env("INSTAGRAM_TOKEN"):
        marcadas.add("/set-up-instagram")
    if (RAIZ / "private-clients" / "reminders.csv").exists():
        marcadas.add("/set-up-reminders")
    return marcadas


def en_pantalla():
    ya = usadas()
    print("Your Second Brain: everything you have at hand\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ you already use it' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   For example: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   To set it up, type: {comando}\n")
    print("And this is already ready to use:")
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
                      f'<p class="ej">For example: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">To set it up, type:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Your Second Brain · Options</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>Your Second Brain</h1>\n"
              '<p class="guia">All of this is at your disposal. Open Claude in your <b>my-brain</b> folder, '
              "copy what the card says, with the slash in front, and your assistant does it with you, step by step.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">Already ready to use</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">To see this list from the chat, type: <b>/see-options</b></p>\n</main></body></html>\n')
    (RAIZ / "options.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("Done: options.html (it opens with a double click).")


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
