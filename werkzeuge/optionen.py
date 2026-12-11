"""Zeigt alles, was Sie Ihrem Zweitgehirn hinzufügen können, mit einem ✅ bei dem, was Sie schon nutzen.

Verwendung (auf dem Mac python3 statt python schreiben):
    python werkzeuge/optionen.py            die Karten, auf dem Bildschirm
    python werkzeuge/optionen.py --html     erstellt optionen.html neu (die Datei, die sich per Doppelklick öffnet)

Schaut nur nach, ob etwas eingerichtet ist. Zeigt nie Schlüssel oder Kundendaten.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Windows gibt in cp1252 aus: Wir erzwingen UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# Emoji, Name, wofür es gut ist, Beispiel, wie lange es dauert, Stufe, was man schreibt
FICHAS = [
    ("🏠", "Verkaufsseite", "Ihre eigene Seite mit dem, was Sie tun, Ihren Preisen und einem Knopf, der Ihr WhatsApp öffnet.",
     "Jemand bittet um Informationen: Sie schicken einen einzigen Link.", "Ein Nachmittag", "Einfach", "/einrichten-seite"),
    ("💬", "WhatsApp", "Ihr WhatsApp beantwortet Preise, Öffnungszeiten und alles, was man Sie immer fragt, mit Ihren Worten.",
     "Nachts fragt jemand nach dem Preis, und die Antwort ist schon unterwegs.", "Eine halbe Stunde oder etwas mehr", "Einfach", "/einrichten-whatsapp"),
    ("📱", "Telegram", "Sie schreiben Ihrem Assistenten vom Handy aus, egal wo Sie sind.",
     "Von unterwegs: «Wer schuldet mir noch Geld?».", "Eine halbe Stunde oder etwas mehr", "Mittel", "/einrichten-telegram"),
    ("📸", "Instagram", "Bereitet den Beitrag vor, zeigt ihn Ihnen und veröffentlicht ihn, wenn Sie Ja sagen.",
     "Das Foto der heutigen Arbeit, mit Text, schon veröffentlicht.", "Eine halbe Stunde oder etwas mehr", "Mittel", "/einrichten-instagram"),
    ("⏰", "Erinnerungen", "Erinnert Sie rechtzeitig an Zahlungen, Anrufe und Fristen.",
     "«Erinnere mich am 10. an die Miete».", "Ein paar Minuten", "Einfach", "/einrichten-erinnerungen"),
    ("📧", "E-Mail und Kalender", "Schaut in Ihre E-Mails und Ihren Kalender und sagt Ihnen jeden Morgen, was zu beantworten ist und wen Sie treffen.",
     "«Heute haben Sie um 10 Uhr Marta und eine unbeantwortete E-Mail».", "Ein paar Minuten", "Einfach", "/einrichten-email"),
    ("🤖", "Agenten", "Erledigen eine Aufgabe allein, an dem Tag, den Sie wählen, und legen Ihnen die fertige Arbeit zur Freigabe hin.",
     "Jeden Montag die Liste der Angebote, auf die niemand geantwortet hat.", "Eine halbe Stunde oder etwas mehr", "Mittel", "/einrichten-agenten"),
    ("🧑‍💼", "Assistenten", "Ein Helfer für jedes Thema: E-Mails, Verkauf, Anträge, Wochenmenü, Reisen.",
     "Sie leiten ihm eine seltsame Nachricht der Bank weiter, und er hilft Ihnen zu erkennen, ob es Betrug ist.", "Ein paar Minuten", "Einfach", "/einrichten-assistenten"),
    ("🤳", "Ihr Handy", "Sie verfolgen in der Claude-App, was Ihr Assistent am Computer macht.",
     "Sie schicken ihm das Foto einer Rechnung, und er trägt sie ein.", "Ein paar Minuten", "Einfach", "/einrichten-handy"),
    ("💾", "Sicherungskopie", "Bewahrt Ihren Ordner an einem privaten Ort auf, der nur Ihnen gehört.",
     "Sie wechseln den Computer, und Ihr Assistent kennt Sie weiterhin.", "Eine halbe Stunde oder etwas mehr", "Mittel", "/einrichten-sicherung"),
    ("📘", "Ein digitales Produkt verkaufen", "Von Ihrer Idee zum Buch oder Ratgeber im Verkauf: Inhalt, Cover, Seite und Start.",
     "Was Sie jeden Tag erklären, geordnet in einem Ratgeber zum Verkaufen.", "Mehrere Nachmittage", "Fortgeschritten", "/einrichten-produkt"),
    ("🔑", "Meta-App", "Verbindet Ihr WhatsApp und Ihr Instagram mit Ihrem Assistenten. Sie erstellen sie einmal, und sie gilt für beide.",
     "Damit antwortet Ihr WhatsApp von allein, Tag und Nacht.", "Ein Nachmittag", "Fortgeschritten", "/einrichten-meta"),
    ("🖥️", "Expertenmodus", "Derselbe Ordner in VS Code, ein Bildschirm für mehrere Arbeiten gleichzeitig.",
     "Während er ein Angebot vorbereitet, schreibt er in einem anderen Tab Ihre Seite.", "Eine halbe Stunde oder etwas mehr", "Fortgeschritten", "/einrichten-experte"),
]

# Was funktioniert, sobald Sie die 4 Schritte abgeschlossen haben: was es ist und was man schreibt
LISTAS = [
    ("Was ich heute tun muss", "/morgen"), ("Ein Angebot", "/schnelles-angebot"), ("Kasse und Zahlungen", "/gewinn-und-kasse"),
    ("Der Plan für die Woche", "/wochenrueckblick"), ("Der Monatsabschluss", "/monatsabschluss"), ("Bewertungen und Kommentare", "/kommentare-und-dms"),
    ("Reklamationen", "/reklamationen-und-erstattungen"), ("Beiträge", "/organische-inhalte"), ("Die heutige Arbeit speichern", "/aufraeumen"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Sagt, ob diese Schlüssel in der .env einen Wert haben. Der Wert verlässt diese Stelle nicht."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """Die Befehle der Karten, die schon laufen."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("kontext/meine-optionen.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/meine-antworten.md")
    if (RAIZ / "arbeiten" / "landing" / "index.html").exists():
        marcadas.add("/einrichten-seite")
    if respuestas and "[Name des Geschäfts]" not in respuestas:
        marcadas.add("/einrichten-whatsapp")
    if telegram_listo():
        marcadas.add("/einrichten-telegram")
    if tiene_en_env("INSTAGRAM_TOKEN"):
        marcadas.add("/einrichten-instagram")
    if (RAIZ / "kunden-privat" / "erinnerungen.csv").exists():
        marcadas.add("/einrichten-erinnerungen")
    return marcadas


def en_pantalla():
    ya = usadas()
    print("Ihr Zweitgehirn: alles, was Sie zur Hand haben\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ nutzen Sie schon' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   Zum Beispiel: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   Zum Einrichten schreiben Sie: {comando}\n")
    print("Und das ist schon einsatzbereit:")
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
                      f'<p class="ej">Zum Beispiel: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">Zum Einrichten schreiben Sie:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="de"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Ihr Zweitgehirn · Optionen</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>Ihr Zweitgehirn</h1>\n"
              '<p class="guia">All das steht Ihnen zur Verfügung. Öffnen Sie Claude in Ihrem Ordner <b>mein-gehirn</b>, '
              "kopieren Sie, was auf der Karte steht, mit dem Schrägstrich davor, und Ihr Assistent macht es mit Ihnen, Schritt für Schritt.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">Schon einsatzbereit</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">Um diese Liste im Chat zu sehen, schreiben Sie: <b>/optionen-ansehen</b></p>\n</main></body></html>\n')
    (RAIZ / "optionen.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("Fertig: optionen.html (öffnet sich per Doppelklick).")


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
