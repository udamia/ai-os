"""Revisa una página de venta antes de publicarla. Solo lee: no cambia nada.

Uso (en Mac, python3):
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

Revisa (y dice PASA o NO PASA):
- Que no quede ningún {{campo}} de la plantilla ni [corchetes] sin completar.
- Que no queden comentarios de trabajo (TODO, PENDIENTE, «acá va», «a confirmar»).
- Que todos los botones y enlaces lleven a algún lado (nada de href="#" vacío).
- Que el link de WhatsApp tenga la forma https://wa.me/<número con código de país, solo dígitos>.
- Que no haya contadores, cupos ni urgencias inventadas («quedan 3», «últimos lugares», «oferta termina»).
- Que haya un solo texto de botón (el mismo llamado a la acción repetido, no cinco distintos).
- Que el <title> y el <h1> existan y no sean iguales a la plantilla.
- Si se pasa --ficha: que todo monto escrito en la página aparezca en la ficha (precios solo de la ficha).
Avisa (sin frenar): si no hay sección de preguntas frecuentes, si hay más de 3 testimonios, si la página pesa más de 300 KB.
"""
import re
import sys
from pathlib import Path

try:  # Windows imprime en cp1252 y se traba con tildes raras y emojis: forzamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["quedan 3", "quedan solo", "últimos lugares", "ultimos lugares", "últimos cupos", "ultimos cupos", "oferta termina",
            "solo por hoy", "personas viendo", "personas comprando", "cuenta regresiva", "termina en"]
ANDAMIAJE = ["TODO", "PENDIENTE", "HUECO", "acá va", "aca va", "a confirmar", "lorem ipsum", "[IMAGEN]", "placeholder"]


def montos(texto):
    patron = re.compile(r"(?:\$|USD|US\$|ARS|MXN|EUR|€|CLP|COP|PEN|UYU)\s?\d[\d.,]*|\d[\d.,]*\s?(?:pesos|dólares|dolares|euros)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"No encontré {args[0]}")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"Quedan {len(campos)} campos de la plantilla sin completar: " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append(f"Quedan [corchetes] en el texto: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"Hay texto de trabajo que no va en una página publicada: «{palabra}»")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("Hay comentarios HTML además de los rótulos B1…B9: sacalos antes de publicar")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"{len(vacios)} botones o enlaces sin destino (href vacío o #)")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("No hay ningún botón a WhatsApp (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"Link de WhatsApp mal escrito: {h} (tiene que ser https://wa.me/5491112345678 con código de país y solo dígitos)")

    for frase in URGENCIA:
        if frase in visible.lower():
            frena.append(f"Urgencia o escasez inventada: «{frase}». Si no es real y verificable, afuera")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"Hay {len(textos_boton)} textos de botón distintos; conviene uno solo (y su versión corta): {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("No encontré botones con class=\"boton\"")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("Falta el <title> o quedó el de la plantilla")
    if not h1:
        frena.append("Falta el <h1> (la promesa de arriba)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = set(re.findall(r"\d[\d.,]*", en_ficha))
            for m in montos(visible):
                n = re.search(r"\d[\d.,]*", m).group(0)
                if n not in numeros_ficha:
                    frena.append(f"El monto «{m}» no está en la ficha del negocio: los precios salen solo de ahí")
        else:
            avisa.append(f"No encontré la ficha {ficha.name}: no pude comparar los precios")

    if "Preguntas frecuentes" not in visible and "preguntas" not in visible.lower():
        avisa.append("No hay sección de preguntas frecuentes: las 5 de la ficha ahorran mensajes repetidos")
    if visible.count("“") > 3:
        avisa.append("Más de 3 testimonios: con 3 buenos alcanza")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"La página pesa {peso:.0f} KB: en celular carga lento; sacá imágenes pesadas")

    print(f"Revisé {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} KB · {len(botones)} botones")
    if frena:
        print("\nNO PASA. Arreglar antes de publicar:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nPara mirar (no frena):")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nPASA: sin campos vacíos, botones con destino, WhatsApp bien escrito y sin urgencias inventadas.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
