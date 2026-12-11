"""Показва всичко, което можете да добавите към Втория си мозък, с ✅ при това, което вече ползвате.

Употреба (на Mac пишете python3 вместо python):
    python herramientas/opciones.py            картите, на екрана
    python herramientas/opciones.py --html     прави наново opciones.html (този, който се отваря с двойно щракване)

Само проверява дали всяко нещо е настроено. Никога не показва ключове или данни на клиенти.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Windows пише в cp1252: налагаме UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# емоджи, име, за какво служи, пример, колко време отнема, ниво, какво се пише
FICHAS = [
    ("🏠", "Страница за продажби", "Ваша собствена страница с това, което правите, цените ви и бутон, който отваря вашия WhatsApp.",
     "Някой иска информация: пращате му една-единствена връзка.", "Един следобед", "Лесно", "/configurar-pagina"),
    ("💬", "WhatsApp", "Вашият WhatsApp отговаря за цени, работно време и всичко, което винаги ви питат, с вашите думи.",
     "Вечерта ви питат колко струва, а отговорът вече е изпратен.", "Половин час или малко повече", "Лесно", "/configurar-whatsapp"),
    ("📱", "Telegram", "Пишете на асистента си от телефона, където и да сте.",
     "Навън сте: „кой ми дължи пари?“.", "Половин час или малко повече", "Средно", "/configurar-telegram"),
    ("📸", "Instagram", "Подготвя публикацията, показва ви я и, когато кажете да, я публикува.",
     "Снимката на днешната работа, с текста към нея, вече публикувана.", "Половин час или малко повече", "Средно", "/configurar-instagram"),
    ("⏰", "Напомняния", "Напомня ви навреме за плащания, обаждания и срокове.",
     "„Напомни ми на 10-ти да платя наема“.", "Няколко минути", "Лесно", "/configurar-recordatorios"),
    ("📧", "Имейл и календар", "Гледа имейла и календара ви и всяка сутрин ви казва на какво да отговорите и с кого се виждате.",
     "„Днес в 10 ч. имате среща с Мария и един имейл без отговор“.", "Няколко минути", "Лесно", "/configurar-correo"),
    ("🤖", "Агенти", "Вършат задача сами, в деня, който изберете, и ви оставят работата готова за одобрение.",
     "Всеки понеделник: списъкът с оферти, на които никой не е отговорил.", "Половин час или малко повече", "Средно", "/configurar-agentes"),
    ("🧑‍💼", "Асистенти", "Помощник за всяка тема: имейли, продажби, административни въпроси, менюто за седмицата, пътувания.",
     "Показвате му странно съобщение от банката и той ви помага да разберете дали е измама.", "Няколко минути", "Лесно", "/configurar-asistentes"),
    ("🤳", "Вашият телефон", "От приложението на Claude следите какво прави асистентът ви на компютъра.",
     "Пращате му снимка на фактура и той я записва.", "Няколко минути", "Лесно", "/configurar-celular"),
    ("💾", "Резервно копие", "Пази папката ви на лично място, само ваше.",
     "Сменяте компютъра, а асистентът продължава да ви познава.", "Половин час или малко повече", "Средно", "/configurar-copia"),
    ("📘", "Продажба на дигитален продукт", "От идеята ви до книга или наръчник в продажба: съдържание, корица, страница и пускане.",
     "Това, което обяснявате всеки ден, подредено в наръчник за продажба.", "Няколко следобеда", "Напреднало", "/configurar-producto"),
    ("🔑", "Приложение на Meta", "Свързва вашия WhatsApp и вашия Instagram с асистента ви. Правите го веднъж и служи и за двете.",
     "С него вашият WhatsApp отговаря сам, денем и нощем.", "Един следобед", "Напреднало", "/configurar-meta"),
    ("🖥️", "Експертен режим", "Същата папка във VS Code, един екран за няколко работи наведнъж.",
     "Докато подготвя оферта, в друг раздел пише вашата страница.", "Половин час или малко повече", "Напреднало", "/configurar-experto"),
]

# Това, което работи веднага щом завършите 4-те стъпки: какво е и какво се пише
LISTAS = [
    ("Какво трябва да направя днес", "/manana"), ("Оферта", "/presupuesto-rapido"), ("Каса и плащания", "/profit-y-caja"),
    ("Планът за седмицата", "/resumen-semanal"), ("Приключването на месеца", "/cierre-del-mes"), ("Отзиви и коментари", "/comentarios-y-dms"),
    ("Рекламации", "/reclamos-y-devoluciones"), ("Публикации", "/contenido-organico"), ("Запазване на днешната работа", "/ordenar"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Казва дали тези ключове имат стойност в .env. Стойността не излиза от тук."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """Командите на картите, които вече работят."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("contexto/mis-opciones.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/mis-respuestas.md")
    if (RAIZ / "trabajos" / "landing" / "index.html").exists():
        marcadas.add("/configurar-pagina")
    if respuestas and "[име на бизнеса]" not in respuestas:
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
    print("Вашият Втори мозък: всичко, което имате под ръка\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ вече го ползвате' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   Например: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   За да го настроите, напишете: {comando}\n")
    print("А това е вече готово за ползване:")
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
                      f'<p class="ej">Например: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">За да го настроите, напишете:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="bg"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Вашият Втори мозък · Възможности</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>Вашият Втори мозък</h1>\n"
              '<p class="guia">Всичко това е на ваше разположение. Отворете Claude в папката си <b>mi-cerebro</b>, '
              "копирайте написаното на картата, с наклонената черта отпред, и асистентът ви ще го направи с вас, стъпка по стъпка.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">Вече е готово за ползване</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">За да видите този списък от чата, напишете: <b>/ver-opciones</b></p>\n</main></body></html>\n')
    (RAIZ / "opciones.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("Готово: opciones.html (отваря се с двойно щракване).")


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
