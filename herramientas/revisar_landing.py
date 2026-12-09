"""Confere uma página de vendas antes de publicar. Só lê: não muda nada.

Uso (no Mac, python3):
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

Confere (e diz APROVADA ou REPROVADA):
- Que não sobre nenhum campo {{campo}} do modelo nem nenhum [colchete] sem preencher.
- Que não sobrem notas de trabalho (TODO, PENDENTE, «vai aqui», «a confirmar»).
- Que todo botão e todo link levem a algum lugar (nada de href="#" vazio).
- Que o link do WhatsApp tenha a forma https://wa.me/<número com DDI e DDD, só dígitos>.
- Que não haja contadores inventados, vagas limitadas nem urgência («restam só 3», «últimas vagas», «a oferta termina»).
- Que haja um texto só para os botões (a mesma chamada repetida, não cinco diferentes).
- Que o <title> e o <h1> existam e não sejam os do modelo.
- Se passar --ficha: que cada valor escrito na página apareça na ficha do negócio (preços só da ficha).
Avisa (sem travar): se não tiver a seção de perguntas frequentes, se tiver mais de 3 depoimentos, se a página passar de 300 KB.
"""
import re
import sys
from pathlib import Path

try:  # O Windows imprime em cp1252 e trava em acentos e emojis: forçamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["restam só", "restam apenas", "restam 3", "últimas vagas", "ultimas vagas", "vagas limitadas", "oferta termina",
            "oferta acaba", "a oferta termina", "só hoje", "so hoje", "somente hoje", "apenas hoje", "só por hoje",
            "pessoas vendo", "pessoas comprando", "pessoas estão vendo", "contagem regressiva", "termina em", "acaba em",
            "quedan 3", "quedan solo", "últimos lugares", "solo por hoy", "personas viendo",
            "only 3 left", "only a few left", "last spots", "offer ends", "today only", "people viewing", "countdown", "ends in"]
ANDAMIAJE = ["TODO", "PENDENTE", "PENDIENTE", "PENDING", "HUECO", "vai aqui", "aqui vai", "a confirmar", "goes here",
             "to confirm", "lorem ipsum", "[IMAGEM]", "[IMAGEN]", "[IMAGE]", "placeholder"]


def montos(texto):
    patron = re.compile(r"(?:R\$|BRL|US\$|USD|\$|€|EUR)\s?\d[\d.,]*"
                        r"|\d[\d.,]*\s?(?:reais|real\b|dólares|dolares|euros|dollars)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda", "ajuda"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"Não encontrei {args[0]}")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"Faltam preencher {len(campos)} campos do modelo: " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append(f"Ainda há [colchetes] no texto: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"Há um texto de trabalho que não vai numa página publicada: «{palabra}»")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("Há comentários HTML além das etiquetas B1…B9: tire antes de publicar")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"{len(vacios)} botões ou links sem destino (href vazio ou #)")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("Falta o botão do WhatsApp (https://wa.me/...)")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"Link do WhatsApp escrito errado: {h} (tem que ser como https://wa.me/5511912345678, com DDI, DDD e só dígitos)")

    for frase in URGENCIA:
        if frase in visible.lower():
            frena.append(f"Urgência ou escassez inventada: «{frase}». Se não for real e verificável, tire (no Brasil, o Código de Defesa do Consumidor também proíbe publicidade enganosa)")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"Há {len(textos_boton)} textos diferentes nos botões; melhor um só (e a versão curta dele): {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("Não encontrei botões com class=\"boton\"")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("Falta o <title> ou ainda está o do modelo")
    if not h1:
        frena.append("Falta o <h1> (a promessa lá em cima)")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = set(re.findall(r"\d[\d.,]*", en_ficha))
            for m in montos(visible):
                n = re.search(r"\d[\d.,]*", m).group(0)
                if n not in numeros_ficha:
                    frena.append(f"O valor «{m}» não está na ficha do negócio: os preços saem só de lá")
        else:
            avisa.append(f"Não encontrei a ficha {ficha.name}: não deu para comparar os preços")

    if ("Perguntas frequentes" not in visible and "perguntas" not in visible.lower()
            and "dúvidas" not in visible.lower() and "faq" not in visible.lower()):
        avisa.append("Falta a seção de perguntas frequentes: as 5 da ficha poupam mensagens repetidas")
    if visible.count("“") > 3:
        avisa.append("Mais de 3 depoimentos: bastam 3 bons")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"A página pesa {peso:.0f} KB: no celular carrega devagar; tire as imagens pesadas")

    print(f"Conferi {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f} KB · {len(botones)} botões")
    if frena:
        print("\nREPROVADA. Arrume antes de publicar:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\nVale olhar (não trava):")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\nAPROVADA: nenhum campo vazio, botões com destino, WhatsApp bem escrito e nada de urgência inventada.")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
