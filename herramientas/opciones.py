"""Muestra todo lo que podés sumar a tu Segundo Cerebro, con un ✅ en lo que ya usás.

Uso (en Mac, escribí python3 en lugar de python):
    python herramientas/opciones.py            las fichas, en la pantalla
    python herramientas/opciones.py --html     vuelve a armar opciones.html (el que se abre con doble clic)

Solo mira si cada cosa está configurada. Nunca muestra claves ni datos de clientes.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Windows imprime en cp1252: forzamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# emoji, nombre, para qué sirve, ejemplo, cuánto se tarda, nivel, lo que se escribe
FICHAS = [
    ("🏠", "Página de venta", "Una página tuya con lo que hacés, tus precios y un botón que abre tu WhatsApp.",
     "Alguien te pide información: le pasás un solo link.", "Una tarde", "Fácil", "/configurar-pagina"),
    ("💬", "WhatsApp", "Tu WhatsApp contesta precios, horarios y lo que te preguntan siempre, con tus palabras.",
     "Te preguntan de noche cuánto sale, y la respuesta ya salió.", "Un rato", "Fácil", "/configurar-whatsapp"),
    ("📱", "Telegram", "Le escribís a tu asistente desde el celular, estés donde estés.",
     "Desde la calle: «¿quién me debe plata?».", "Un rato", "Intermedio", "/configurar-telegram"),
    ("📸", "Instagram", "Arma la publicación, te la muestra y, cuando decís que sí, la sube.",
     "La foto del trabajo de hoy, con su texto, ya publicada.", "Un rato", "Intermedio", "/configurar-instagram"),
    ("⏰", "Recordatorios", "Te avisa a tiempo los pagos, las llamadas y los vencimientos.",
     "«Recordame el 10 pagar el alquiler».", "Unos minutos", "Fácil", "/configurar-recordatorios"),
    ("📧", "Correo y calendario", "Mira tu correo y tu agenda, y cada mañana te dice qué contestar y a quién ves.",
     "«Hoy tenés a Marta a las 10 y un correo sin responder».", "Unos minutos", "Fácil", "/configurar-correo"),
    ("🤖", "Agentes", "Hacen una tarea solos, el día que elijas, y te dejan el trabajo preparado para que lo apruebes.",
     "Cada lunes, la lista de presupuestos que nadie contestó.", "Un rato", "Intermedio", "/configurar-agentes"),
    ("🧑‍💼", "Asistentes", "Un ayudante para cada tema: correos, ventas, trámites, menú de la semana, viajes.",
     "Le pasás un mensaje raro del banco y te ayuda a ver si es una estafa.", "Unos minutos", "Fácil", "/configurar-asistentes"),
    ("🤳", "Tu celular", "Seguís desde la app de Claude lo que tu asistente hace en la computadora.",
     "Le mandás la foto de una factura y la carga.", "Unos minutos", "Fácil", "/configurar-celular"),
    ("💾", "Copia de seguridad", "Guarda tu carpeta en un lugar privado, solo tuyo.",
     "Cambiás de computadora y tu asistente te sigue conociendo.", "Un rato", "Intermedio", "/configurar-copia"),
    ("📘", "Vender un producto digital", "De tu idea a un libro o guía a la venta: contenido, tapa, página y lanzamiento.",
     "Lo que explicás todos los días, ordenado en una guía para vender.", "Varias tardes", "Avanzado", "/configurar-producto"),
    ("🔑", "Aplicación de Meta", "Une tu WhatsApp y tu Instagram con tu asistente. La armás una vez y sirve para los dos.",
     "Con esto, tu WhatsApp contesta solo, de día y de noche.", "Una tarde", "Avanzado", "/configurar-meta"),
    ("🖥️", "Modo experto", "Tu misma carpeta en VS Code, una pantalla para llevar varios trabajos a la vez.",
     "Mientras arma un presupuesto, en otra pestaña escribe tu página.", "Un rato", "Avanzado", "/configurar-experto"),
]

# Lo que funciona apenas terminás los 4 pasos: qué es y qué se escribe
LISTAS = [
    ("Qué tengo que hacer hoy", "/manana"), ("Un presupuesto", "/presupuesto-rapido"), ("Caja y cobros", "/profit-y-caja"),
    ("El plan de la semana", "/resumen-semanal"), ("El cierre del mes", "/cierre-del-mes"), ("Reseñas y comentarios", "/comentarios-y-dms"),
    ("Reclamos", "/reclamos-y-devoluciones"), ("Publicaciones", "/contenido-organico"), ("Guardar lo de hoy", "/ordenar"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Dice si esas claves tienen algo en el .env. El valor no sale de acá."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """Los comandos de las fichas que ya están en marcha."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("contexto/mis-opciones.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/mis-respuestas.md")
    if (RAIZ / "trabajos" / "landing" / "index.html").exists():
        marcadas.add("/configurar-pagina")
    if respuestas and "[nombre comercial]" not in respuestas:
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
    print("Tu Segundo Cerebro: todo lo que tenés a mano\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ ya lo usás' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   Por ejemplo: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   Para configurarlo, escribí: {comando}\n")
    print("Y esto ya está listo para usar:")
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
                      f'<p class="ej">Por ejemplo: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">Para configurarlo, escribí:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="es"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Tu Segundo Cerebro · Opciones</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>Tu Segundo Cerebro</h1>\n"
              '<p class="guia">Todo esto está a tu disposición. Abrí Claude en tu carpeta <b>mi-cerebro</b>, '
              "copiá lo que dice la ficha, con la barra adelante, y tu asistente lo hace con vos, paso a paso.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">Ya está listo para usar</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">Para ver esta lista desde el chat, escribí: <b>/ver-opciones</b></p>\n</main></body></html>\n')
    (RAIZ / "opciones.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("Listo: opciones.html (se abre con doble clic).")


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
