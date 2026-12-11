"""Проверява страница за продажби, преди да я публикувате. Само чете: нищо не променя.

Употреба (на Mac, python3):
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

Проверява (и казва МИНАВА или НЕ МИНАВА):
- Дали не е останало нито едно {{поле}} от шаблона или непопълнени [скоби].
- Дали не са останали работни бележки (TODO, ПРЕДСТОИ, „тук идва“, „за потвърждение“).
- Дали всички бутони и връзки водят някъде (никакви празни href="#").
- Дали връзката към WhatsApp има вида https://wa.me/<номер с код на държавата, само цифри>.
- Дали няма измислени броячи, бройки места или спешност („остават 3“, „последни места“, „офертата изтича“).
- Дали има един-единствен текст на бутона (един и същ призив за действие, повторен, а не пет различни).
- Дали <title> и <h1> ги има и не са същите като в шаблона.
- С --ficha: дали всяка сума, написана на страницата, я има в картона (цени само от картона).
Предупреждава (без да спира): ако няма раздел с чести въпроси, ако има повече от 3 отзива, ако страницата е над 300 KB.
"""
import re
import sys
from pathlib import Path

try:  # Windows пише в cp1252 и засича с необичайни знаци и емоджи: налагаме UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["остават 3", "остават само", "последни места", "бързайте", "последни бройки", "ограничен брой", "офертата изтича",
            "само днес", "души гледат", "души купуват", "обратно броене", "изтича след"]
ANDAMIAJE = ["TODO", "ПРЕДСТОИ", "ПРАЗНО", "тук идва", "тук ще", "за потвърждение", "lorem ipsum", "[СНИМКА]", "placeholder"]


def montos(texto):
    patron = re.compile(r"(?:\$|USD|US\$|EUR|€|BGN|лв\.?)\s?\d[\d.,  ]*|\d[\d.,  ]*\s?(?:€|евро|EUR|лева|лв\.?|долара)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"Не намерих {args[0]}")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"Останали са непопълнени полета от шаблона: {len(campos)}. " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append(f"В текста са останали [скоби]: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"Има работен текст, който не трябва да е на публикувана страница: „{palabra}“")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("Освен етикетите B1…B9 има и други HTML коментари: махнете ги, преди да публикувате")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"Бутони или връзки без цел (празен href или #): {len(vacios)}")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("Няма нито един бутон към WhatsApp (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"Сгрешена връзка към WhatsApp: {h} (трябва да е https://wa.me/359881234567, с код на държавата и само цифри)")

    for frase in URGENCIA:
        if frase in visible.lower():
            frena.append(f"Измислена спешност или оскъдност: „{frase}“. Ако не е истинска и проверима, махнете я")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"Различни текстове на бутони: {len(textos_boton)}; по-добре е един (и краткият му вариант): {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("Не намерих бутони с class=\"boton\"")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("Липсва <title> или е останал този от шаблона")
    if not h1:
        frena.append("Липсва <h1> (обещанието най-горе)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = set(re.findall(r"\d[\d.,]*", en_ficha))
            for m in montos(visible):
                n = re.search(r"\d[\d.,]*", m).group(0)
                if n not in numeros_ficha:
                    frena.append(f"Сумата „{m}“ я няма в картона на бизнеса: цените идват само от там")
        else:
            avisa.append(f"Не намерих картона {ficha.name}: не можах да сравня цените")

    if "Чести въпроси" not in visible and "въпроси" not in visible.lower():
        avisa.append("Няма раздел с чести въпроси: петте от картона спестяват повтарящи се съобщения")
    if visible.count("“") > 3:
        avisa.append("Повече от 3 отзива: 3 добри стигат")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"Страницата е {peso:.0f} KB: на телефон се зарежда бавно; махнете тежките снимки")

    print(f"Проверено: {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} KB · бутони: {len(botones)}")
    if frena:
        print("\nНЕ МИНАВА. Оправете преди публикуване:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nЗа поглеждане (не спира):")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nМИНАВА: без празни полета, бутони с цел, правилно написан WhatsApp и без измислена спешност.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
