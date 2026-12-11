"""セカンドブレインに追加できるものをすべて表示し、もう使っているものに✅をつけます。

使い方（Macではpythonの代わりにpython3と入力します）:
    python herramientas/opciones.py            カードを画面に表示します
    python herramientas/opciones.py --html     opciones.html（ダブルクリックで開くもの）を作り直します

それぞれが設定済みかどうかを見るだけです。キーやお客様の情報は決して表示しません。
"""
import html
import json
import os
import re
import sys
from pathlib import Path

try:  # Windowsはcp1252で出力するため、UTF-8にします。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent

# 絵文字、名前、何に役立つか、例、かかる時間、レベル、入力する言葉
FICHAS = [
    ("🏠", "販売ページ", "あなたの仕事内容、料金、WhatsAppを開くボタンがある、あなただけのページです。",
     "問い合わせが来たら、リンクをひとつ送るだけ。", "半日", "かんたん", "/configurar-pagina"),
    ("💬", "WhatsApp", "料金、営業時間、いつも聞かれることに、あなたの言葉でWhatsAppが答えます。",
     "夜に「いくらですか？」と聞かれても、もう返事が届いています。", "30分ほど", "かんたん", "/configurar-whatsapp"),
    ("📱", "Telegram", "どこにいても、スマホからアシスタントにメッセージを送れます。",
     "外出先から「まだ入金がないのは誰？」。", "30分ほど", "ふつう", "/configurar-telegram"),
    ("📸", "Instagram", "投稿を作って見せてくれ、あなたが「はい」と言うと公開します。",
     "今日の仕事の写真が、文章つきでもう公開されています。", "30分ほど", "ふつう", "/configurar-instagram"),
    ("⏰", "リマインダー", "支払い、電話、期限を、間に合うように知らせます。",
     "「10日に家賃を払うのを知らせて」。", "数分", "かんたん", "/configurar-recordatorios"),
    ("📧", "メールと予定", "メールと予定を見て、何に返信するか、今日は誰に会うかを毎朝伝えます。",
     "「今日は10時に田中さん、未返信のメールが1件あります」。", "数分", "かんたん", "/configurar-correo"),
    ("🤖", "エージェント", "あなたが選んだ日に、ひとりで作業をして、確認するだけの状態にしておきます。",
     "毎週月曜日に、返事のない見積もりの一覧。", "30分ほど", "ふつう", "/configurar-agentes"),
    ("🧑‍💼", "アシスタント", "テーマごとの助っ人です。メール、販売、手続き、1週間の献立、旅行。",
     "銀行からの気になるメッセージを見せると、詐欺かどうかを一緒に確かめてくれます。", "数分", "かんたん", "/configurar-asistentes"),
    ("🤳", "あなたのスマホ", "パソコンでアシスタントがしている作業を、Claudeアプリから見守れます。",
     "請求書の写真を送ると、記録してくれます。", "数分", "かんたん", "/configurar-celular"),
    ("💾", "バックアップ", "あなたのフォルダを、あなただけの非公開の場所に保管します。",
     "パソコンを替えても、アシスタントはあなたのことを覚えています。", "30分ほど", "ふつう", "/configurar-copia"),
    ("📘", "デジタル商品を売る", "あなたのアイデアを、販売できる本やガイドに。内容、表紙、ページ、発売まで。",
     "毎日説明していることを、売れるガイドにまとめます。", "数日（半日ずつ）", "上級", "/configurar-producto"),
    ("🔑", "Metaのアプリ", "WhatsAppとInstagramを、アシスタントにつなぎます。一度作れば、両方で使えます。",
     "これがあれば、WhatsAppが昼も夜も自動で返信します。", "半日", "上級", "/configurar-meta"),
    ("🖥️", "上級モード", "同じフォルダをVS Codeで開き、ひとつの画面でいくつもの作業を進められます。",
     "見積もりを作っている間に、別のタブであなたのページを書いています。", "30分ほど", "上級", "/configurar-experto"),
]

# 4つのステップが終わったらすぐ使えるもの: 何か、そして何と入力するか
LISTAS = [
    ("今日やること", "/manana"), ("見積もり", "/presupuesto-rapido"), ("収支と入金", "/profit-y-caja"),
    ("今週の計画", "/resumen-semanal"), ("月の締め", "/cierre-del-mes"), ("口コミとコメント", "/comentarios-y-dms"),
    ("苦情と返金", "/reclamos-y-devoluciones"), ("投稿", "/contenido-organico"), ("今日の分を保存", "/ordenar"),
]


def leer(ruta):
    try:
        return (RAIZ / ruta).read_text(encoding="utf-8-sig")
    except OSError:
        return ""


def tiene_en_env(*claves):
    """そのキーに.envで値が入っているかどうかを伝えます。値はここから外に出ません。"""
    valores = dict(x.split("=", 1) for x in leer(".env").splitlines() if "=" in x and not x.strip().startswith("#"))
    return all(valores.get(c, "").strip() for c in claves)


def telegram_listo():
    canal = Path(os.environ.get("TELEGRAM_STATE_DIR") or Path.home() / ".claude" / "channels" / "telegram")
    try:
        return len(json.loads((canal / "access.json").read_text(encoding="utf-8-sig")).get("allowFrom", [])) > 0
    except (OSError, ValueError):
        return False


def usadas():
    """もう動いているカードのコマンド。"""
    marcadas = set(re.findall(r"^- \[x\] (\S+)", leer("contexto/mis-opciones.md"), flags=re.M | re.I))
    respuestas = leer("whatsapp/mis-respuestas.md")
    if (RAIZ / "trabajos" / "landing" / "index.html").exists():
        marcadas.add("/configurar-pagina")
    if respuestas and "[お店の名前]" not in respuestas:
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
    print("あなたのセカンドブレイン: いつでも使えるもの\n")
    for emoji, nombre, para_que, ejemplo, tiempo, nivel, comando in FICHAS:
        print(f"{emoji} {nombre}{'  ✅ 使用中' if comando in ya else ''}")
        print(f"   {para_que}")
        print(f"   例: {ejemplo}")
        print(f"   {tiempo} · {nivel}")
        print(f"   設定するには、こう入力します: {comando}\n")
    print("こちらは、もう使えます:")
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
                      f'<p class="ej">例: {e(ejemplo)}</p><p class="datos">{e(tiempo)} · {e(nivel)}</p>'
                      f'<p class="escribi">設定するには、こう入力します:<b>{e(comando)}</b></p></section>')
    pagina = ('<!doctype html>\n<html lang="ja"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1"><title>あなたのセカンドブレイン · オプション</title>'
              f"<style>{ESTILO}</style></head><body><main>\n<h1>あなたのセカンドブレイン</h1>\n"
              '<p class="guia">ここにあるものは、どれもすぐに使えます。<b>mi-cerebro</b>フォルダでClaudeを開き、 '
              "カードにある言葉をスラッシュもつけてコピーしてください。アシスタントが、一歩ずつ一緒に進めます。</p>\n"
              '<div class="fichas">\n' + "\n".join(partes) + "\n</div>\n"
              '<h2 class="sub">もう使えます</h2>\n<ul class="listas">\n'
              + "\n".join(f"<li>{html.escape(q)}<b>{html.escape(k)}</b></li>" for q, k in LISTAS) + "\n</ul>\n"
              '<p class="pie">チャットからこの一覧を見るには、こう入力します: <b>/ver-opciones</b></p>\n</main></body></html>\n')
    (RAIZ / "opciones.html").write_text(pagina, encoding="utf-8", newline="\n")
    print("できました: opciones.html（ダブルクリックで開きます）。")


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
