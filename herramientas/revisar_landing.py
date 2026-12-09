"""販売ページを公開する前に確認します。読むだけで、何も変更しません。

使い方（Macではpython3）:
    python herramientas/revisar_landing.py trabajos/landing/index.html
    python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md

確認すること（「合格」か「不合格」を表示します）:
- テンプレートの{{項目}}や[かっこ]が、記入されないまま残っていないこと。
- 作業用のメモ（TODO、要確認、「ここに入れる」など）が残っていないこと。
- すべてのボタンとリンクに行き先があること（空のhref="#"がないこと）。
- WhatsAppのリンクがhttps://wa.me/<国番号つきの番号、数字だけ>の形であること。
- 作り話のカウンター、人数限定、あおり（「残りわずか」「本日限定」「まもなく終了」など）がないこと。
- ボタンの文言がひとつにそろっていること（同じ呼びかけをくり返し、5種類にしないこと）。
- <title>と<h1>があり、テンプレートのままではないこと。
- --fichaを指定した場合: ページに書かれた金額が、すべて仕事のシートに載っていること（料金はシートからだけ）。
知らせるだけのこと（止めません）: よくある質問の欄がない、お客様の声が4つ以上ある、ページが300KBを超えている。
"""
import re
import sys
from pathlib import Path

try:  # Windowsは文字コードの違うコンソールに表示し、記号や絵文字で止まります。UTF-8にそろえます。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
URGENCIA = ["残りわずか", "残り3", "残り僅か", "残りあと", "先着", "本日限定", "今日だけ", "今だけ", "期間限定", "まもなく終了",
            "もうすぐ終了", "締め切り間近", "閲覧中", "購入中", "カウントダウン", "あと数名", "限定数",
            "quedan 3", "quedan solo", "últimos lugares", "ultimos lugares", "últimos cupos", "ultimos cupos", "oferta termina",
            "solo por hoy", "personas viendo", "personas comprando", "cuenta regresiva", "termina en",
            "only 3 left", "only a few left", "last spots", "last few spots", "offer ends", "today only",
            "people viewing", "people are viewing", "people buying", "countdown", "ends in"]
ANDAMIAJE = ["TODO", "PENDIENTE", "PENDING", "HUECO", "要確認", "未記入", "ここに入れる", "ここに入る", "仮の文章", "ダミー",
             "acá va", "aca va", "goes here", "a confirmar", "to confirm",
             "lorem ipsum", "[IMAGEN]", "[IMAGE]", "[画像]", "placeholder"]


def montos(texto):
    patron = re.compile(r"(?:\$|USD|US\$|JPY|¥|￥|ARS|MXN|EUR|€|£|GBP|₹|INR|Rs\.?|CLP|COP|PEN|UYU)\s?\d[\d.,]*"
                        r"|\d[\d.,]*\s?(?:万円|円|pesos|dólares|dolares|euros|dollars|rupees|pounds)", re.I)
    return {m.group(0).strip() for m in patron.finditer(texto)}


