"""朝のお知らせ: 期日が来るもの、連絡すべき相手、今週のタスク。

使い方（Macではpythonの代わりにpython3と入力します）:
    python herramientas/aviso_manana.py                 お知らせを表示し、trabajos/manana-<日付>.mdに保存します
    python herramientas/aviso_manana.py --telegram      短いまとめ（件数だけ）もTelegramに送ります
    python herramientas/aviso_manana.py --telegram --con-nombres   名前入りのまとめを送ります（あなたのTelegramの中だけに届きます）
    python herramientas/aviso_manana.py --fecha 2026-03-15        その日が今日だとして計算します

clientes-privado/（GitHubにはアップロードされません）の3つのファイルを読みます:
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      （estado: pendiente | pagado | cancelado）
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   （estado: abierto | cerrado）
    tareas.md         「- [ ] 内容 · vence YYYY-MM-DD」という行（日付はなくてもかまいません。「期限」でも読めます）
列の名前、estadoの値（pendiente = 未払い、pagado = 支払い済み、cancelado = 取り消し、
abierto = 対応中、cerrado = 完了）、「vence」（= 期日）という言葉は、そのまま残してください。プログラムが読みます。
日付はYYYY-MM-DD、YYYY/MM/DD、DD/MM/YYYYのどれでも読めます。
空のテンプレートはplantillas/にあります。ファイルがなければそう伝え、ほかのファイルで続けます。
読むだけです。お客様には何も送りません。Pythonに最初から入っているものだけを使うので、何もインストールする必要はありません。
"""
import csv
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windowsは文字コードの違うコンソールに表示し、絵文字で止まります。UTF-8にそろえます。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
PIE = "/ver-opcionesと入力すると、追加できるものをすべて見られます。"
DIAS = ["月", "火", "水", "木", "金", "土", "日"]


def fecha(texto):
    """YYYY-MM-DD、YYYY/MM/DD、DD/MM/YYYYを受けつけます。読めないときはNoneを返します。"""
    texto = (texto or "").strip()
    for formato in ("%Y-%m-%d", "%Y/%m/%d", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            pass
    return None


def md(d):
    """月/日の短い表示。"""
    return f"{d.month}/{d.day}"


def leer_csv(nombre):
    ruta = PRIVADO / nombre
    if not ruta.exists():
        return None
    try:
        with ruta.open(encoding="utf-8-sig", newline="") as f:
            filas = list(csv.DictReader(f))
    except UnicodeDecodeError:  # Excelのふつうの「CSV」で保存すると、日本語はShift_JIS（cp932）になります
        with ruta.open(encoding="cp932", newline="") as f:
            filas = list(csv.DictReader(f))
    return [{(k or "").strip().lower(): (v or "").strip() for k, v in fila.items()} for fila in filas]


def cobros(hoy):
    filas = leer_csv("cobros.csv")
    if filas is None:
        return None
    vencidos, pronto = [], []
    for f in filas:
        if f.get("estado", "pendiente").lower() != "pendiente":
            continue
        if not f.get("cliente") and not f.get("concepto"):
            continue
        v = fecha(f.get("vence"))
        linea = f"{f.get('cliente', '?')} · {f.get('concepto', '')} · {f.get('monto', '?')} {f.get('moneda', '')}".strip()
        if v is None:
            pronto.append(linea + " · [日付なし]")
        elif v < hoy:
            vencidos.append(f"{linea} · 期日は{md(v)}（{(hoy - v).days}日経過）")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · 期日は{'今日' if v == hoy else '明日'}")
    vencidos.sort()
    return vencidos, pronto


def seguimientos(hoy):
    filas = leer_csv("seguimiento.csv")
    if filas is None:
        return None
    salida = []
    for f in filas:
        if f.get("estado", "abierto").lower() != "abierto" or not f.get("cliente"):
            continue
        p = fecha(f.get("fecha_proximo"))
        if p is None or p <= hoy:
            cuando = "日付なし" if p is None else ("今日" if p == hoy else f"{md(p)}から")
            salida.append(f"{f['cliente']} · {f.get('proximo_paso', '?')} · {cuando}")
    return salida


def tareas(hoy):
    ruta = PRIVADO / "tareas.md"
    if not ruta.exists():
        return None
    salida = []
    limite = hoy + timedelta(days=7)
    for linea in ruta.read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"\s*-\s*\[ \]\s*(.+)", linea)
        if not m:
            continue
        texto = m.group(1).strip()
        mv = re.search(r"(?:vence|期限)[:：]?\s*(\d{4}[-/]\d{1,2}[-/]\d{1,2}|\d{1,2}/\d{1,2}/\d{2,4})", texto)
        v = fecha(mv.group(1)) if mv else None
        if v is None:
            salida.append(texto)
        elif v < hoy:
            salida.append(f"{texto} · 期限切れ")
        elif v <= limite:
            salida.append(texto)
    return salida


def recordatorios(hoy):
    """/configurar-recordatoriosで登録したもの。リマインダーを使っていなくても、お知らせは同じように出ます。"""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import recordatorios as r
        return r.para_hoy(hoy)
    except ImportError:
        return None


def armar(hoy):
    c = cobros(hoy)
    s = seguimientos(hoy)
    t = tareas(hoy)
    faltan = [n for n, x in (("cobros.csv", c), ("seguimiento.csv", s), ("tareas.md", t)) if x is None]
    vencidos, pronto = c if c else ([], [])
    s = s or []
    t = t or []

    primero = []
    primero += [f"入金の確認: {x}" for x in vencidos[:2]]
    primero += [f"連絡する: {x}" for x in s[:2]]
    primero += [f"やる: {x}" for x in t if "期限切れ" in x][:1]
    primero = primero[:3] or ["フォルダの中に急ぎのことはありません。優先事項を進めるのにいい日です。"]

    lineas = [f"☀️ 今日は{hoy.year}年{hoy.month}月{hoy.day}日（{DIAS[hoy.weekday()]}）", "", "まずはこれから:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 入金: 期限切れ{len(vencidos)}件 · 今日か明日が期日{len(pronto)}件",
               f"📞 フォローアップ: 今日の分{len(s)}件", f"☐ タスク: 今週の未完了{len(t)}件",
               "📧 メールと📅 予定表: コネクタがあれば、アシスタントが足します（mananaのSkill、ステップ2）"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ リマインダー: 今日は{len(r)}件")
    if faltan:
        lineas += ["", "ありません: " + "、".join(faltan) + "（clientes-privado/の中。plantillas/からテンプレートをコピーしてください）"]
    if vencidos or pronto:
        lineas += ["", "入金:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "フォローアップ:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "タスク:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "リマインダー:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {md(hoy)}（{DIAS[hoy.weekday()]}）: 期限切れの入金{len(vencidos)}件、今日か明日が期日{len(pronto)}件、"
               f"フォローアップ{len(s)}件、タスク{len(t)}件。詳しくはtrabajos/manana-{hoy.isoformat()}.md")
    return "\n".join(lineas), resumen, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--fecha" in args:
        i = args.index("--fecha")
        hoy = fecha(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("--fechaのあとに、日付をYYYY-MM-DDの形で書いてください。")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\n保存先: {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nまずはこれから:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
