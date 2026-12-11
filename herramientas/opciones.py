"""Mostra tudo o que você pode somar ao seu Segundo Cérebro, com um ✅ no que você já usa.

Uso (no Mac, escreva python3 no lugar de python):
    python herramientas/opciones.py            as fichas, na tela
    python herramientas/opciones.py --html     monta de novo o opciones.html (o que abre com dois cliques)

Só olha se cada coisa está configurada. Nunca mostra chaves nem dados de clientes.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # O Windows imprime em cp1252: forçamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# emoji, nome, para que serve, exemplo, quanto leva, nível, o que se escreve
FICHAS = [
    ("🏠", "Página de vendas", "Uma página sua com o que você faz, os seus preços e um botão que abre o seu WhatsApp.",
     "Alguém pede informações: você manda um link só.", "Uma tarde", "Fácil", "/configurar-pagina"),
    ("💬", "WhatsApp", "O seu WhatsApp responde preços, horários e o que sempre perguntam, com as suas palavras.",
     "Perguntam de noite quanto custa, e a resposta já foi.", "Meia hora ou pouco mais", "Fácil", "/configurar-whatsapp"),
    ("📱", "Telegram", "Você escreve para o seu assistente pelo celular, de onde estiver.",
     "Na rua: «quem está me devendo?».", "Meia hora ou pouco mais", "Intermediário", "/configurar-telegram"),
    ("📸", "Instagram", "Monta a publicação, mostra para você e, quando você diz que sim, publica.",
     "A foto do trabalho de hoje, com o texto, já publicada.", "Meia hora ou pouco mais", "Intermediário", "/configurar-instagram"),
    ("⏰", "Lembretes", "Avisa você a tempo dos pagamentos, das ligações e dos vencimentos.",
     "«Me lembre de pagar o aluguel no dia 10».", "Poucos minutos", "Fácil", "/configurar-recordatorios"),
    ("📧", "E-mail e agenda", "Olha o seu e-mail e a sua agenda, e toda manhã diz o que responder e quem você vai ver.",
     "«Hoje você tem a Marta às 10 e um e-mail sem resposta».", "Poucos minutos", "Fácil", "/configurar-correo"),
    ("🤖", "Agentes", "Fazem uma tarefa sozinhos, no dia que você escolher, e deixam o trabalho pronto para você aprovar.",
     "Toda segunda, a lista de orçamentos que ninguém respondeu.", "Meia hora ou pouco mais", "Intermediário", "/configurar-agentes"),
    ("🧑‍💼", "Assistentes", "Um ajudante para cada assunto: e-mails, vendas, burocracia, cardápio da semana, viagens.",
     "Você passa uma mensagem estranha do banco e ele ajuda a ver se é golpe.", "Poucos minutos", "Fácil", "/configurar-asistentes"),
    ("🤳", "O seu celular", "Você acompanha pelo aplicativo do Claude o que o seu assistente faz no computador.",
     "Você manda a foto de uma nota fiscal e ele registra.", "Poucos minutos", "Fácil", "/configurar-celular"),
    ("💾", "Cópia de segurança", "Guarda a sua pasta em um lugar privado, só seu.",
     "Você troca de computador e o seu assistente continua conhecendo você.", "Meia hora ou pouco mais", "Intermediário", "/configurar-copia"),
    ("📘", "Vender um produto digital", "Da sua ideia a um livro ou guia à venda: conteúdo, capa, página e lançamento.",
     "O que você explica todo dia, organizado em um guia para vender.", "Algumas tardes", "Avançado", "/configurar-producto"),
    ("🔑", "Aplicativo da Meta", "Une o seu WhatsApp e o seu Instagram ao seu assistente. Você monta uma vez e serve para os dois.",
     "Com isso, o seu WhatsApp responde sozinho, de dia e de noite.", "Uma tarde", "Avançado", "/configurar-meta"),
    ("🖥️", "Modo especialista", "A sua mesma pasta no VS Code, uma tela para levar vários trabalhos ao mesmo tempo.",
     "Enquanto monta um orçamento, em outra aba escreve a sua página.", "Meia hora ou pouco mais", "Avançado", "/configurar-experto"),
]

# O que funciona assim que você termina os 4 passos: o que é e o que se escreve
LISTAS = [
    ("O que eu preciso fazer hoje", "/manana"), ("Um orçamento", "/presupuesto-rapido"), ("Caixa e cobranças", "/profit-y-caja"),
    ("O plano da semana", "/resumen-semanal"), ("O fechamento do mês", "/cierre-del-mes"), ("Avaliações e comentários", "/comentarios-y-dms"),
    ("Reclamações", "/reclamos-y-devoluciones"), ("Publicações", "/contenido-organico"), ("Guardar o trabalho de hoje", "/ordenar"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """Diz se essas chaves têm alguma coisa no .env. O valor não sai daqui."""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """Os comandos das fichas que já estão funcionando."""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("contexto/mis-opciones.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/mis-respuestas.md")
    if (RAIZ / "trabajos" / "landing" / "index.html").exists():
        marcadas.add("/configurar-pagina")
    if respuestas and "[nome do negócio]" not in respuestas:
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
    print("Seu Segundo Cérebro: tudo o que você tem à mão\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ você já usa' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   Por exemplo: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   Para configurar, escreva: {comando}\n")
    print("E isto já está pronto para usar:")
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
                      f'<p class="ej">Por exemplo: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">Para configurar, escreva:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="pt"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Seu Segundo Cérebro · Opções</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>Seu Segundo Cérebro</h1>\n"
              '<p class="guia">Tudo isto está à sua disposição. Abra o Claude na sua pasta <b>mi-cerebro</b>, '
              "copie o que a ficha diz, com a barra na frente, e o seu assistente faz junto com você, passo a passo.</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">Já está pronto para usar</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">Para ver esta lista pelo chat, escreva: <b>/ver-opciones</b></p>\n</main></body></html>\n')
    (RAIZ / "opciones.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("Pronto: opciones.html (abre com dois cliques).")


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