def main(args):
    if not args or args[0] in ("--help", "-h", "ayuda"):
        print(__doc__)
        return 0 if args else 1
    ruta = Path(args[0])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    if not ruta.exists():
        print(f"{args[0]}が見つかりません")
        return 1
    html = ruta.read_text(encoding="utf-8-sig")
    texto = re.sub(r"<style.*?</style>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", texto)
    frena, avisa = [], []

    campos = sorted(set(re.findall(r"\{\{[^}]+\}\}", html)))
    if campos:
        frena.append(f"テンプレートの項目が{len(campos)}個、まだ記入されていません: " + ", ".join(campos[:8]) + (" …" if len(campos) > 8 else ""))
    corchetes = sorted(set(re.findall(r"\[[^\]\n]{2,60}\]", visible)))
    if corchetes:
        frena.append("文章の中に[かっこ]が残っています: " + ", ".join(corchetes[:6]))
    for palabra in ANDAMIAJE:
        if palabra.lower() in visible.lower():
            frena.append(f"公開するページにはふさわしくない作業用の文章があります: 「{palabra}」")
    if re.search(r"<!--(?!\s*B\d)", html):
        avisa.append("B1…B9の目印以外にもHTMLのコメントがあります。公開前に消してください")

    hrefs = re.findall(r'href="([^"]*)"', html)
    vacios = [h for h in hrefs if h.strip() in ("", "#")]
    if vacios:
        frena.append(f"行き先のないボタンやリンクが{len(vacios)}個あります（hrefが空か#）")
    wa = [h for h in hrefs if "wa.me" in h or "whatsapp" in h.lower()]
    if not wa:
        frena.append("WhatsAppのボタンがありません（https://wa.me/...）")
    for h in wa:
        if not re.match(r"https://wa\.me/\d{8,15}(\?text=.*)?$", h):
            frena.append(f"WhatsAppのリンクの書き方が違います: {h}（https://wa.me/819012345678 のように、国番号つきで数字だけにします。最初の0は取ります）")

    for frase in URGENCIA:
        if frase.lower() in visible.lower():
            frena.append(f"作り話のあおりや品薄の表現: 「{frase}」。本当で確かめられることでなければ、消してください")

    botones = re.findall(r'class="boton"[^>]*>([^<]+)<', html)
    textos_boton = {b.strip() for b in botones}
    if len(textos_boton) > 2:
        frena.append(f"ボタンの文言が{len(textos_boton)}種類あります。ひとつ（とその短い版）にそろえるほうがよいです: {', '.join(sorted(textos_boton))}")
    if not botones:
        frena.append("class=\"boton\"のボタンが見つかりません")

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not titulo or "{{" in (titulo.group(1) if titulo else "{{"):
        frena.append("<title>がないか、テンプレートのままです")
    if not h1:
        frena.append("<h1>がありません（いちばん上の約束の言葉）")

    if "--ficha" in args:
        i = args.index("--ficha")
        ficha = RAIZ / args[i + 1] if i + 1 < len(args) else RAIZ / "contexto" / "ficha-del-negocio.md"
        if ficha.exists():
            en_ficha = ficha.read_text(encoding="utf-8-sig")
            numeros_ficha = set(re.findall(r"\d[\d.,]*", en_ficha))
            for m in montos(visible):
                n = re.search(r"\d[\d.,]*", m).group(0)
                if n not in numeros_ficha:
                    frena.append(f"金額「{m}」が仕事のシートにありません。料金はシートからだけ取ります")
        else:
            avisa.append(f"シート{ficha.name}が見つからないので、料金を照らし合わせられませんでした")

    bajo = visible.lower()
    if not any(x in bajo for x in ("よくある質問", "よくあるご質問", "q&amp;a", "q&a", "preguntas", "questions", "faq")):
        avisa.append("よくある質問の欄がありません。シートの5つの質問を載せると、同じ問い合わせが減ります")
    testimonios = max(visible.count("“"), len(re.findall(r'class="testimonio"', html)))
    if testimonios > 3:
        avisa.append("お客様の声が4つ以上あります。よいものが3つあれば十分です")
    peso = ruta.stat().st_size / 1024
    if peso > 300:
        avisa.append(f"ページの重さが{peso:.0f}KBあります。スマホで表示が遅くなります。重い画像を外してください")

    print(f"確認したページ: {ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else ruta} · {peso:.0f}KB · ボタン{len(botones)}個")
    if frena:
        print("\n不合格。公開する前に直してください:")
        for x in frena:
            print(" -", x)
    if avisa:
        print("\n見ておくとよいこと（止めません）:")
        for x in avisa:
            print(" -", x)
    if not frena:
        print("\n合格: 空の項目なし、ボタンに行き先あり、WhatsAppのリンクも正しく、作り話のあおりもありません。")
    return 1 if frena else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
