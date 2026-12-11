"""Ukáže všechno, co můžete přidat ke svému druhému mozku, s ✅ u toho, co už používáte.

Použití (na Macu pište python3 místo python):
    python herramientas/opciones.py            karty, na obrazovce
    python herramientas/opciones.py --html     znovu sestaví opciones.html (ten, který se otevírá dvojklikem)

Jen se podívá, jestli je každá věc nastavená. Nikdy neukazuje klíče ani údaje zákazníků.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Windows vypisuje v cp1252: vynutíme UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# emoji, název, k čemu to je, příklad, jak dlouho to trvá, úroveň, co se píše
FICHAS = [
    ("🏠", "Prodejní stránka", "Vaše vlastní stránka s tím, co děláte, s vašimi cenami a tlačítkem, které otevře váš WhatsApp.",
     "Někdo chce informace: pošlete mu jediný odkaz.", "Jedno odpoledne", "Snadné", "/configurar-pagina"),
    ("💬", "WhatsApp", "Váš WhatsApp odpovídá na ceny, otevírací dobu i na to, na co se vás ptají pořád, vašimi slovy.",
     "V noci se někdo zeptá na cenu a odpověď už je na cestě.", "Půl hodiny nebo o něco víc", "Snadné", "/configurar-whatsapp"),
    ("📱", "Telegram", "Píšete svému asistentovi z telefonu, ať jste kdekoli.",
     "Cestou: „kdo mi dluží peníze?“.", "Půl hodiny nebo o něco víc", "Středně náročné", "/configurar-telegram"),
    ("📸", "Instagram", "Připraví příspěvek, ukáže vám ho, a když řeknete ano, zveřejní ho.",
     "Fotka dnešní práce i s textem, už zveřejněná.", "Půl hodiny nebo o něco víc", "Středně náročné", "/configurar-instagram"),
    ("⏰", "Připomínky", "Včas vás upozorní na platby, telefonáty a termíny.",
     "„Připomeň mi 10. zaplatit nájem“.", "Pár minut", "Snadné", "/configurar-recordatorios"),
    ("📧", "E-mail a kalendář", "Podívá se do vašeho e-mailu a kalendáře a každé ráno vám řekne, na co odpovědět a s kým se vidíte.",
     "„Dnes máte v 10 Martu a jeden nezodpovězený e-mail“.", "Pár minut", "Snadné", "/configurar-correo"),
    ("🤖", "Agenti", "Udělají úkol sami, v den, který si vyberete, a nechají vám práci připravenou ke schválení.",
     "Každé pondělí seznam nabídek, na které nikdo neodpověděl.", "Půl hodiny nebo o něco víc", "Středně náročné", "/configurar-agentes"),
    ("🧑‍💼", "Asistenti", "Pomocník na každé téma: e-maily, prodej, úřady, jídelníček na týden, cesty.",
     "Ukážete mu divnou zprávu z banky a pomůže vám poznat, jestli to není podvod.", "Pár minut", "Snadné", "/configurar-asistentes"),
    ("🤳", "Váš telefon", "V aplikaci Claude sledujete, co váš asistent dělá v počítači.",
     "Pošlete mu fotku faktury a on ji zapíše.", "Pár minut", "Snadné", "/configurar-celular"),
    ("💾", "Záložní kopie", "Uloží vaši složku na soukromé místo, které je jen vaše.",
     "Vyměníte počítač a asistent vás dál zná.", "Půl hodiny nebo o něco víc", "Středně náročné", "/configurar-copia"),
    ("📘", "Prodávat digitální produkt", "Od vašeho nápadu ke knize nebo průvodci v prodeji: obsah, obálka, stránka a spuštění.",
     "To, co vysvětlujete každý den, uspořádané v průvodci na prodej.", "Několik odpolední", "Pokročilé", "/configurar-producto"),
    ("🔑", "Aplikace Meta", "Propojí váš WhatsApp a Instagram s vaším asistentem. Vytvoříte ji jednou a poslouží pro obojí.",
     "S ní váš WhatsApp odpovídá sám, ve dne i v noci.", "Jedno odpoledne", "Pokročilé", "/configurar-meta"),
    ("🖥️", "Expertní režim", "Stejná složka ve VS Code, jedna obrazovka na víc prací najednou.",
     "Zatímco připravuje nabídku, na jiné kartě píše vaši stránku.", "Půl hodiny nebo o něco víc", "Pokročilé", "/configurar-experto"),
]

# Co funguje, hned jak dokončíte 4 kroky: co to je a co se píše
LISTAS = [
    ("Co mám dnes udělat", "/manana"), ("Cenová nabídka", "/presupuesto-rapido"), ("Pokladna a platby", "/profit-y-caja"),
    ("Plán na týden", "/resumen-semanal"), ("Měsíční uzávěrka", "/cierre-del-mes"), ("Recenze a komentáře", "/comentarios-y-dms"),
    ("Reklamace", "/reclamos-y-devoluciones"), ("Příspěvky", "/contenido-organico"), ("Uložit dnešní práci", "/ordenar"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Řekne, jestli mají tyto klíče v .env nějakou hodnotu. Hodnota odsud neodchází."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """Příkazy karet, které už běží."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("contexto/mis-opciones.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/mis-respuestas.md")
    if (RAIZ / "trabajos" / "landing" / "index.html").exists():
        marcadas.add("/configurar-pagina")
    if respuestas and "[název firmy]" not in respuestas:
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
    print("Váš druhý mozek: všechno, co máte po ruce\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ už používáte' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   Například: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   Pro nastavení napište: {comando}\n")
    print("A tohle už je připravené k použití:")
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
                      f'<p class="ej">Například: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">Pro nastavení napište:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="cs"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Váš druhý mozek · Možnosti</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>Váš druhý mozek</h1>\n"
              '<p class="guia">Tohle všechno máte k dispozici. Otevřete Claude ve své složce <b>mi-cerebro</b>, '
              "zkopírujte, co je na kartě, i s lomítkem na začátku, a asistent to udělá s vámi, krok za krokem.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">Už připravené k použití</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">Chcete-li tento seznam vidět v chatu, napište: <b>/ver-opciones</b></p>\n</main></body></html>\n')
    (RAIZ / "opciones.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("Hotovo: opciones.html (otevře se dvojklikem).")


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
