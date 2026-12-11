"""Mostra tutto quello che puoi aggiungere al tuo Secondo Cervello, con un ✅ su quello che usi già.

Uso (su Mac, scrivi python3 invece di python):
    python herramientas/opciones.py            le schede, sullo schermo
    python herramientas/opciones.py --html     ricrea opciones.html (quello che si apre con doppio clic)

Guarda solo se ogni cosa è configurata. Non mostra mai chiavi né dati dei clienti.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Windows stampa in cp1252: forziamo UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# emoji, nome, a cosa serve, esempio, quanto ci vuole, livello, cosa si scrive
FICHAS = [
    ("🏠", "Pagina di vendita", "Una pagina tua con quello che fai, i tuoi prezzi e un pulsante che apre il tuo WhatsApp.",
     "Qualcuno ti chiede informazioni: gli mandi un solo link.", "Un pomeriggio", "Facile", "/configurar-pagina"),
    ("💬", "WhatsApp", "Il tuo WhatsApp risponde su prezzi, orari e tutto quello che ti chiedono sempre, con le tue parole.",
     "Di notte ti chiedono quanto costa, e la risposta è già partita.", "Mezz'ora o poco più", "Facile", "/configurar-whatsapp"),
    ("📱", "Telegram", "Scrivi al tuo assistente dal telefono, ovunque tu sia.",
     "Mentre sei in giro: «chi mi deve dei soldi?».", "Mezz'ora o poco più", "Intermedio", "/configurar-telegram"),
    ("📸", "Instagram", "Prepara il post, te lo mostra e, quando dici di sì, lo pubblica.",
     "La foto del lavoro di oggi, con il suo testo, già pubblicata.", "Mezz'ora o poco più", "Intermedio", "/configurar-instagram"),
    ("⏰", "Promemoria", "Ti avvisa in tempo di pagamenti, telefonate e scadenze.",
     "«Ricordami il 10 di pagare l'affitto».", "Pochi minuti", "Facile", "/configurar-recordatorios"),
    ("📧", "E-mail e calendario", "Guarda la tua posta e la tua agenda, e ogni mattina ti dice a cosa rispondere e chi vedi.",
     "«Oggi hai Marta alle 10 e un'e-mail senza risposta».", "Pochi minuti", "Facile", "/configurar-correo"),
    ("🤖", "Agenti", "Fanno un'attività da soli, nel giorno che scegli, e ti lasciano il lavoro pronto da approvare.",
     "Ogni lunedì, l'elenco dei preventivi a cui nessuno ha risposto.", "Mezz'ora o poco più", "Intermedio", "/configurar-agentes"),
    ("🧑‍💼", "Assistenti", "Un aiutante per ogni tema: e-mail, vendite, pratiche, menù della settimana, viaggi.",
     "Gli passi uno strano messaggio della banca e ti aiuta a capire se è una truffa.", "Pochi minuti", "Facile", "/configurar-asistentes"),
    ("🤳", "Il tuo telefono", "Segui dall'app di Claude quello che il tuo assistente fa sul computer.",
     "Gli mandi la foto di una fattura e la registra.", "Pochi minuti", "Facile", "/configurar-celular"),
    ("💾", "Copia di sicurezza", "Conserva la tua cartella in un posto privato, solo tuo.",
     "Cambi computer e il tuo assistente continua a conoscerti.", "Mezz'ora o poco più", "Intermedio", "/configurar-copia"),
    ("📘", "Vendere un prodotto digitale", "Dalla tua idea a un libro o una guida in vendita: contenuto, copertina, pagina e lancio.",
     "Quello che spieghi tutti i giorni, ordinato in una guida da vendere.", "Qualche pomeriggio", "Avanzato", "/configurar-producto"),
    ("🔑", "Applicazione di Meta", "Unisce il tuo WhatsApp e il tuo Instagram con il tuo assistente. La crei una volta e serve per tutti e due.",
     "Con questa, il tuo WhatsApp risponde da solo, di giorno e di notte.", "Un pomeriggio", "Avanzato", "/configurar-meta"),
    ("🖥️", "Modalità esperto", "La tua stessa cartella in VS Code, una schermata per portare avanti più lavori insieme.",
     "Mentre prepara un preventivo, in un'altra scheda scrive la tua pagina.", "Mezz'ora o poco più", "Avanzato", "/configurar-experto"),
]

# Quello che funziona appena finisci i 4 passi: cos'è e cosa si scrive
LISTAS = [
    ("Cosa devo fare oggi", "/manana"), ("Un preventivo", "/presupuesto-rapido"), ("Cassa e incassi", "/profit-y-caja"),
    ("Il piano della settimana", "/resumen-semanal"), ("La chiusura del mese", "/cierre-del-mes"), ("Recensioni e commenti", "/comentarios-y-dms"),
    ("Reclami", "/reclamos-y-devoluciones"), ("Post e contenuti", "/contenido-organico"), ("Salvare il lavoro di oggi", "/ordenar"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Dice se quelle chiavi hanno qualcosa nel .env. Il valore non esce da qui."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """I comandi delle schede già in funzione."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("contexto/mis-opciones.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/mis-respuestas.md")
    if (RAIZ / "trabajos" / "landing" / "index.html").exists():
        marcadas.add("/configurar-pagina")
    if respuestas and "[nome dell'attività]" not in respuestas:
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
    print("Il tuo Secondo Cervello: tutto quello che hai a portata di mano\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ lo usi già' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   Per esempio: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   Per configurarlo, scrivi: {comando}\n")
    print("E questo è già pronto da usare:")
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
                      f'<p class="ej">Per esempio: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">Per configurarlo, scrivi:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="it"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Il tuo Secondo Cervello · Opzioni</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>Il tuo Secondo Cervello</h1>\n"
              '<p class="guia">Tutto questo è a tua disposizione. Apri Claude nella tua cartella <b>mi-cerebro</b>, '
              "copia quello che dice la scheda, con la barra davanti, e il tuo assistente lo fa insieme a te, passo dopo passo.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">È già pronto da usare</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">Per vedere questo elenco dalla chat, scrivi: <b>/ver-opciones</b></p>\n</main></body></html>\n')
    (RAIZ / "opciones.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("Fatto: opciones.html (si apre con doppio clic).")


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
