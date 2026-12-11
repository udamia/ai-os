"""WhatsApp'ınıza yazanları takip listenize ekler. Onu asistanınız çalıştırır.

Kullanım (Mac'te python yerine python3 yazın):
    python whatsapp/traer_clientes.py <dosya.csv>          onları clientes-privado/seguimiento.csv dosyasına ekler
    python whatsapp/traer_clientes.py <dosya.csv> --ver    ne ekleyeceğini gösterir, hiçbir şeyi değiştirmez

Dosya n8n'den gelir: Data tables > WhatsApp müşterileri > ⋯ > Download CSV.
Listenizde zaten olanların yalnızca tarihini yeniler. Yazmadan önce bir kopya saklar.
Yalnızca Python ile gelenleri kullanır: hiçbir şey kurmanız gerekmez.
"""
import csv
import io
import shutil
import sys
from datetime import date
from pathlib import Path

try:  # Windows cp1252 ile yazar: UTF-8'i zorunlu kılıyoruz.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SEGUIMIENTO = RAIZ / "clientes-privado" / "seguimiento.csv"
COLUMNAS = ["cliente", "ultimo_contacto", "proximo_paso", "fecha_proximo", "estado", "notas"]
PASOS = {"randevu": "randevuyu onaylamak", "teklif": "teklifi göndermek", "fiyat": "teklif isteyip istemediğini sormak"}


def leer(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:  # Excel bazen Windows kodlamasıyla kaydeder
        texto = ruta.read_text(encoding="cp1254", errors="replace")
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
        print(f"{origen} dosyasını bulamıyorum. Genellikle İndirilenler klasöründedir.")
        return 1
    personas, columnas = leer(origen)
    if "cliente_id" not in columnas:
        print("Bu, n8n'in dosyası değil. Şuradan indirin: Data tables > WhatsApp müşterileri > Download CSV.")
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
        paso = "cevap vermek" if p.get("estado") == "para responder" else next(
            (v for k, v in PASOS.items() if k in p.get("tema", "").lower()), "başka bir şeye ihtiyacı var mı, sormak")
        actuales.append({"cliente": p.get("nombre") or "Adsız", "ultimo_contacto": dia, "proximo_paso": paso,
                         "fecha_proximo": date.today().isoformat(), "estado": "abierto",
                         "notas": f"{marca} · {p.get('ultimo_mensaje', '')[:120]}"})
        sumadas.append(p.get("nombre") or "Adsız")
    print(f"Eklenecek: {len(sumadas)}{' (' + ', '.join(sumadas[:8]) + ')' if sumadas else ''} · Tarihi yenilenen: {renovadas}")
    if "--ver" in args or not (sumadas or renovadas):
        return 0
    SEGUIMIENTO.parent.mkdir(exist_ok=True)
    if SEGUIMIENTO.exists():
        shutil.copy2(SEGUIMIENTO, SEGUIMIENTO.with_name("seguimiento-copia.csv"))
    with SEGUIMIENTO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(actuales)
    print("✅ Hazır: clientes-privado/seguimiento.csv dosyasındalar ve yarın bildirimde çıkacaklar.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
