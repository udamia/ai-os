"""WhatsAppにメッセージをくれた人を、フォローアップに追加します。実行するのはアシスタントです。

使い方（Macではpythonの代わりにpython3と入力します）:
    python whatsapp/traer_clientes.py <ファイル.csv>          clientes-privado/seguimiento.csvに追加します
    python whatsapp/traer_clientes.py <ファイル.csv> --ver    何が追加されるかを表示します。何も変えません

ファイルはn8nから取ります: Data tables > WhatsAppのお客様 > ⋯ > Download CSV。
すでに載っている人は、日付だけを更新します。書き込む前に控えを残します。
Pythonに入っているものだけを使います。何もインストールする必要はありません。
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # Windowsはcp1252で出力するため、UTF-8にします。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "clientes-privado" / "seguimiento.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"予約": "予約を確定する", "見積": "見積もりを送る", "料金": "見積もりが必要か聞く"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # ExcelはWindowsの文字コードで保存することがあります
        texto = ruta.read_text(encoding="cp932", errors="replace")
    primera = texto.splitlines()[0] if texto.strip() else ""
    filas = csv.DictReader(io.StringIO(texto, newline=""), delimiter=";" if ";" in primera and "," not in primera else ",")
    return [{(k or "").strip(): (v or "").strip() for k, v in x.items() if k} for x in filas], [c.strip() for c in filas.fieldnames or []]


def main(args):
    sueltos = [a for a in args if not a.startswith("--")]
    if not sueltos or "--ayuda" in args or "--help" in args:
        print(__doc__)
        return 0 if sueltos or args else 1
    origen = Path(sueltos[0])
    if not origen.exists():
        print(f"ファイル{origen}が見つかりません。たいてい「ダウンロード」にあります。")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("これはn8nのファイルではありません。Data tables > WhatsAppのお客様 > Download CSVからダウンロードしてください。")
        return 1
    actuales, cols = leer(SEGUIMIENTO) if SEGUIMIENTO.exists() else ([], COLUMNAS)
    cols = cols + [c for c in COLUMNAS if c not in cols]
    sumadas, renovadas = [], 0
    for p in personas:
        marca = f"WhatsApp {p.get('telefono') or p['cliente_id']}"
        dia = (p.get("ultimo_contacto") or date.today().isoformat())[:10]
        fila = next((x for x in actuales if marca in x.get("notas", "")), None)
        if fila:
            if dia > fila.get("ultimo_contacto", ""):
                fila["ultimo_contacto"] = dia
                renovadas += 1
            continue
        paso = "返信する" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "ほかに必要なことがないか聞く")
        actuales.append({"cliente": p.get("nombre") or "名前なし", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "名前なし")
    print(f"追加: {len(sumadas)}{'（' + '、'.join(sumadas[:8]) + '）' if sumadas else ''} · 日付を更新: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("seguimiento-copia.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ できました。clientes-privado/seguimiento.csvに入り、明日のお知らせに出ます。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
